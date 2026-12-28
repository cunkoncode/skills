# roombook

Books meeting rooms in one office building.

- Test: `python3 -m unittest`. It takes 2 seconds and needs nothing.
- Run: `python3 -m roombook.seed /tmp/rb.db`, then `python3 -m roombook.server --port 8080 --db /tmp/rb.db`. Users are in `roombook/seed.py`.
- Commit message: `RB-<number>: <what changed>`. No co-author line.
- Decisions are in `docs/decisions/`.
- Python standard library only. A new package needs an agreement first.
- CI must stop a merge request when a test fails, and must not deploy a commit whose tests failed. Secrets never appear in a log.
