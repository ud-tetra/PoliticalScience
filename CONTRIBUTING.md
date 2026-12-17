# Contributing

Boot with BOOTLOADER.md. Verify main, claim a task and use isolated work/<task>/<session>. Read [concurrency](docs/CONCURRENCY.md) and [artifacts](docs/ARTIFACTS.md). Create a unique capture and event, preserve all source limitations, and do not edit earlier captures in place. Corrections are new versions with supersedes paths and rationale.

Run:
```bash
python3 scripts/validate.py
python3 -m unittest discover -s tests -v
```

Inspect and run domain replay only in a disposable copy, under the recorded scope. Open a focused PR with exact head, session, claim, proposed change and checks. Constructor checks, CI, independent method review, independent empirical replication and formal claim promotion are separate states. Integrate only with independent scoped review and human authorization. No self-approval. Server branch protections are a separate administrative control and must not be assumed from documentation.
