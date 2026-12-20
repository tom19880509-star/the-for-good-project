"""Verify arithmetic in the public PR #952 snapshot. Offline, Python 3.8+."""
import csv
import hashlib
import json
import sys
from datetime import date
from pathlib import Path

raw = Path(sys.argv[1]).read_bytes()
if hashlib.sha256(raw).hexdigest() != '4a9d2add3556b901cae70dc467f7c67cb03525803b99728db45f5e8bc31069f3':
    sys.exit('Expected the unmodified run-2026-11-24.json from PR #952, commit d764500.')
if not __debug__:
    sys.exit('Run without -O to enable verification.')
d = json.loads(raw)
a, b, s, published = d['faithful'], d['independent'], d['sensitivity'], d['meta']['published']
assert a['signalEntities'] == a['signalWithLatestReturn'] + a['signalWithoutLatestReturn']
def pair(x):
    return x['entities'], x['grantSpendNZD']
def diff(x, y):
    return tuple(i - j for i, j in zip(x, y))
def total(rows):
    return tuple(map(sum, zip(*rows)))
years = s['latestReturnYear']
assert total(map(pair, years.values())) == pair(a['conservative'])
assert total(pair(v) for k,v in years.items() if int(k) < 2024) == pair(s['stale'])
assert pair(years['2026']) == pair(s['yearEnded2026'])
out = csv.writer(sys.stdout, lineterminator='\n')
out.writerow(['measure', 'published_july_n', 'published_july_nzd', 'proxy_july_n', 'proxy_july_nzd',
              'nov_n','nov_nzd','proxy_minus_published_n','proxy_minus_published_nzd',
              'nov_minus_proxy_n','nov_minus_proxy_nzd','nov_minus_published_n','nov_minus_published_nzd'])
sets = {}
for key in ('conservative', 'broad', 'broad_without_signal'):
    if key == 'broad_without_signal':
        j,p,n = [diff(x,y) for x,y in zip(sets['broad'],sets['conservative'])]
    else:
        assert pair(a[key]) == pair(b[key])
        j = published[key+'Count'], published[key+'Sum']
        p, n = pair(s['julyProxy'][key]), pair(a[key])
        assert diff(n,j) == tuple(a['changeVsPublished'][key+k] for k in ('Entities','SpendNZD'))
    sets[key] = j,p,n
    assert total([diff(n,p),diff(p,j)]) == diff(n,j)
    out.writerow([key,*j,*p,*n,*diff(p,j),*diff(n,p),*diff(n,j)])
fixed = pair(next(y['conservative'] for y in s['fixedYears'] if y['yearEnded']=='2025'))
latest = pair(a['conservative'])
assert diff(latest, pair(years['2025'])) == (3155,704962656)
assert diff(fixed, pair(years['2025'])) == (2777,573478821)
assert diff(latest,fixed) == (378,131483835)
top = {(x['registrationNumber'], x['yearEnded']): x['grantSpendNZD'] for x in s['top10']}
assert (len(top),sum(top.values())) == pair(s['concentration']['top10'])
with Path(__file__).with_name('foundations.csv').open(encoding='utf-8-sig', newline='') as f:
    reports = list(csv.DictReader(f))
assert len(top)==len(reports)==10
assert top == {(v['registration_number'],v['year_ended']):int(v['annual_return_nzd']) for v in reports}
assert sum(top.values()) - top['CC30871','2025-12-31'] == 443638118
assert latest[1] - top['CC30871','2025-12-31'] == 1499791720
sample = d['spotCheckSample']
assert len(sample) == len({v['registrationNumber'] for v in sample}) == 20
for row in sample:
    date.fromisoformat(row['yearEnded'])
    values = [x for x in row['fields'].values() if x is not None]
    assert values and 0 < sum(values) == row['grantSpendNZD'] <= row['totalExpenditureNZD']
assert sum(x['grantSpendNZD'] for x in sample) == 175198944
with Path(__file__).with_name('register-checks.csv').open(encoding='utf-8-sig', newline='') as f:
    checks = list(csv.DictReader(f))
assert len(checks) == len(sample)
for r, c in zip(sample, checks):
    for key,col in [('registrationNumber','registration_number'),('yearEnded','year_ended'),
                    ('entityType','entity_type'),('reportingTier','reporting_tier')]:
        assert r[key] == c[col]
    assert r['grantSpendNZD'] == int(c['return_grants_nzd']) == r['fields'][c['populated_pr_field']]
    assert r['totalExpenditureNZD'] == int(c['return_expenditure_nzd'])
assert len({r['registrationNumber'] for r in sample} & {k[0] for k in top}) == 1
# Synthetic counterexample. Removing later-modified returns can increase or reduce the proxy.
for older in [100,300]:
    rows = [(2024, '2025-06-01', older), (2025, '2026-08-01', 200)]
    selected = max(r for r in rows if r[1] <= '2026-07-02')
    assert selected[2] - 200 == older - 200
