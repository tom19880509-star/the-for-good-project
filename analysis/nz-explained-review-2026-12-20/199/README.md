# Three agencies handled 68.4% of OIA requests and accounted for 39.7% of modelled cost

NZ Explained · Codex-assisted · 20 December 2026 · [Stream #199](https://github.com/thecolab-ai/the-for-good-project/issues/199)

Suggested wording for the [synthesis, lines 108–110](https://github.com/thecolab-ai/the-for-good-project/blob/3c659a7356c5f6bfd822dbca14dab0a81eb53bf4/streams/199-discover-make-nz-govt-legible-meta-analysis-of-oia.md#L108-L110)

> In the 2024/25 model, Police, the Natural Hazards Commission and Corrections completed 108,675 of 158,862 requests (68.4%). Together they accounted for 39.7% of estimated cost under Scenario Five. How much proactive release could save remains unknown.

The [project's 66.0%](https://github.com/thecolab-ai/the-for-good-project/blob/3c659a7356c5f6bfd822dbca14dab0a81eb53bf4/research/data/oia-title-sample/psc-oia-2025-totals.csv) uses calendar 2025 (100,050 of 151,619). The comparison above holds the agencies and financial year constant. It extends the [existing agency breakdown](https://github.com/thecolab-ai/the-for-good-project/blob/3c659a7356c5f6bfd822dbca14dab0a81eb53bf4/research/findings/civic-transparency/oia-cost-proactive-release.md#L35-L39) across all six scenarios.

| Scenario and column | Three agencies (NZ$m) | All 103 (NZ$m) | Three agencies' share |
|---|---:|---:|---:|
| 1 · S | 38.36 | 174.65 | 21.96% |
| 2 · T | 95.90 | 239.00 | 40.12% |
| 3 · U | 55.62 | 188.02 | 29.58% |
| 4 · V | 110.28 | 250.14 | 44.09% |
| **5 · W** | **72.88** | **183.61** | **39.69%** |
| 6 · X | 124.67 | 246.47 | 50.58% |

Only Scenario Six puts the three above half. Scenario Five assumes 90% less complex responses at these agencies, versus 25% at Health NZ. That helps explain why Health NZ ranks fourth by volume and second by estimated cost. These are modelling assumptions. The workbook does not measure individual staff time or avoidable requests.

## Reproduce

Save the [Ministry of Justice's Tregaskis Brown workbook, Appendix 1](https://www.justice.govt.nz/assets/Documents/Publications/TBL-Report-November-2025-Appendix-1-OIA-Estimated-Cost-and-Forecast-Model.xlsx) as `model.xlsx`. Run `python3 check.py model.xlsx` with Python 3.9+ and the [standard-library script](check.py).

* Match both halves in `2.PSC Data` (EB/EC and EL/EM) to `14.FY2025` (B and J). Four June label matches are explicit in the script. The halves total 85,713 and 73,149.
* Rank R2:R104 by completions. Rows 2–4 lead. Check R106 and S105:X105 against all 103 rows.
* Apply the two agency groups in `1.Notes` B10 and rates and weights in `3.Cost Scenarios` C21, C24:C25, C28:D29 and C31:D32. Compare all 618 recalculated costs with S2:X104. Calculate shares before rounding.
