# Coding standard

For everyone who changes gosync, people and agents. CI is not set up yet, so run `golangci-lint run` and `go test ./...` before a commit.

| No. | Rule | Checked by |
|---|---|---|
| R01 | `main.go` reads the arguments, prints and picks the exit code. Everything else is under `internal/`. | Review |
| R02 | Only `main.go` ends the program. | `forbidigo` |
| R03 | Every error is checked. | `errcheck` |
| R04 | An error is wrapped with `%w` and names the file it is about. | `errorlint`, and review for the file name |
| R05 | A function has at most 40 lines. | `funlen` |
| R06 | Every exported name has a comment. | `revive`, rule `exported` |
| R07 | A file is written under a temporary name and renamed when it is complete, because the next run skips a file that exists. | Review |
| R08 | Results go to standard output, errors to standard error. | Review |
