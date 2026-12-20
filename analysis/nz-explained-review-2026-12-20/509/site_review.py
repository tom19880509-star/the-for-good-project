#!/usr/bin/env python3
"""NZ Explained · paired aerial survey triage. MIT. See LICENSE and README.md."""
import argparse
import csv
from collections import defaultdict
from datetime import date, datetime
from functools import lru_cache
import json
from pathlib import Path
import sys
from urllib.parse import urljoin
from zoneinfo import ZoneInfo
from shapely import Point, box, union_all
from shapely.geometry import shape
from shapely.errors import GEOSException
import linz_stac as st

NZ = ZoneInfo('Pacific/Auckland')
HALF = 0.00015


def localday(value):
    return datetime.fromisoformat(value.replace('Z', '+00:00')).astimezone(NZ).date()


def assess(response, point, window, event):
    meta, pairs = response['meta'], response['results']
    if meta['truncated'] or meta['matched'] != len(pairs):
        raise ValueError('incomplete pair list')
    parts = [shape(p['geometry']) for p in pairs]
    if not all(g.is_valid and g.area > 0 for g in parts):
        raise ValueError('invalid overlap')
    hits = [i for i, geom in enumerate(parts) if geom.covers(point)]
    coverage = 'no_pair'
    if parts:
        gap = window.difference(union_all(parts)).area
        coverage = 'full' if hits and gap <= 1e-8 * window.area else 'partial'
    timing = 'unknown'
    bounds = {}
    if hits:
        end = max(localday(pairs[i]['earlier']['capture']['end']) for i in hits)
        start = min(localday(pairs[i]['later']['capture']['start']) for i in hits)
        bounds = dict(earlier_end=end.isoformat(), later_start=start.isoformat())
        if event:
            timing = 'bracketed' if end < event < start else 'not_bracketed'
    def source(tile):
        return {k: tile[k] for k in ('source_url', 'capture')}
    return dict(window=coverage, centre=bool(hits), first_misses_hit=bool(hits and 0 not in hits),
                timing=timing, **bounds, pairs=len(pairs), excluded_missing=meta['excluded_missing_capture'],
                excluded_overlap=meta['excluded_overlapping_capture'],
                items_inspected=meta['items_inspected'],
                sources=[dict(at_centre=i in hits, earlier=source(p['earlier']), later=source(p['later']))
                         for i, p in enumerate(pairs)])


def reader(cache, online, fetch):
    @lru_cache(maxsize=256)
    def read(url, *, direct=False):
        st.safe_url(url)
        if not url.startswith(st.IMAGERY_BASE) or '..' in url.split('/'):
            raise ValueError('expected public LINZ imagery metadata')
        file = cache / url.removeprefix(st.IMAGERY_BASE)
        if file.is_file():
            return json.loads(file.read_bytes())
        if not online:
            raise FileNotFoundError('metadata unavailable offline: ' + url)
        doc = fetch(url, direct=direct)
        file.parent.mkdir(parents=True, exist_ok=True)
        file.write_text(json.dumps(doc), encoding='utf-8')
        return doc
    return read


@lru_cache(maxsize=2)
def index(url):
    doc = st.fetch_json(url, direct=True)
    links = list(st.links(doc, 'item'))
    cells = defaultdict(list)
    for n, link in enumerate(links):
        tile = st.safe_url(urljoin(url, link['href']))
        a, b, c, d = st.grid_bounds(tile.rsplit('/', 1)[-1].removesuffix('.json'))
        for x in range(int(a // 1000), int(c // 1000) + 1):
            for y in range(int(b // 1000), int(d // 1000) + 1):
                cells[x, y].append(n)
    return links, cells


def mapped_features(path):
    features = defaultdict(list)
    if path:
        doc = json.loads(path.read_bytes())
        if doc.get('type') != 'FeatureCollection':
            raise ValueError('expected WGS84 GeoJSON FeatureCollection')
        for f in doc['features']:
            key = (f.get('properties') or {}).get('site_id', f.get('id'))
            if key is None:
                raise ValueError('missing feature site_id or id')
            features[str(key)].append(shape(f['geometry']))
    return features


def extent(geoms, point, window):
    if not geoms:
        return 'unknown'
    if any(g.is_empty or not g.is_valid or g.geom_type not in
           {'Polygon','MultiPolygon','LineString','MultiLineString'} for g in geoms):
        return 'invalid'
    if min(point.distance(g) for g in geoms) > 1e-8:
        return 'point_mismatch'
    return 'contained' if all(window.covers(g) for g in geoms) else 'extends_outside'


def run(args, rows):
    features = mapped_features(args.features)
    # Run in a single CLI process. Keep upstream clipping, date and identity checks.
    fetch, select = st.fetch_json, st.candidate_links
    def nearby(doc, url, bounds):
        # For a fixed 0.0003 degree window this neighbourhood includes the
        # original 100 m pad. Preserve document order and duplicate URLs.
        a, b, c, d = bounds
        x, y = st.nztm((a+c)/2, (b+d)/2)
        links, cells = index(url)
        indices = {i for u in range(-1, 2) for v in range(-1, 2)
                   for i in cells.get((int(x//1000)+u, int(y//1000)+v), ())}
        return select({'links': [links[i] for i in sorted(indices)]}, url, bounds)
    st.fetch_json = reader(args.cache, args.online, fetch)
    if not args.unindexed:
        st.candidate_links = nearby
    try:
        for r in rows:
            out = {'site_id': r['site_id'], 'date': r.get('date') or None}
            try:
                event = date.fromisoformat(out['date']) if out['date'] else None
                x, y = float(r['lon']), float(r['lat'])
                if not (165 <= x <= 180 and -48 <= y <= -33):
                    raise ValueError('expected mainland NZ longitude and latitude')
                bounds = [x-HALF, y-HALF, x+HALF, y+HALF]
                out['extent'] = extent(features.get(r['site_id']), Point(x, y), box(*bounds))
                result = st.paired_coverage(args.first, args.second, ','.join(map(str, bounds)),
                                            st.PAIR_MAX_CANDIDATES ** 2)
                out.update(assess(result, Point(x, y), box(*bounds), event))
            except (OSError, KeyError, ValueError, TypeError, GEOSException, st.SourceError) as exc:
                out.update(window='error', timing='unknown', error=str(exc))
            yield out
    finally:
        st.fetch_json, st.candidate_links = fetch, select
        index.cache_clear()


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--sites', required=True, type=Path)
    p.add_argument('--features', type=Path, help='optional WGS84 GeoJSON polygon/line features by site_id')
    p.add_argument('--first', required=True)
    p.add_argument('--second', required=True)
    p.add_argument('--cache', required=True, type=Path)
    p.add_argument('--online', action='store_true', help='retrieve missing LINZ metadata only')
    p.add_argument('--unindexed', action='store_true', help='control run with full collection scan')
    args = p.parse_args()
    with args.sites.open(encoding='utf-8-sig', newline='') as f:
        rd = csv.DictReader(f)
        if not {'site_id', 'lon', 'lat'} <= set(rd.fieldnames or ()):
            p.error('required columns: site_id,lon,lat')
        rows = list(rd)
    ids = {(r['site_id'] or '').strip() for r in rows}
    if not rows or '' in ids or len(ids) != len(rows):
        p.error('expected one row per distinct non-empty site_id')
    errors = 0
    for out in run(args, rows):
        print(json.dumps(out, ensure_ascii=False, allow_nan=False))
        errors += int(out['window'] == 'error')
    return 1 if errors else 0


if __name__ == '__main__':
    sys.exit(main())
