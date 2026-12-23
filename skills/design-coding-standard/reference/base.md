# Base

Read this file for every program. It sets the tiers, the way to read the language and kind files, the layout of the standard file, the way to write a rule and the way to check it with a tool.

## Tiers

The tier says how strict a program's rules are. Each decision in the language and kind files has a value for each tier.

| Tier | For |
|---|---|
| `strict` | Code where a defect after release is costly or dangerous, or hard to fix in the field: firmware shipped in devices, medical, automotive, payments. The rules aim to prevent defects, and every deviation is recorded. |
| `standard` | Product code in normal use. This is the default. |
| `light` | Prototypes, internal tools and one-off scripts. It still records the language version, the formatter and how errors are reported. |

Do not ask the user to name a tier. Ask what a defect costs once the code is released and how hard a release is to fix, then say which tier the answer points to and why. When there is nothing to go on, use `standard` and say that you did.

## Reading a language or kind file

A language or kind file is a list of decisions under the same headings as the sections of the standard file. Each table row is one decision:

| Column | Meaning |
|---|---|
| `standard` | The value to record by default. |
| `strict`, `light` | The value for that tier. `same` means the same as `standard`. |
| Ask | `always`: the user decides, because the answer changes the code a lot or cannot be guessed. `if unclear`: ask only when the repo does not show the answer. `no`: take the value. |

The reference files name the usual tool of a language as a default. The project's own tools win over it: if the project already uses another linter or formatter for the same job, the standard names that one. A tool configuration that the project uses and that works is a strong reason to keep it. To change it, say what the change costs: a new tool to run, rules that existing code fails, checks that are lost.

## Layout of the standard file

The standard file is read by the team as well as by agents. It is a complete coding standard: a developer must be able to follow it without opening another file.

````markdown
# Coding standard

## Programs

| Program | Path | Language | Kind | Tier |
|---|---|---|---|---|

## Common

### Dependencies
### Exceptions

## <Program name>

### Code structure
### Language and build
### Interfaces
### Format and naming
### Errors
### Memory, resources and concurrency
### Security
### Configuration
### Logging
### Accessibility
### Required tools
````

- **Programs** lists each program once. The tier column holds a word and, when it is not obvious, a short reason.
- **Common** holds what is the same for every program. A program section may repeat a heading from Common when the program differs, and then the program section wins.
- **Exceptions** holds each deliberate deviation from a rule that is made later: the place, the rule, the reason, the owner and the date. The standard itself does not list code that differs from it.
- Each program has its own section, in the order above. Leave out a heading that the program has nothing to say about. Keep the heading names exactly as listed, so that a rule is easy to find in every project.
- Under each heading, write the rules as a table of two columns: `Rule` and `Checked by`. Under Code structure, put the table of parts first (see the example).

## Writing a rule

- State every rule that a developer needs to follow the code, in full, so that it can be understood without opening a tool configuration or a reference file. Do not explain the language or the tool.
- Use "must" and "must not". One rule, one line.
- Write each rule so that a reviewer can tell from a diff whether a change breaks it. "Keep the business logic clean" cannot be checked. "`src/domain/` imports nothing from `src/infrastructure/` and no database or HTTP library" can.
- A rule that no tool can check and no diff can show is not a rule. Leave it out.
- Give the reason only when the rule would look wrong without it.

## Checking a rule

The `Checked by` column says what fails when the rule is broken. In this order:

1. **A tool.** For each rule that a tool can check, the column names the tool, the setting and the command or the CI job. Write "not on yet" after a setting that the project's tool configuration does not have. Do not copy a tool's whole rule list into the standard. State each rule the team relies on, once, in words.
2. **Review.** For a rule no tool can check, write `Review:` and what the reviewer looks for in a diff.

| The rule covers | Check with |
|---|---|
| Layout of text (indentation, line ends, final newline) | `.editorconfig` |
| Format | The language's formatter, failing in CI when the code is not formatted |
| Names, errors, unsafe calls, complexity, resource handling | The linter, with the rule enabled and failing in CI |
| Which part depends on which (code structure) | A dependency rule checker: depguard (Go), dependency-cruiser (TypeScript), ArchUnit (Java), ArchUnitNET (C#), import-linter (Python), clang-tidy or include path rules (C, C++). When none exists for the language, a short script in CI that reads the imports |
| Warnings, language version, build options | The build, with warnings as errors |
| Dependencies and vulnerabilities | The lock file, and a license and vulnerability scan in CI |
| Binary size or other budgets | A CI step that fails over the budget |

Use the tools the project already has. A tool the project does not have is a proposal: write its rules as `Review`, name the tool in the reply with what it would add and what it would cost, and add it only after the user accepts.

## Common section

| Decision | standard | strict | light | Ask |
|---|---|---|---|---|
| Adding a dependency | The change that adds it names the reason and the license. The versions are fixed by the language's lock file, which is committed. | Only from an approved list that the file names. Each version is fixed by hash where the tool allows it. | A license check only. | if unclear |
| Known vulnerabilities | The CI run scans dependencies and fails on a high severity finding. | Fails on any finding that has a fix. | A scan, not required to pass. | no |
| Breaking a rule | The code carries a comment with the rule and the reason, at the place. For a rule that a tool checks, this is the tool's own suppression comment with the reason. | Also an entry in the `Exceptions` section with the place, the rule, the reason, the owner and the date. | same as `standard` | no |

## Example

One program section as it would be written, for a command line tool in Go at the `standard` tier:

````markdown
## backup

### Code structure

Thin `main` and a library, because the commands need tests without a terminal.

| Part | Holds | May depend on |
|---|---|---|
| `cmd/backup/` | `main`, flag parsing, exit codes | `internal/` |
| `internal/backup/` | the commands and their rules | `internal/store/` |
| `internal/store/` | disk and remote storage | nothing in this program |

| Rule | Checked by |
|---|---|
| A part imports only the parts in its "May depend on" cell. | `depguard`, rules `backup` and `store` in `.golangci.yml`; `golangci-lint run` |
| Only `cmd/backup/main.go` calls `os.Exit`. | `forbidigo` in `.golangci.yml`, with an exclusion for that file |
| No package is named `util`, `common` or `helpers`. | Review: package names in the diff |

### Format and naming

| Rule | Checked by |
|---|---|
| Code must be formatted with `gofmt` and `goimports`. | `gofmt -l .` prints nothing, in CI |

### Errors

| Rule | Checked by |
|---|---|
| An error must be wrapped once, with `fmt.Errorf("...: %w", err)`, where it gains context. | `errorlint` in `.golangci.yml` |
| An error must be logged or returned, never both. | Review: a function that logs an error and returns it |

### Required tools

| Rule | Checked by |
|---|---|
| `golangci-lint run`, `go test -race ./...` and `govulncheck ./...` must pass before work is reported done. | CI job `check` |
````
