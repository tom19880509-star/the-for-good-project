"""MSD public aggregate checks. No personal identifiers or fraud scoring.
See SKILL.md for input definitions and evidential limits.
"""
from decimal import Decimal as D, ROUND_HALF_UP, ROUND_FLOOR, ROUND_CEILING
import argparse
import csv
from datetime import date
from pathlib import Path

CENTS = D('0.01')
MISSING = {'', 'S', 'TBC', 'NA'}
def number(v, count=False):
    if v is None or str(v).strip().upper() in MISSING:
        return None
    x = D(str(v).strip())
    if not x.is_finite() or x < 0 or (count and x != int(x)):
        raise ValueError(f'Invalid nonnegative field: {v!r}')
    if not count and x != x.quantize(CENTS):
        raise ValueError('Use source values in dollars and cents')
    return x

def rounded(x, mode=ROUND_HALF_UP):
    return str(x.quantize(CENTS,rounding=mode))

def grant_bounds(amount, count, rounding, max_nights=None):
    """Bounds for published count uncertainty only. Never infer S or actual room nights."""
    value, n = number(amount), number(count, True)
    if rounding not in ('RR3','exact'):
        raise ValueError('Unknown count method')
    if n and rounding=='RR3' and n % 3:
        raise ValueError('Check rounding label')
    if value is None or n is None or n==0:
        return {'status':'check_zero' if n==0 and value else 'unavailable'}
    margin = 2 if rounding=='RR3' else 0
    result={'status':'grant_only','per_grant':rounded(value/n),
            'per_grant_low':rounded(value/(n+margin), ROUND_FLOOR),
            'per_grant_high':rounded(value/(n-margin), ROUND_CEILING)}
    limit=number(max_nights,True)
    if limit:
        result['scenario_min_per_grant_night']=rounded(value/((n+margin)*limit), ROUND_FLOOR)
    return result

def window_gap(reported, quarterly):
    """Difference and nearest-dollar display tolerance. No inference of payment."""
    base=number(reported)
    amounts=[number(x) for x in quarterly]
    if base is None or not amounts or None in amounts:
        return None
    if any(x!=int(x) for x in amounts):
        raise ValueError('Quarterly amounts must be displayed in whole dollars')
    gap=sum(amounts)-base
    return gap, abs(gap)<=D('0.50')*len(amounts)

def case_balance(opening, created, completed, closing, reopened=0, removed=0):
    """Same series & vintage only. Missing stock is not a backlog estimate."""
    fields=[number(v,True) for v in (opening,created,completed,closing,reopened,removed)]
    if None in fields: return 'TBC'
    a,b,c,d,e,f=fields
    return a+b+e-c-f-d

def cohort_rate(assessed, cancelled, collected, written_off, remaining, *, same_cohort):
    """One origination cohort and one cut-off. No net impairment expense."""
    values=[number(x) for x in (assessed,cancelled,collected,written_off,remaining)]
    if same_cohort is not True or None in values: return 'TBC'
    a,b,c,d,e=values
    if a<=b or a-b!=c+d+e: return 'TBC'
    return rounded(100*c/(a-b))

def outcome_gap(actual, target, *, comparable):
    a,b=number(actual),number(target)
    if comparable is not True or a is None or b is None: return 'TBC'
    if max(a,b)>100: raise ValueError('Percentage outside 0–100')
    return a-b

def overlap(first, end_exclusive, start2, end2_exclusive):
    """Compare confirmed service intervals, not authorisation or inspection dates."""
    if not all((first,end_exclusive,start2,end2_exclusive)): return 'TBC'
    a,b,c,d=map(date.fromisoformat,[first,end_exclusive,start2,end2_exclusive])
    if a>=b or c>=d: raise ValueError('Invalid interval')
    return max(0,(min(b,d)-max(a,c)).days)

def screen(rows):
    seen=set()
    for row in rows:
        ref=(row['source'],row['row'],row['period'])
        if not all(ref) or ref in seen: raise ValueError(f'Check source row: {ref}')
        seen.add(ref)
        metrics=grant_bounds(row['granted'],row['grants'],row['rounding'],row.get('max_nights'))
        yield {**{key:row[key] for key in ('source','row','period','supplier','granted','grants','rounding')},
               'max_nights':row.get('max_nights',''),**metrics}

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('input',type=Path)
    p.add_argument('output',type=Path)
    opts=p.parse_args()
    with opts.input.open(encoding='utf-8-sig',newline='') as src:
        result=list(screen(csv.DictReader(src)))
    if not result: raise ValueError('Empty source')
    keys='source row period supplier granted grants rounding max_nights status per_grant per_grant_low per_grant_high scenario_min_per_grant_night'.split()
    with opts.output.open('x',encoding='utf-8-sig',newline='') as dest:
        writer=csv.DictWriter(dest,fieldnames=keys)
        writer.writeheader()
        writer.writerows(result)
if __name__=='__main__':
    main()
