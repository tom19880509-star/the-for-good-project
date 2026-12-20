---
name: welfare-release-checks-nz
description: Reconcile public NZ welfare grant releases with inconsistent dates, rounded counts or missing denominators. Use for aggregate data quality checks, case volumes, programme outcomes and recoveries.
---

# Checking public welfare releases

Use public aggregates only. Do not load client records, reverse suppressed cells or attribute anomalies to individuals. Keep the source URL, release date, sheet, row and unit with each calculation. Preserve revised versions separately. See the [worked MSD comparison](README.md) for an example of a quarter and a five-quarter window that both fit some rows.

## Quick start

In this directory, use Python 3.10 or later. No network, credentials or packages are required. Use an unused output filename. For a synthetic example save the following as demo.csv.

```csv
source,row,period,supplier,granted,grants,rounding,max_nights
demo,1,2024-Q1,Example A,106.00,9,RR3,21
demo,2,2024-Q1,Example B,300.00,S,RR3,
demo,3,2024-Q1,Example C,450.00,3,exact,
```

```sh
python3 -B welfare.py demo.csv results.csv
python3 -B -m unittest -v test_welfare
```

Only use trusted, pre-aggregated CSV input. The CSV tool copies labels through to the new file. Use neutral group labels for sharing. Make source, row and period unique together. Enter plain non-negative NZD amounts to cents and whole counts. Flag suppressed or missing inputs as S, TBC or blank. A zero count with positive dollars needs checking. The absence of a computed rate never means zero cost.

## Apply checks in order

1. **Fix the unit and period.** Compare competing interpretations separately. Keep matches to both as ambiguous. Use the window_gap helper only for whole-dollar quarterly displays with an explicit nearest-dollar assumption. Check published totals separately from the sum of rounded rows. Do not add overlapping releases.
2. **Protect the denominator.** Use RR3 only when the release states that counts use random rounding to base three with maximum error two. See [MSD table notes 18–22](https://www.msd.govt.nz/documents/about-msd-and-our-work/publications-resources/official-information-responses/2024/december/20122024-payments-made-to-latana-lodge-for-emergency-social-or-transitional-housing-data.xlsx). For a visible positive n, use n + 2 for the low mean and n − 2 for the high mean. The mean is per grant. Round bounds outwards to cents. For the example above, 106 divided by 11 to 106 divided by 7 gives NZ$9.63–15.15 after outward rounding. This covers count uncertainty only. Leave max_nights blank unless testing an explicit duration assumption. A grant can cover several rooms. Never report the scenario as an observed room rate.
3. **Check the flow.** In Python, case_balance takes opening, created, completed, closing, reopened and removed case counts. The last two default to zero only for series without those flows. Pass None explicitly for any unknown. A nonzero residual calls for reconciliation. [MSD Annual Report 2026, p. 73](https://www.msd.govt.nz/documents/about-msd-and-our-work/publications-resources/corporate/annual-report/2026/msd-annual-report-2026-and-ndar-2026.pdf#page=73) shows how cases opened and closed can be confused across releases.
4. **Compare like with like.** Use cohort_rate only for one debt type, origination cohort and cut-off. Require assessed less cancelled to equal collected plus written off plus remaining. Separate impairment from write-offs. For outcome_gap require matching service, eligibility, exit cohort, denominator and follow-up horizon. Set the respective same_cohort or comparable flag to True only after verifying those conditions. Unknowns return TBC. A lower benefit count alone cannot establish employment.
5. **Seek independent evidence.** For confirmed service intervals, overlap counts shared days with check-out dates excluded. Concurrent bookings may cover different rooms. Check cancellations, rebookings, exceptions and net settlement before investigating further. A single inspection date cannot establish a closure interval.

## What to verify next

| Published example | Evidence to seek |
|---|---|
| [Australia, NDIS provider prosecution](https://www.cdpp.gov.au/case-reports/ndis-provider-put-himself-first-defrauding-19-people-disabilities) | Complaints led to scrutiny of service delivery, overclaims and duplicates. Test actual delivery and allow corrections. [The Amato case](https://www.legalaid.vic.gov.au/explainer-deanna-amatos-robo-debt-case) shows the danger of inferring fortnightly income from annual averages. |
| [New York City, SOTA housing review](https://www.nyc.gov/assets/doi/press-releases/2019/dec/26-SOTA_Release_and_Rpt_12.5.19.pdf#page=9) | Compare placement checks with independent property enforcement and clearance dates. The report distinguishes administrative failings from criminal findings. |
| [US SNAP retailer investigation](https://www.justice.gov/usao-wdky/pr/louisville-business-owner-sentenced-33-months-food-stamp-fraud) | Compare similar providers in the same area and period. Investigators obtained transaction evidence after identifying unusual volumes. |
| [Canada, court file 1051:39545-1](https://www.ised-isde.canada.ca/site/office-superintendent-bankruptcy/en/protecting-public/offences-and-criminal-case-summaries-under-bankruptcy-and-insolvency-act-bia-and-criminal-code) | An internal investigation revealed manipulated payroll and employment records. Check whether nominally separate sources share one operator. [Canada's AERS guide](https://www.canada.ca/en/employment-social-development/programs/ei/ei-list/reports/automated-earnings-reporting-system-guide.html) describes a separate discrepancy referral process. |

These examples suggest questions for authorised reviewers. Check local rules and effective dates before reaching any conclusion. Record the best alternative explanation and what would rule it in or out.
