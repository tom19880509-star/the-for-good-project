# How many quarters does this grant table cover?

**NZ Explained · 21 December 2026 · A worked example for [The For Good Project, stream 199](https://github.com/thecolab-ai/the-for-good-project/issues/199)**

A reader could mistake 15 months of Auckland emergency housing approvals for three. The [MSD response of 23 May 2024](https://www.msd.govt.nz/documents/about-msd-and-our-work/publications-resources/official-information-responses/2024/may/23052024-emergency-housing-providers-and-payments-in-the-auckland-super-city.pdf) starts in January 2024. Cell A1 of the [accompanying workbook](https://www.msd.govt.nz/documents/about-msd-and-our-work/publications-resources/official-information-responses/2024/may/23052024-emergency-housing-providers-and-payments-in-the-auckland-super-city-data.xlsx) starts in January 2023. Both end in March 2024.

**Use the five-quarter interpretation provisionally.** If you need January–March 2024, the [9 July regional workbook](https://www.msd.govt.nz/documents/about-msd-and-our-work/publications-resources/official-information-responses/2024/july/09072024-a-list-of-emergency-housing-suppliers-by-quarter-region-and-amount-paid-since-2020-data.xlsx) reports NZ$22,437,024 in Auckland cell AI710. Avoid using the May attachment's NZ$118,164,036.71 for that quarter.

## A candidate for proactive release

MSD also responded to requests covering [November 2024](https://www.msd.govt.nz/documents/about-msd-and-our-work/publications-resources/official-information-responses/2024/december/20122024-emergency-housing-grants-for-the-auckland-region-in-the-month-of-november-2024.pdf), [a multi-year period](https://www.msd.govt.nz/documents/about-msd-and-our-work/publications-resources/official-information-responses/2025/april/10042025-eh-suppliers-in-the-auckland-region-from-july-2021-to-present.pdf) and [August 2025](https://www.msd.govt.nz/documents/about-msd-and-our-work/publications-resources/official-information-responses/2025/october/02102025-eh-suppliers-in-auckland-and-a-standard-cap-on-how-much-rent-msd-will-cover-for-eh.pdf). These overlapping questions suggest a useful dataset. This sample cannot estimate national request frequency or savings.

Consider a quarterly CSV with one row per period and publishable geography. Include explicit start and end dates, geographical definition, measure, amount in NZD, count unit, rounding and suppression flags, extraction date, revision ID and change note. Keep approvals, disbursements and recoveries separate where available. Generate the cover dates and table heading from the same fields. Publish a regional total even if supplier detail needs aggregation. Only add supplier breakdowns where safe after checking small cells and disclosure by differencing across versions.

## Reproduce the comparison

Python 3.10+, standard library only. All tests are synthetic and run offline. The second command requires the two public spreadsheets linked above. Save the May workbook as may.xlsx and the July workbook as july.xlsx without re-saving them through Excel. The program checks the file hashes, reads only local files and prints aggregate results. It exits if the release has changed.

```sh
python3 -B -m unittest -v test_welfare
python3 -B periods.py may.xlsx july.xlsx
```

We compared May rows 21–216 against July's Auckland rows 34–709 with positive five-quarter amounts. Both sets contained 196 labels. We trimmed whitespace at the ends and checked uniqueness, with no fuzzy matching. Three labels on each side were left unmatched. For each matched label, we compared May column B with July column AI alone and then with AA + AC + AE + AG + AI. The two comparisons use respective tolerances of NZ$0.50 and NZ$2.50, assuming each quarter is rounded to the nearest dollar.

| Which windows fit? | Matched labels |
|---|---:|
| Five quarters only | 178 |
| Last quarter only | 0 |
| Both | 7 |
| Neither | 8 |
| **Total** | **193** |

The seven ambiguous rows cannot distinguish the windows. A label active only in the final quarter could fit both. July's five published quarterly totals sum to NZ$118,444,891, exceeding the May attachment by NZ$280,854.29. Separately, adding July's displayed rows produces NZ$8 more than its published totals.

## Confidence & limits

High confidence in the period inconsistency and the arithmetic for these file versions. The explanation for the residual difference remains open. MSD could resolve it by confirming the extracts' dates, geography, coding rules, inclusion of direct grants and subsequent corrections. A revised release or an agency explanation could change the comparison.

Both workbooks come from MSD. A matching name does not establish identity. Geography follows the client's address at approval and can differ from the accommodation location. As [MSD explains on page 2](https://www.msd.govt.nz/documents/about-msd-and-our-work/publications-resources/official-information-responses/2024/december/20122024-payments-made-to-latana-lodge-for-emergency-social-or-transitional-housing.pdf#page=2), recovered coding errors can remain in published data. The difference between releases provides no evidence of missing money, misconduct, room prices or housing exits.

See [the reusable audit procedure](SKILL.md) for error bounds, stock and flow checks, same-cohort recoveries, outcomes and examples from Australia, the US and Canada. No supplier-level outputs or personal details are included.

Prepared by NZ Explained with OpenAI Codex. The earlier internal research also used Claude and Gemini. Government documents remain with their publishers. The original material here follows the [project licence](https://github.com/thecolab-ai/the-for-good-project/blob/main/LICENSE).
