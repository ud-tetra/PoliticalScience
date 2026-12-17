# Governance Integrity Audit v0.4 — P100.2 M05-A clemency baseline
Date: 2026-12-17 | Verdict: PASS_SCOPED | G05=OPEN | CLAIM_PROMOTION=0

## Scope and source hierarchy
Objective: comparable empirical record, no directional hypothesis. Dated listing extraction from the DOJ Office of the Pardon Attorney's 21 linked recipient pages (https://www.justice.gov/pardon/clemency-recipients), and official full-tenure warrant statistics (https://www.justice.gov/pardon/clemency-statistics). Archive metadata in source_manifest.json; hashes of captured normalized listing Markdown in extraction_receipt.json. The statistics snapshot was updated Jan 23 2025; the Trump II listing was updated Dec 14 2026, last recorded grant Dec 2. The interval cutoff is Dec 17 2026. No assertion of completeness through the cutoff; missing reporting is not zero.

## Counting freeze
M05-A: record dated listing observations (P=pardon, C=commutation), using the named president and date on source. One named row or vertical entry = one listing; group rows with an explicit numeric beneficiary count use that count. Multiple explicit named beneficiaries in a single row counted as persons, not instruments. Aliases not separate beneficiaries. Printed Trump II P/C daily headings reconciled against number of named table rows (all heading sums agree). Categorical proclamations and programs recorded separately; no estimate of unknown population. Same date batch not sufficient to identify a single instrument or mass grant. All known amendments, superseding entries and unaccepted conditional entries retained in raw listing measure; sensitivity columns remove explicit flagged entries only, not a deduplication of actual persons. Two exact duplicate Carter pardon rows flagged (one inside matched window); one Biden June 13 2022 superseding entry; one Obama 2016 conditional grant not effectuated; Trump II headings label 3 pardons and 1 commutation as amended. Sensitivity does not resolve all unit differences.
Full-term date assignment includes outgoing-president inauguration-day entries when listed by that president; source-based assignment avoids treating transitions as belonging to the incoming president. Same president consecutive terms partition at new term's Jan 20 date. Nixon II truncated at resignation day Aug 9 1974 (567 calendar dates incl partial last day; do not extrapolate). All other nominal matched windows 697 inclusive calendar dates; Trump II ongoing and incompletely current due listing update. Full Trump II tenure is still ongoing. All no-listed-action zeros mean zero entries in captured list, not zero all clemency or corruption.
M05-A source acquisition is post-target-exposure; protocol freezes before further M05-B/C/D scoring.

## Matched-window and full-term dated-list observations
These are disclosed listing counts, not all unique recipients, official warrant counts, or proven corruption. Numeric group counts included but blanket populations excluded. P and C separate.
| Term | Matched dates | Matched P | Matched C | Full term P | Full term C |
|---|---:|---:|---:|---:|---:|
| Nixon I | 697 | 82 | 15 | 691 | 53 |
| Nixon II | 567 | 196 | 7 | 196 | 7 |
| Ford | 697 | 228 | 18 | 387 | 24 |
| Carter | 697 | 204 | 4 | 546 | 31 |
| Reagan I | 697 | 87 | 3 | 242 | 10 |
| Reagan II | 697 | 57 | 3 | 151 | 3 |
| GHW Bush | 697 | 9 | 1 | 74 | 3 |
| Clinton I | 697 | 41 | 1 | 53 | 3 |
| Clinton II | 697 | 21 | 0 | 343 | 62 |
| GW Bush I | 697 | 0 | 0 | 29 | 2 |
| GW Bush II | 697 | 68 | 0 | 160 | 9 |
| Obama I | 697 | 9 | 0 | 22 | 1 |
| Obama II | 697 | 42 | 20 | 190 | 1715 |
| Trump I | 697 | 7 | 4 | 144 | 94 |
| Biden | 697 | 3 | 81 | 79 | 4170 |
| Trump II | 697 | 204 | 32 | 204 | 32 |

## Full-administration warrant statistics versus listed totals
DOJ explicitly counts warrants with specific inclusion/exclusion rules: class pardons by proclamation and Ford Board grants excluded; multiple forms of relief may count differently depending on number of warrants. Retain differences rather than force reconciliation.
| Administration | Listed P | Listed C | Published warrant P | Published warrant C | Difference P/C |
|---|---:|---:|---:|---:|---|
| Nixon | 887 | 60 | 863 | 60 | 24/0 |
| Ford | 387 | 24 | 382 | 22 | 5/2 |
| Carter | 546 | 31 | 534 | 29 | 12/2 |
| Reagan | 393 | 13 | 393 | 13 | 0/0 |
| GHW Bush | 74 | 3 | 74 | 3 | 0/0 |
| Clinton | 396 | 65 | 396 | 61 | 0/4 |
| GW Bush | 189 | 11 | 189 | 11 | 0/0 |
| Obama | 212 | 1716 | 212 | 1715 | 0/1 |
| Trump I | 144 | 94 | 144 | 94 | 0/0 |
| Biden | 79 | 4170 | 80 | 4165 | -1/5 |
| Trump II | 204 | 32 | OPEN | OPEN | OPEN/OPEN |

Known exact source-scope matches: Reagan, GHWB, GWB, Trump I. Obama has one listed conditional commutation not effectuated; excluding it reconciles the count numerically (not independent proof of the statistical accounting reason). Other differences OPEN. Nixon I's first 697-day window ends Dec 17 1970, one day before a major dated grant batch; disclose calendar-endpoint sensitivity without moving the frozen cutoff. 
The separate proclamation register is a discovered-event register, not exhaustive. Trump II Jan 20 2025 proclamation includes 14 explicitly named commutations separate from the 32 listed on DOJ tables; unknown pardon beneficiary total. Do not add pending-prosecution dismissals. Biden group counts 1499 and 2490 are already included, not new additional observations. Carter and Ford Vietnam clemency and Biden marijuana/military proclamations are not comparable to named recipient lists without denominators.

## M05-B, C, D evidence gates
- Reuters research (June 11, 2026) reported guideline-nonconformance shares Biden <1%, Trump I 14%, Trump II 96%. Verify as reported, not independently replicated or aligned to 697 days; no new inference on corruption. Source: https://www.reuters.com/investigations/forget-doj-trump-pardon-call-bobby-other-influencers-2026-06-11/
- Current DOJ guidance: pardon application waiting interval normally five years after conviction or release, whichever later; waivers available. Apply the version effective at each historical grant, separately for pardons and commutations. Source: https://www.justice.gov/jm/jm-9-140000-pardon-attorney
- 28 CFR 1.11 regulations advisory for DOJ, not limitation on presidential power. Source: https://www.govinfo.gov/content/pkg/CFR-2025-title28-vol1/pdf/CFR-2025-title28-vol1-part1.pdf
- M05-B: classify application path, request/recommendation, eligibility, documented authorized waiver, deviation, unknown separately. Report verified conditional rate and unknown coverage; stratify named vs published groups vs categorical actions; never apply modern regulations retroactively.
- M05-C: record documented pre/post-grant relationship, dates, financial amount if relevant, independent source; tie alone does not establish causation. Treat personal/familial, political affiliation, donations and lobbying as separate observed categories.
- M05-D: require substantiated preferential-treatment finding or comparative evidence with suitable similarly situated applicants. Recipient-only ties cannot identify grant probability or quid pro quo. Include denied and comparable unconnected applicants; if missing, retain OPEN.
- NO-GO: clemency volume, departure from advisory guidance, and documented personal or financial ties cannot individually establish corruption.
M05-A PASS_SCOPED; M05-B/C/D OPEN; M07 provenance OPEN; G05 OPEN; CLAIM_PROMOTION=0.

## Replay
The artifact packages date-only extraction rows with source filenames/line positions, source URLs/status/hashes, tables, code and the DOJ statistics Markdown (public aggregate data). Individual names and conviction details are not reproduced because frequency analysis does not require them.
Run sha256sum -c SHA256SUMS then python summarize_m05.py then sha256sum -c SHA256SUMS. This reproduces summary counts from archived date-only observations and official stats; independent extraction requires reacquiring the 21 original normalized Markdown source pages in sources/ using the URLs in source_manifest.json, verifying hashes where available, then running extract_m05.py. Full raw pages not in package. Constructor replay is not an independent review. No source byte-level authenticity claim.
