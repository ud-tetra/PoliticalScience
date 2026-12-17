# Immutable evidence and audit trail

Adapted from UD append-only capture and UD-Physics session/claim/artifact workflow. Capture only explicitly authorized project data, and preserve original bytes; no credentials, personal account metadata, private chats, unnecessary personal data, hidden reasoning traces or automatic environment dumps. Avoid raw copyrighted news text; store citations, bounded paraphrases and public-use data with licenses.

| Path | Authority |
|---|---|
| tasks/<id>.json | Scope, priority, dependencies, owned paths; live claims independently checked |
| sessions/<id>/record.json and journal.md | Owner's session, revision/claim, decisions, checks and next action |
| captures/<unique-session-run>/files/ | Immutable intentionally selected original evidence, methods, inputs/code/results |
| captures/<id>/MANIFEST.json | Relative paths, byte sizes, SHA-256, source/provenance, scope/status, supersession |
| events/<unique-id>.json | Append-only immutable event referring to capture and session |
| reviews/ (future) | Separate-context scoped review records; PR discussion can serve as evidence |
| state/CURRENT.md | Integrated milestone navigation (not live claim table or independent claim authority) |

Keep old evidence intact. Corrections new capture/event with supersedes pointer, reason, input/code version and impacted observations. Freeze SHA-256 before target unblinding where possible; don't retrospectively claim blind preregistration. Preserve failed runs. SHA-256 identifies bytes, not factual accuracy or source authenticity. Archive metadata, script/instructions, source URL/version/retrieval time, original vs normalized extraction hash, rules in force, legal/ethical/observational scope, expected test and actual result. Per-claim proposition, evidence grade and independent source lineage; note missing data, denominators, uncertainty, alternatives, actor attribution and allowed conclusions.

ZIPs in the initial capture preserve original package bytes and nested SHA256SUMS; selected members exposed byte-for-byte as navigation/review views, not separate independent evidence. Check archive safety and manifests; inspect code before execution, replay only in a disposable copy; never rewrite archived outputs.

Validation checks filename/path containment, outer hashes, nested ZIP manifests, append-only capture structure, event references and bootstrap state locks; not the truth of evidence. Future additions should validate against exact-base immutability and include independent replay/review. Server-side branch protection and CI require separate verification. See templates.
