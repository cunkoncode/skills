# depot

- Test: `go test ./...`. It takes a few seconds and needs nothing.
- Run: `go run ./cmd/depotd -config config/depot.json`.
- Commit message: `DP-<number>: <what changed>`.
- Go standard library only.
- Jenkins must stop a merge when `go vet`, a test or the coverage (60% of the lines) fails, and it installs on the machines only what passed.
- The code standard is `docs/standard.md`.
