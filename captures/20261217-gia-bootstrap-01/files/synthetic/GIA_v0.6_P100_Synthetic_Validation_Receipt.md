# GIA v0.6 — P100 Synthetic Validation Receipt

Date: 2026-12-17
VERDICT: PASS_SCOPED (constructor implementation replay on precoded synthetic controls)
Independent review: OPEN | Domain baseline/source-frame freeze: OPEN
PATTERN=OPEN | S01=OPEN | G05=OPEN | CLAIM_PROMOTION=0
No real current or historical cases scored, rescored or classified. No corruption findings promoted.

## 1. Frozen inputs / provenance

Source specification: v0.5 corruption gate and v0.6 baseline/pattern freeze. Read both saved Library texts in full, plus M05 P100.2 and M07 P100.1 receipts; archived normalized extracted texts and their SHA-256 in source_snapshots.json. These are extracted-text snapshots, not claims of original file-byte identity or externally authenticated sources. Original source artifacts left unmodified. This replay checks compatibility, not independent re-extraction of real data.

Before executing the classifier, serialize 40 constructed scenarios (opaque IDs, order shuffled with fixed seed 698), a separately serialized expected-results oracle, and source snapshots; hash all three into PRE_REPLAY_SHA256SUMS. Verify those digests before and after execution. The expected results are not passed to classifier.py; political/context labels are stripped from replay inputs. Because the same constructor authored cases, oracle and code and knows the method, this is masked implementation replay, NOT independently blinded human/LLM coding or a prospective real-data trial. There is no independent coder or evidence adjudicator in this execution.

## 2. Actual results (final corrected harness)

| Test group | Passed / tested |
|---|---:|
| Constructed scenario controls | 40 / 40 |
| Party and historical-frequency metamorphic swaps | 80 / 80 |
| Input event/link ordering invariance | 40 / 40 |
| Nested gate invariants | 40 / 40 |
| Exhaustive corruption gate A–E | 15,552 / 15,552 |
| Exhaustive baseline state combinations | 108 / 108 |
| Frozen extracted-text snapshot integrity | 4 / 4 |
| Legacy receipt contextual compatibility assertions | 9 / 9 |
| Total | 15,873 / 15,873 |

The A–E domain was six possible coded states per condition (affirmative E3, affirmative E4, affirmative E2, contradicted E3, unknown, not applicable) times both states of the unresolved-alternatives guard. Hence 6^5 * 2 = 15,552. Exactly 2^5 = 32 combinations passed the hard gate; 15,520 were blocked. This is exhaustive over the declared discrete fixture vocabulary only, not every possible real evidence configuration. Baseline domain: 3 applicability states × 3 measurement states × 4 grades × 3 exception states = 108. The exception=none code is affirmative support for absence of exceptions, not lack of public record. Grade >= 2 for documented synthetic baseline measurement is an implementation choice, not a universal empirical cutoff; on real data each domain needs specific verification rules.

Party and historical-frequency changes were applied to each input while keeping operative facts fixed and comparing the full normalized classifier output. Historical frequency and political label are not classifier inputs. This establishes implementation invariance, not a guarantee of unbiased evidence selection or upstream coding.

## 3. Boundary verdicts

- B01–B06 and corruption firewall: multiple documented baseline departures did not create qualifying episodes. Authorization, unknown waiver, absent duty, unverified measurement and nonapplicability were preserved as distinct outcomes. False/missing/unresolved A–E inputs cannot be compensated by other elements.
- P01: verified major misconduct remains an established episode; incomplete recurrence frame yields OPEN_RECURRENCE, not a global “isolated” conclusion. Two reports of a single immutable event do not create recurrence; conflicting codings of an event are blocked unresolved.
- P02: requires two separately supported action/application IDs and a matching predeclared specific mechanism signature at E3/E4. Generic similarity or posthoc signature is insufficient. Independent episodes and distinct applications of one continuing scheme are reported separately from unique schemes.
- P03: pair-level recurrence or a verified same continuing multi-act scheme, plus a specific evidence-supported link at E3/E4 and material alternatives addressed. Common political affiliation, weak links or unresolved alternatives were insufficient. A verified continuing scheme can pass P03 even if its two applications have different specific signatures (not a mandatory P02 rung).
- P04: requires an already qualified link plus evidence at E3/E4 supporting a verified governmental process, improperly sustained benefit, repeat implementation/ongoing persistence, resolved alternatives. The institutional linkage must relate to the actual same supported pair; unrelated institutional facts do not qualify. A narrowly verified P04 must not automatically promote S01 or presidential attribution, both intentionally outside this replay.
- A severe single case is not made less serious by lack of recurrence; no numerical severity score or historical grade is computed.
- No actual prevalence, legal guilt, coordination, or capture is inferred from unobserved data. P02/P03/P04 boolean false in the executable record means “gate not passed in the inputs,” not proof of absence.

## 4. Historical compatibility (receipt checks, not case re-score)

M05-A: preserve 697-day Trump II 204 pardon / 32 commutation dated-list observations, 567-day Nixon II 196 / 7, full-administration Trump II warrant totals OPEN, partial reconciliation, group and proclamation caveats. These remain observations, not corrupt episodes. M05-B/C/D OPEN.

M07: preserve 2025 point estimate 0.044 corroborated through shared-source secondary distribution (transport only); independently authenticated official ZIP and 57-year / 171-field comparison still OPEN, 2026 missing (not zero). M07 remains an external contextual indicator, not event classification.

All source snapshot hashes and nine specific receipt-compatibility assertions passed. Relevant source metadata and limitations are kept verbatim in extracted-text snapshots; no original artifacts modified, no historical grades generated.

## 5. Unsuccessful first harness attempt and correction

First executable attempt: 15,831/15,873 (42 reported failures: 28 political/history-swap tests and 14 ordering tests). All 40 expected-result scenario controls and the exhaustive gate checks passed. Investigation found raw Python tuples in pair lists being compared with JSON-decoded lists; the values of the pairs were identical but the container types were not. Example: [('1','2')] vs [['1','2']]. Corrected ONLY the comparison harness to compare JSON-canonicalized structures. The original classifier and frozen input/oracle/snapshot digests were unchanged. Preserved replay_first_attempt.py and replay_receipt_first_attempt_FAIL.json. No hypothesis criteria, expected labels, inputs, or oracle adjusted in response to results. Final replay 15,873/15,873.

## 6. Limits and next gate

This replay validates the encoded v0.6 logic on a finite synthetic domain. It does not test natural-language evidence coding, law/rule applicability, financial/source truth, event identity in messy archives, coverage, human agreement, causal identification, statistical calibration, or the actual presence/absence of a corruption pattern. The code is a conservative pair-level witness implementation; general multiactor graph topologies, edge conflicts, temporal ordering, and multilevel agency-to-executive attribution require further domain-specific specification and separate validation. It does not adjudicate S01 or presidential culpability. Relation labels and geographic/institutional scope must be verified upstream; here they are synthetic pre-coded facts, not independently judged evidence.

Next P100: freeze one domain's baseline registry, eligible population and sampling/source frame, predeclare specific mechanism signatures and temporal/link criteria, then obtain independent mask-coded case review where possible. Recommend a bounded M03/M06 oversight/interference intake as a first risk/misconduct domain (not a presumption of corruption), or M05-B as a structured procedural test. No live scoring authorized by this implementation PASS alone.

## 7. Reproducibility

Unzip replay package. Python 3 standard library only, no network.
1. sha256sum -c SHA256SUMS
2. sha256sum -c PRE_REPLAY_SHA256SUMS
3. python classifier.py fixture_inputs.json masked_results.json
4. python replay.py
5. sha256sum -c PRE_REPLAY_SHA256SUMS
6. sha256sum -c SHA256SUMS

make_fixtures.py is archived as the deterministic constructor; do not regenerate or overwrite the frozen fixtures during the independent replay. The initial failed comparison harness and receipt remain included for audit. Expected outputs and final receipt are packaged. Passing does not close independent review. The artifact hashes prove captured byte integrity, not the truth of the claims.

G05=OPEN | PATTERN=OPEN | S01=OPEN | CLAIM_PROMOTION=0
RELATIVE_GRADING=PROHIBITED | AGGREGATE_RANKING=PROHIBITED | BACKFITTING=PROHIBITED
