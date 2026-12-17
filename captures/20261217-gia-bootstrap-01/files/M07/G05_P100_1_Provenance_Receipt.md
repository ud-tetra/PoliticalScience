# Governance Integrity Audit v0.4 — P100.1 provenance reconciliation
Date: 2026-12-17. G05=OPEN. CLAIM_PROMOTION=0. Status: PASS_SCOPED.

**Objective:** comparative measurable evidence without directional hypothesis or composite ranking.

## Metadata
- Official v16 release, March 2026: https://www.v-dem.net/data/the-v-dem-dataset/
- Official v16 codebook §5.7.2: https://www.v-dem.net/documents/70/codebook_v16.pdf#page=332
- Official data identifier: DOI 10.23696/vdemds26.
- v2x_execorr codebook states release range 5–16, years 1789–2025, scale 0–1 (higher worse), components executive bribery and embezzlement; supplemental fields codelow, codehigh, sd. This resolves which metadata line belongs to the published v16 codebook. The previous live 5–17 discrepancy is retained; it does not authenticate the graph API data's version.
- Publisher R package release: https://github.com/vdeminstitute/vdemdata/releases (V16, March 17, 2026); repository access did not yield usable dataset bytes.

## Secondary distribution corroboration
OWID: https://ourworldindata.org/grapher/executive-corruption-index (V-Dem 2026, processed by OWID).
OWID data provider request for USA/1969–2025 returned 174 rows all in 2025; 1 USA row:
USA 2025 corr_exec_vdem__estimate_best=0.044; matches archived graph data exactly.
No historical US series or uncertainty bounds returned. Single-year attempts for 2024 and 2017 produced no rows. Direct CSV request was blocked. Full secondary comparison remains OPEN. Shared original V-Dem source means corroborated transport, not independent measurement.

## Release ZIP blocker
The publisher's country-year full+others v16 CSV requires a registration form:
https://www.v-dem.net/data/the-v-dem-dataset/country-year-v-dem-fullothers-v16/
No fabricated registration information or consent submitted. Independent official release ZIP not available for this replay.

## Frozen comparison
Run python compare_v16.py /path/to/official_release.zip --output comparison.json.
Compare 57 country-year keys and 171 estimate/lower/upper values exactly in decimal arithmetic. Record source SHA-256 and differences; separate 3-decimal half-even report from exact equivalence. Missing or duplicate year/field = BLOCKED. SD, if available, is preserved but not imputed into old extract. Require independent acquisition/version evidence before provenance closure.
Run python test_synthetic.py: 5/5 constructor tests passed (exact, discrepancy, precision-only match, missing, duplicate). Synthetic fixtures derive from the baseline, so they are not evidence of independent agreement.
Baseline source: V-Dem Country-Year Dataset v16 (Coppedge et al., 2026), https://doi.org/10.23696/vdemds26, CC BY-SA 4.0. Archived via provider graph API; version as reported by provider, not independently authenticated.

## Claim firewall
Only metadata and 2025 point estimate cross-distribution match have been verified here. 1969–2025 annual series is not a full matched 697-day comparison; 2026 missing, not zero. No aggregate corruption measure or administration ranking. Proceed to M05 protocol independently while awaiting official ZIP. G05 OPEN.
