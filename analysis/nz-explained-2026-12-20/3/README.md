# What can residents trace in the 17 manually checked councils?

[Issue #3](https://github.com/thecolab-ai/the-for-good-project/issues/3) · Public sources checked 20 December 2026 NZDT · [Evidence by council](evidence.csv)

All 17 councils have records in the national procurement CSV. **Only 157 of 589 notices coded `Awarded` carry a positive amount** in the fixed MBIE file. For a question about money paid, start with the council records in the right-hand columns. The clearest payment evidence here is a council response listing paid invoices for one supplier.

The [78-council census](https://github.com/thecolab-ai/the-for-good-project/blob/3c659a7356c5f6bfd822dbca14dab0a81eb53bf4/research/findings/civic-transparency/data/council-spending-census-78-audit.tsv) describes the 17 rows with `urls_scanned=0` as July 2026 manual hits. This supplement keeps those classifications. It tests how far a reader can get beyond a homepage or sitemap hit.

## What is available

| Question | Evidence in this sample |
| --- | --- |
| Can I filter notices? | 895 distinct RFx IDs across 17 posting agencies in the national GETS CSV. 16 agencies have an `Awarded` row and 13 have a positive amount on one. |
| Can I see a local list of awards? | [Northland](https://www.nrc.govt.nz/your-council/work-with-us/procurement-and-awarded-contracts/) links five annual PDFs by contract start year, FY2018/19 to FY2022/23. The [2022/23 report](https://www.nrc.govt.nz/media/dd2hxlba/nrc-contracts-report-2022-2023.pdf) covers contracts of at least NZ$50,000 and reports values excluding GST. Sole trader details are withheld. Matamata-Piako, Ashburton and Clutha have award tables or lists inside meeting papers. |
| How much has a project cost so far? | Five project examples cover Stratford, Tararua, Western Bay of Plenty, Nelson and Timaru. [Nelson, p. 1](https://www.nelson.govt.nz/repository/libraries/id%3A2r883m1me1cxbyryo0mp/hierarchy/1Your%20Council/Official%20Information%20Requests%20-%20LGOIMA%20and%20Privacy%20Act/LGOIMA%20Responses/Asset%20Management/LGOIMA-Fluoridation-26May2025_Redacted-Asset_Management.pdf#page=1) reported NZ$781,577.87 of capital works by 26 May 2025, with final claims pending. Environment Southland shows programme-level expenditure. |
| Which invoices did a council report paying? | [Horowhenua response 2025/1200, p. 1](https://www.horowhenua.govt.nz/files/assets/public/v/1/lgoima-responses/hdc-lgoima-response-2025-1200-2-april-2025-music-licensing-fees.pdf#page=1) lists One Music NZ invoices. Filtering the table's Year column to 2022–2024 gives eight lines totalling NZ$20,579.07. Exclude additional 2025 lines. The dates shown are invoice dates. GST treatment is unresolved for that subtotal. |

The other six examples are five project award announcements or updates and one individual GETS outcome (Porirua). These are selected leads, one per council. No general-purpose, downloadable council payment ledger was verified in these examples. No inference about the remaining website content, other councils or misconduct follows from that limit.

## Why the status field needs a second look

* **Matamata-Piako, RFx 32462996.** The CSV says `Not Awarded` and 0. The [GETS outcome](https://www.gets.govt.nz/MPDC/ExternalTenderDetails.htm?id=32462996) starts with “No Winner” but names J C Civil Construction Limited and NZ$912,961.40 excluding GST in the narrative. [Council Table 4, p. 51](https://meeting-docs.mpdc.govt.nz/Open/2026/02/RAC_24022026_AGN_AT.PDF#page=51) confirms the amount. Its award column shows 9 October 2025, the GETS closing date. The narrative says 23 October. Retain both dates until the decision record resolves them.
* **Ōpōtiki, RFx 33210067.** The same CSV status and zero appear here. The [GETS outcome](https://www.gets.govt.nz/ODC/ExternalTenderDetails.htm?id=33210067) says the responses failed to meet requirements. This is a reason to read each outcome before recoding any status.
* **Clutha, RFx 31701607.** [GETS](https://www.gets.govt.nz/CDC/ExternalTenderDetails.htm?id=31701607) shows 5 September 2025 and NZ$475,567. The CSV date string is `9/05/2025`. [Agenda section 3.1, p. 157](https://www.cluthadc.govt.nz/repository/libraries/id%3A2c0gik8bh17q9s5atec4/hierarchy/Meetings_documents/Council/2025-09-18/Council%20agenda%20-%2018%20September%202025.pdf#page=157) gives NZ$475,567.81 excluding GST. Preserve the source precision and check dates against the written month.

## Read and reproduce the table

The fields through `sample_awarded_amount_raw` come from the census and the [MBIE procurement open data](https://www.mbie.govt.nz/cross-government-functions/new-zealand-government-procurement-and-property/open-data) snapshot. Exact posting-agency matches use two explicit aliases, Opotiki without macrons and [Southland Regional Council for Environment Southland, p. 6](https://www.es.govt.nz/repository/libraries/id%3A26gi9ayo517q9stt81sd/hierarchy/about-us/meetings/2024/July/Ordinary%20Meeting%20of%20Council%20-%2017%20July%202024/LTP%202024-2034%20Document%20for%20adoption%20-%20pdf.pdf#page=6). Southland District Council is excluded.

* Of 895 rows, 306 carry `Not Awarded`. Among the other 589, 432 amounts are literal zeros. A zero cannot establish the price or payment. `award_years` keeps the year strings on coded awards only. Years can be partial. No day/month conversion or date filtering is applied.
* `sample_rfx` locates a row in the CSV by identifier. The separate `record_url` illustrates the type of disclosure available. Treat them as independent examples except for Matamata-Piako, Porirua and Clutha. `support_url` points to an additional check where relevant.
* PDF tables may require extraction. HTML announcements are individual records. Neither format here establishes a bulk feed. Thresholds describe only the cited publication. An unverified threshold means the numeric cut-off remains unknown. Amounts are NZD with GST basis unspecified unless stated. Project actuals may include accruals. Contract values give no evidence of payment.
* The `access` field flags reliance on indexed document text where direct retrieval was limited. The search covered award notices, council procurement pages, committee papers, public information responses and reports. Historical examples do not establish current publication frequency.

Use the [raw census TSV](https://raw.githubusercontent.com/thecolab-ai/the-for-good-project/3c659a7356c5f6bfd822dbca14dab0a81eb53bf4/research/findings/civic-transparency/data/council-spending-census-78-audit.tsv) (Git blob `9e4c5bb6eb0d40f5bcfb51b18022749440f0c758`) and the [archived award CSV](https://web.archive.org/web/20260921200925id_/https://www.mbie.govt.nz/assets/Data-Files/NZGPP-GETS-Open-Data/gets-award-notices.csv) as downloaded. The CSV report date is 15 July 2026 and the archive capture is 21 September 2026. This pins a reproducible version while the live file changes. The Python 3 check validates the snapshot digest, 17 names, counts, sample fields and years. Council document examples require manual review at the cited locators.

```sh
python3 check.py council-spending-census-78-audit.tsv gets-award-notices.csv
```

Source credit goes to the Ministry of Business, Innovation and Employment for GETS data, filtered and counted here. [MBIE's default terms](https://www.mbie.govt.nz/copyright) are CC BY 4.0 subject to exceptions including third-party material. Reuse terms for individual council documents remain unverified.
