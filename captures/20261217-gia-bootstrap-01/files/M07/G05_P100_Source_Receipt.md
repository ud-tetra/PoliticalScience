# Governance Integrity Audit — P100 M07 acquisition receipt
## PASS_SCOPED / G05 OPEN — 2026-12-17

Source: V-Dem, Executive corruption index (v2x_execorr), USA, 1969–2025, as returned by V-Dem graph API via Firecrawl's data provider. Provider labels observations v16, release 2026-03; retrieved 2026-12-17T20:32:07.374Z. The archived provider response is not a byte-for-byte copy of the V-Dem downloadable country-year release.

Official graph API: https://v-dem.net/data_analysis/GetGraphData/?country_id=20&question_id=2014&scale=Original&graph_type=Variable
Codebook: https://v-dem.net/documents/70/codebook_v16.pdf (section 5.7.2)
DOI: https://doi.org/10.23696/vdemds26
Citation: Coppedge, Michael, John Gerring, Carl Henrik Knutsen, Staffan I. Lindberg, Jan Teorell, David Altman, Fabio Angiolillo, Michael Bernhard, Agnes Cornell, M. Steven Fish, Linnea Fox, Lisa Gastaldi, Haakon Gjerløw, Adam Glynn, Ana Good God, Allen Hicken, Katrin Kinzelbach, Joshua Krusell, Kyle L. Marquardt, Kelly McMann, Valeriya Mechkova, Juraj Medzihorsky, Anja Neundorf, Pamela Paxton, Daniel Pemstein, Josefine Pernes, Johannes von Römer, Brigitte Seim, Rachel Sigman, Svend-Erik Skaaning, Jeffrey Staton, Aksel Sundström, Marcus Tannenberg, Eitan Tzelgov, Yi-ting Wang, Tore Wig, Steven Wilson and Daniel Ziblatt. 2026. "V-Dem [Country-Year/Country-Date] Dataset v16" Varieties of Democracy (V-Dem) Project. https://doi.org/10.23696/vdemds26.
Source license: CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/). Derived CSV preserves the published point estimates and bounds; source license and attribution retained.

## Schema and interpretation
- One country-year per row; USA, 1969–2025, 57 rows, no duplicate or missing year.
- estimate, codelow, codehigh: published index estimate and lower/upper model uncertainty bounds. SD and coder counts unavailable from this API; no invented values. Do not treat the bounds as a test of pairwise statistical significance.
- Index scale 0–1, higher indicates more estimated executive corruption; combines assessments of executive bribery and embezzlement. Not a proven case count, proportion of corrupt officials, or ratio-scale measure of actual corruption.
- 2026 observations unavailable. Calendar-year data are NOT matched 697-day windows. Transition-year observations do not isolate individual administrations.
- Metadata caveat preserved: live `Data release` line differs from the embedded snapshot: live `5-17.` vs snapshot `5-16.`. Need independently reconcile with official downloadable v16 release before any stronger version claim.
- OWID cross-check returned other countries' 2025 observations instead of the requested USA series; not corroborated. No substituted or fabricated estimates.

## Reproducible result
Replay confirms 57 rows, valid bounds, reported version and variable, and ordinal comparisons of point estimates. 2025 = 0.044 [0.008, 0.067]; 2024 = 0.013 [0.001, 0.019]; difference +0.031 index units. The 2025 point estimate is below 1970–1974 and all four 2017–2020 estimates, equal to 1969. 2017 is the maximum annual point estimate of the acquired series (0.140); Nixon-era annual estimates are not uniform. 1974 is a transition year.

## Claim firewall
This is counterevidence against exceptionalism on M07 as measured through calendar year 2025, not a completed matched comparison or proof of relative underlying corruption. Higher estimate than 2024 does not establish criminal misconduct. Other M01–M06 dimensions remain separately unscored. G05 remains OPEN. Preserve detection non-identifiability E[D]=C*p_d and delayed discovery guard. No composite weighting, no backfitting, no scoring missing evidence as zero.
Next: reconcile release version with official downloadable country-year v16 file, then evaluate independent M01–M06 records under the frozen comparator protocol.

## Replay
Run sha256sum -c SHA256SUMS, then python replay.py, then sha256sum -c SHA256SUMS again. Python standard library only. This is a constructor replay of archived provider data, not independent verification of all upstream data.
