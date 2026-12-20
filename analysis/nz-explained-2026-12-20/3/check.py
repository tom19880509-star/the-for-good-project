"""Check the census subset and the coded GETS fields. Python 3, standard library."""
import csv
import hashlib
import sys
from collections import Counter, defaultdict
from decimal import Decimal
from pathlib import Path

SNAPSHOT = 'a6528eaaec0ed549f6cc7b665f1051c3f827e72306ddcb3a5457ee8624912364'
ALIASES = {'Ōpōtiki District Council': 'Opotiki District Council',
           'Environment Southland': 'Southland Regional Council'}


def summarise(rows, rfx):
    by_id = {row['RFx ID']: row for row in rows}
    assert len(by_id) == len(rows)
    example = by_id[rfx]
    statuses = Counter(row['Award Type'] for row in rows)
    assert set(statuses) <= {'Awarded', 'Not Awarded'}
    awards = [row for row in rows if row['Award Type'] == 'Awarded']
    amounts = [Decimal(row['Awarded Amount']) for row in awards]
    years = sorted({row['Awarded Date '].split('/')[-1] for row in awards})
    return dict(notices=len(rows), coded_awarded=len(awards),
                coded_not_awarded=statuses['Not Awarded'],
                awarded_positive=sum(v > 0 for v in amounts),
                awarded_zero=sum(v == 0 for v in amounts),
                award_years=' '.join(years), sample_status=example['Award Type'],
                sample_awarded_amount_raw=example['Awarded Amount'])


def main(census, snapshot):
    with open(census, encoding='utf-8-sig', newline='') as f:
        subset = [r['council'] for r in csv.DictReader(
            (line for line in f if not line.startswith('#')), delimiter='\t')
            if r['urls_scanned'] == '0']
    assert len(set(subset)) == len(subset) == 17
    assert hashlib.sha256(Path(snapshot).read_bytes()).hexdigest() == SNAPSHOT
    agencies = defaultdict(list)
    with open(snapshot, encoding='utf-8-sig', newline='') as f:
        for row in csv.DictReader(f):
            assert row['Report Date'] == '20260715'
            agencies[row['Posting Agency']].append(row)
    with Path(__file__).with_name('evidence.csv').open(encoding='utf-8', newline='') as f:
        evidence = list(csv.DictReader(f))
    assert [r['council'] for r in evidence] == subset
    totals = Counter()
    seen = set()
    for record in evidence:
        name = record['council']
        agency = ALIASES.get(name, name)
        assert agency == record['posting_agency']
        rows = agencies[agency]
        ids = {row['RFx ID'] for row in rows}
        assert seen.isdisjoint(ids)
        seen.update(ids)
        fields = summarise(rows, record['sample_rfx'])
        for key, value in fields.items():
            assert record[key] == str(value), (name, key, record[key], value)
            if isinstance(value, int):
                totals[key] += value
        totals['councils_with_awarded'] += fields['coded_awarded'] > 0
        totals['councils_with_positive'] += fields['awarded_positive'] > 0
    print(len(subset), 'councils', dict(totals))


if __name__ == '__main__':
    main(*sys.argv[1:])
