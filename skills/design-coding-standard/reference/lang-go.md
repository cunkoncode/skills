# Go

Defaults for programs written in Go, whether a service or a command line tool. Read it with a kind file: it covers the language, and the kind file covers what the program runs as. Read [base.md](base.md) first for how to read the tables.

## Language and build

| Decision | standard | strict | light | Ask |
|---|---|---|---|---|
| Go version | The version in `go.mod`. The repo has one version, and it is a release that Go still supports. | same | same | no |
| Static checks | `go vet ./...` has no findings. | same | same | no |
| Packages | No package named `util`, `common` or `helpers`. Code that other modules must not import is under `internal/`. No `init()` function that does work. | same | same | no |
| Package-level state | No mutable package-level variables, except a logger or a metrics registry that start-up sets once. | same | same | no |

## Format and naming

| Decision | standard | strict | light | Ask |
|---|---|---|---|---|
| Formatter | `gofmt` and `goimports`. The build or CI fails when the code is not formatted. | adds `gofumpt` | `gofmt` | no |
| Names | `MixedCaps`, no underscores. Short lower-case package names. A name does not repeat its package (`user.User`, not `user.UserType`). Acronyms keep one case (`ID`, `URL`). A getter is `Name()`, not `GetName()`. | same | same | no |

## Errors

| Decision | standard | strict | light | Ask |
|---|---|---|---|---|
| Returning errors | A function that can fail returns `error` as its last value. The caller checks it. | same | same | no |
| Adding context | An error is wrapped once, where it gains context, with `fmt.Errorf("...: %w", err)`. Callers compare with `errors.Is` and `errors.As`. | same | same | no |
| Handling once | An error is either logged or returned, never both. | same | same | no |
| `panic` | Only for a mistake in the program or a failure during start-up. Never for a failure of input or of an outside system. | same | same | no |
| Error text | Lower case, no final punctuation. | same | same | no |

## Memory, resources and concurrency

| Decision | standard | strict | light | Ask |
|---|---|---|---|---|
| Goroutines | Every goroutine has an owner and a way to stop it: a cancelled context, a closed channel or an `errgroup`. | same | same | no |
| Context | `context.Context` is the first parameter of a function that does input, output or waiting. It is not stored in a struct. | same | same | no |
| Shared data | Data is owned by one goroutine, or guarded by a mutex that sits next to it in the struct. Only the sender closes a channel. | same | same | no |
| Cleanup | `defer` releases a resource right after it is acquired. | same | same | no |
| Interfaces | An interface is declared where it is used, and is small. Functions accept interfaces and return concrete types. | same | same | no |

## Security

| Decision | standard | strict | light | Ask |
|---|---|---|---|---|
| Queries and templates | `database/sql` with placeholders. `html/template`, not `text/template`, for HTML. | same | same | no |
| Randomness | `crypto/rand` for anything secret. | same | same | no |
| Outside calls | Every HTTP client and server sets timeouts. | same | same | no |

## Required tools

| Decision | standard | strict | light | Ask |
|---|---|---|---|---|
| Linter | `golangci-lint run` with a committed `.golangci.yml` that enables at least `govet`, `staticcheck`, `unused`, `errcheck` and `gosec`. No new finding in CI. | adds `gocritic` and `revive` | `go vet` | if unclear |
| Race detector | `go test -race ./...` passes. | same | not required | no |
| Vulnerabilities | `govulncheck ./...` passes. `go mod tidy` leaves no change. | same | A scan, not required to pass | no |

## Sources

Read for background, nothing copied: Effective Go; the Go Code Review Comments; the Google Go Style Guide; the Uber Go Style Guide; the `golangci-lint` documentation.
