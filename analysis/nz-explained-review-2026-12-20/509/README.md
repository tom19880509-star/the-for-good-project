# Does the first aerial image pair cover the site?

NZ Explained · 20 December 2026 · Codex-assisted field test for [The Colab PR #509](https://github.com/thecolab-ai/.skills/pull/509) at [34154be](https://github.com/thecolab-ai/.skills/tree/34154bed06e37dbc24d3a156597bb6af7e1444bc/skills/nz-stac)

**At 83 locations the first returned pair missed the centre and another pair covered it.** A caller picking just one result would miss 4.9% of the 1,680 covered centres in this sample. The upstream query reports intersections with a box and flags truncation. A consumer who needs a site check should keep every pair and test the target explicitly.

A small upstream addition could be a [Dunedin control](controls.md) with local surveys alongside the existing out-of-area test. Keep the same box. Check that two pairs are returned, only one contains the centre and a limit of one signals truncation. A short note in the example about selecting by footprint could prevent overconfidence.

## Two separate checks

| Public works sample | Points | Full paired window | No eligible pair | Multiple pairs | First misses covered centre | Event strictly between captures |
|---|---:|---:|---:|---:|---:|---:|
| Auckland road renewals | 1,673 | 1,525 | 148 | 155 | 71 | Date unknown |
| Christchurch pipe codes | 155 | 155 | 0 | 21 | 12 | 130 |
| Total | 1,828 | 1,680 | 148 | 176 | 83 | 130 of 155 dated |

The pairing run inspected 7,251 item references across four surveys, using 3,207 distinct cached STAC item documents. It returned 1,860 pairs. All 1,828 centre and window classifications agreed with a [separate geometry calculation](footprints.md) over the same cache. That comparison cannot detect a tile missing from both inputs. We also replayed the first four points in each sample against the unindexed collection lists and got identical results.

**Only 200 of the 1,680 covered windows also contained the entire supplied feature or feature group.** A longer road may still be visible in neighbouring imagery. The fixed window cannot establish coverage of the whole job. No underground installation can be verified this way. For one public building, see the separate [Tūranga pixel check](pixels.md) with four original GeoTIFF links. The 1,828 rows were metadata and geometry tests, with no mass visual assessment.

## Reuse the check

[site_review.py](site_review.py) is a separate Python 3.11+ command using Shapely 2.x, the Pacific/Auckland timezone database and [linz_stac.py](linz_stac.py), an unchanged copy of [the upstream CLI](https://github.com/thecolab-ai/.skills/blob/34154bed06e37dbc24d3a156597bb6af7e1444bc/skills/nz-stac/scripts/cli.py). [MIT licence](LICENSE). The additional scripts are also offered under MIT by NZ Explained. The main sample used Python 3.12.16 and Shapely 2.1.2.

```sh
python3 -B test_site_review.py
python3 -B site_review.py --sites example.csv --cache ./linz-cache --online \
  --first imagery:canterbury/christchurch_2015-2016_0.075m/rgb/2193 \
  --second imagery:canterbury/christchurch_2023_0.075m/rgb/2193 > check.jsonl
```

The [two-row example](example.csv) should give a full window around Tūranga with its opening date bracketed and no pair at Dunedin for these Christchurch surveys. Remove `--online` to replay cached data. A missing item yields an error and nonzero exit, distinct from a completed search with no pair. Online mode requests public collection and tile metadata only. Tile identifiers can imply the area of interest. Keep private sites and outputs local. Use a fresh cache to request updated metadata.

* Supply a unique `site_id`, WGS84 `lon` and `lat` per row. Leave `date` blank unless the event and its basis are known. The fixed window extends 0.00015° each way. A 1 km grid with adjacent cells preselects links in source order before upstream filtering. Use `--unindexed` for a direct control.
* Optional `--features file.geojson` takes WGS84 polygons or lines keyed by `properties.site_id` or feature `id`. Grouped parts must all fit for `extent=contained`. Check for unknown, invalid, mismatched and outlying geometry separately. This tests only the features supplied.
* Read `centre` and `window` separately. Full requires a centre hit and an uncovered fraction at most 1e-8 in the local degree rectangle. Truncated lists fail. Review source URLs and capture bases in each JSON line. A declared footprint may include unusable pixels.
* A bracketed ISO date (YYYY-MM-DD) falls strictly after every earlier capture end and before every later capture start at the centre in NZ local dates. Survey dates can be broad. A match alone establishes neither the cause of a visible change nor value, quantities, acceptance, billing or payment.

## Sampling and credits

On 20 December 2026 NZDT we took 2,821 [Auckland Transport PublicProjects](https://services2.arcgis.com/JkPEgZJGxhSjYOo0/arcgis/rest/services/PublicProjects/FeatureServer/0) records with ProjectSource = RAMM FWP Renewals and ProjectStatus = Works Completed. We excluded 1,117 outside the listed 2025/26 financial year and 31 invalid geometries. Each distinct ProjectNo used an interior point of the largest polygon part in WGS84. End dates consistently fell at the financial year boundary. We left event dates blank. Both [2017](https://nz-imagery.s3.ap-southeast-2.amazonaws.com/auckland/auckland_2017_0.075m/rgb/2193/collection.json) and [2024–25](https://nz-imagery.s3.ap-southeast-2.amazonaws.com/auckland/auckland_2024_0.075m/rgb/2193/collection.json) surveys predate the listed year. These provide a coverage test only. Auckland Council licensed both collections, with AAM NZ as co-licensor and producer in 2017 and Aerial Surveys as the later producer.

The [Christchurch Council data links and licence](footprints.md) cover stormwater, wastewater and water supply mains. We selected council-owned in-service pipes, survey-accurate locations, length at least 45 m, commission year 2016–23 and project prefixes CP, CN, SCIRT or LDRP. We kept paths inside 172.46–172.81 E and 43.405–43.605 S, excluding local pressure, vent, bypass and unrecognised codes. Grouping 2,041 segments by base project code gave 155 groups. We used the midpoint and commissioning date of the longest sampled pipe per group. Forty-four groups span multiple dates. Twenty-five representative dates fell outside the strict gap between acquisition windows. These identifiers need not correspond to individual contracts.

Survey metadata via Toitū Te Whenua Land Information New Zealand, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). See [Christchurch collection credits](pixels.md). Counts and tests are our derivations. Only aggregate results, code and public controls are provided. Live layers change, so this is a method and sample description rather than an immutable source archive.
