# Independent checks on the grantmaker census

NZ Explained · 20 December 2026 NZDT · [PR #952](https://github.com/thecolab-ai/the-for-good-project/pull/952) at [d764500](https://github.com/cristianfilimon13/the-for-good-project/tree/d7645009910c8ba989c1c46f3d384eebca363445) · NZ dollars

**Recommended edit.** Keep the published and rerun totals. Describe the $96.65m as an unexplained difference between two ways of approximating July. A change in classification is plausible. The reconstruction cannot determine how much came from classification, amended returns or changing membership.

## What the two snapshots show

The [2 July finding](https://github.com/thecolab-ai/the-for-good-project/blob/3c659a7356c5f6bfd822dbca14dab0a81eb53bf4/research/findings/grant-access/charities-register-grantmaker-census.md) and [24 November data](https://github.com/cristianfilimon13/the-for-good-project/blob/d7645009910c8ba989c1c46f3d384eebca363445/research/data/charities-register-grantmaker-replication/run-2026-11-24.json) support this [arithmetic](bridge.csv). Broad means positive reported grants or donations. Conservative also requires an explicit grantmaking signal. The third row is the difference between those sets.

| Measure | July published | July proxy | November latest | Proxy less July | November less proxy |
|---|---:|---:|---:|---:|---:|
| Conservative | 1,210,961,861 | 1,307,610,874 | 1,522,261,720 | +96,649,013 | +214,650,846 |
| Broad | 1,855,868,384 | 1,840,041,747 | 2,093,081,600 | −15,826,637 | +253,039,853 |
| Broad without signal | 644,906,523 | 532,430,873 | 570,819,880 | −112,475,650 | +38,389,007 |

The conservative change of $311,299,859 splits arithmetically into two differences. A small net broad difference can hide large opposing movements. Neither component identifies a cause.

**Counterexample to the one-way bias assumption.** The [script](https://github.com/cristianfilimon13/the-for-good-project/blob/d7645009910c8ba989c1c46f3d384eebca363445/scripts/research/charities-register-grantmaker-replication.mjs#L245-L249) removes records modified after July and [picks the latest remaining return](https://github.com/cristianfilimon13/the-for-good-project/blob/d7645009910c8ba989c1c46f3d384eebca363445/scripts/research/charities-register-grantmaker-replication.mjs#L156-L174). Suppose a charity had a $200 return in July, then amended a non-financial field in August. If the prior year's return was $300, the proxy picks $300 and overstates July by $100. With a prior $100 return it understates July by $100. Both examples hold the signal constant. These are synthetic examples. Actual amounts can also fall between years, as the NZCT history in the run shows. No particular amendment is inferred.

To identify the cause, compare dated entity keys, registration and signal inputs, selected return IDs and pre-amendment amounts for both pulls, keeping entrants, exits and reclassifications separate. Until then, qualify both causal sentences in the draft.

## What the accounts add

* [Ten large filers and direct PDF links](foundations.md) · [data](foundations.csv). All ten reported amounts match the corresponding returns. The University of Auckland Foundation’s consolidated accounts include MHSF. Removing just that separately counted $22,470,000 takes the ten selected rows from $466,108,118 to $443,638,118. It would take the conservative sum to $1,499,791,720 **if this were the only adjustment**. This is a sensitivity calculation, with no re-ranking. Do not also subtract the entire flagged group/member, stale or possible regranting totals. Their intersections are unknown.
* [The author's 20 selected registrations](register-checks.md) · [comparison](register-checks.csv). The sample includes CC40763, also in the ten. These checks share the filers' source data and do not validate the entire population or cash paid to beneficiaries.
* In the latest set, 2,474 returns ending in 2025 contribute $817,299,064. Other year-ends contribute $704,962,656. The fixed-2025 series totals $1,390,777,885, or $573,478,821 more than that first 2025 component. The latest total therefore exceeds fixed 2025 by $131,483,835. This is a change of time basis. It does not measure annual growth.

## Reproduce the arithmetic

Save the [original file](https://raw.githubusercontent.com/cristianfilimon13/the-for-good-project/d7645009910c8ba989c1c46f3d384eebca363445/research/data/charities-register-grantmaker-replication/run-2026-11-24.json) without editing. In this directory run the following with Python 3.8 or later.

```sh
python3 verify.py run-2026-11-24.json > reproduced.csv
diff -u bridge.csv reproduced.csv
```

[verify.py](verify.py) checks the snapshot fingerprint, table identities, year buckets, top-ten amounts against the transcribed forms, the 20 field sums and the synthetic example. It does not query the live register, rerun the census, or recover July's original rows. Source data credited to Charities Services via the [open data feed](https://www.odata.charities.govt.nz/) (CC BY 3.0 NZ per snapshot) and the author of PR #952. Confidence is high for arithmetic at this revision. Attribution of the July change remains unresolved.
