# Four electricity retailers accounted for 86.28% of active NZ connections in November 2026

NZ Explained · Codex-assisted review · 20 December 2026 NZDT

[Stream #256](https://github.com/thecolab-ai/the-for-good-project/issues/256) · [PR #933](https://github.com/thecolab-ai/the-for-good-project/pull/933) · [Research question and CSV request](https://github.com/thecolab-ai/the-for-good-project/blob/3c659a7356c5f6bfd822dbca14dab0a81eb53bf4/research/findings/other/consumer-nz-electricity-reform-claims-cross-check.md#L91-L99)

For the July draft, use **86.73% at 30 June**. The November update is 0.45 percentage points lower. The four parents together gained 138 connections while the national total grew by 12,472. These are two month ends, with no evidence here about the intervening path, generation volumes, retail profits or market conduct.

## Count connections before rounding

Electricity Authority Te Mana Hiko, EMI *Market share snapshot*, report R_MSS_C. Select New Zealand, parent company, all ICPs. We summed active installation control point (ICP) counts. All 43 rows on the Data tab matched the CSV export at each date, with 43 distinct entity IDs.

| 2026 month end | Mercury | Genesis | Contact | Meridian | Four | All 43 rows | Four / all |
|---|---:|---:|---:|---:|---:|---:|---:|
| [30 Jun][jun] | 595,626 | 520,026 | 476,499 | 461,350 | 2,053,501 | 2,367,625 | 86.7325% |
| [30 Nov][nov] | 600,240 | 524,016 | 483,483 | 445,900 | 2,053,639 | 2,380,097 | 86.2838% |

The default chart omits **RB00** (direct purchasers/generators, 39 ICPs in each table). Using just its 42 plotted entities would give 2,367,586 in June (86.7340%) and 2,380,058 in November (86.2853%). That changes November's two-decimal result to 86.29%. Adding rounded row percentages also introduces error, giving 86.74% in June.

## Reproduce or update

Download the [June CSV][junCsv] and [November CSV][novCsv]. Run `python3 check.py june.csv november.csv` in that order with the saved files. The [script](check.py) checks all row shares against the table denominator and compares both calculations with the figures above. Registry revisions may change the counts.

**Historical limit.** The [Authority's 2022 discussion, Figure 1 and accompanying note][article] treats TrustPower separately. The [December 2022 export][old] labels entity MERI as Flick Electric, whereas both 2026 tables label MERI as Meridian Energy. Confirm the historical grouping with the Authority before inferring a change from the earlier estimate of about 84%.

**Separate editorial fix.** The [change request][review] concerns the political-neutrality reference. Cite [proposal #907][proposal] directly. [ADR-0025][adr] deals with issues that repeatedly fail to produce a pull request.

[jun]: https://www.emi.ea.govt.nz/Retail/Reports/R_MSS_C?DateTo=20260630&MarketSegment=All&Percent=N&RegionType=NZ&RetailEntity=RPC&_si=p%7C0%2Cv%7C3
[nov]: https://www.emi.ea.govt.nz/Retail/Reports/R_MSS_C?DateTo=20261130&MarketSegment=All&Percent=N&RegionType=NZ&RetailEntity=RPC&_si=p%7C0%2Cv%7C3
[junCsv]: https://www.emi.ea.govt.nz/Retail/Download/DataReport/CSV/R_MSS_C?DateTo=20260630&MarketSegment=All&RegionType=NZ&RetailEntity=RPC&_si=v%7C4
[novCsv]: https://www.emi.ea.govt.nz/Retail/Download/DataReport/CSV/R_MSS_C?DateTo=20261130&MarketSegment=All&RegionType=NZ&RetailEntity=RPC&_si=v%7C4
[old]: https://www.emi.ea.govt.nz/Retail/Download/DataReport/CSV/R_MSS_C?DateTo=20221231&MarketSegment=All&RegionType=NZ&RetailEntity=RPC&_si=v%7C4
[article]: https://www.ea.govt.nz/news/general-news/new-zealands-electricity-retail-market-retail-gross-margins/
[review]: https://github.com/thecolab-ai/the-for-good-project/pull/933#pullrequestreview-4824752719
[proposal]: https://github.com/thecolab-ai/the-for-good-project/issues/907
[adr]: https://github.com/thecolab-ai/the-for-good-project/blob/3c659a7356c5f6bfd822dbca14dab0a81eb53bf4/docs/adr/0025-claim-fail-backoff.md
