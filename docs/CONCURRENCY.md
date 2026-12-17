# Concurrent multi-AI runtime protocol v2.0 (UD adaptation)

One task owner, one unique session, one isolated branch/worktree; disjoint paths for simultaneous tasks. Role authority is not GitHub account identity. Claims are a cooperative coordination mechanism, not access enforcement. Parallel agent delegation requires user authorization. No shared-memory or model-identity assumption.

For each task **refs/heads/claims/<task>** points at a commit containing claim.json with schema_version=1, protocol_version=2, task, session, status, created_at, base_revision, owned_paths. Legacy missing status means held. Live ref and exact SHA are authoritative. No auto-expiry, stealing claims, or overriding another owner.

Acquisition: read live exact ref; absent -> create held claim commit with parent verified main, then create branch atomically (fail if exists). Released -> child of exact released marker with previous_claim_sha, update ref with exact expected_sha and force=false. Held -> remain read-only or choose another disjoint task. Connector create_tree/create_commit/create_branch or update_ref with expected_sha; Git exact-ref lease. Read branch after any rejection. Research branch starts from integrated main, not metadata commit. Record claim SHA, session, paths in session record. A read-only reviewer does not acquire writer ownership.

Release only after integration or explicit abandonment: verify held ref, owner and SHA; create child marker keeping prior metadata, status=released, released_at, released_from_sha; fast-forward with expected_sha, verify live marker. No deletion/force push needed. A stale owner/changed ref cannot release. Closure-only follow-up may record verified release without reopening substantive research.

Integration: separate integration-<scope> claim for shared state, tasks, governance, tooling. Refresh main before integration; rerun tests, resolve conflicts explicitly, do not discard a newer contribution. Review head and integration SHA must match (or re-review changes). Human approval required; no self-approval, automated promotion or merge. Branch protections are administrative, not proved by this policy.

Initial bootstrap: main begins as neutral charter only. This task's claim and review branch establish the proposed framework; no new case scoring before integration.
