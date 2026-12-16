# Tools by language

`code-check` is the script `scripts/code-check` in this skill's folder. Run it with `python3 <skill folder>/scripts/code-check <repo>`. It reads the source with a compiler or linter and prints a short summary. It covers C#, Go and C. For other languages, use text search and say the numbers are approximate.

Each language needs its tool on the machine: the .NET SDK, `golangci-lint` or `gcc`. A language whose tool is missing is reported as skipped.

- `--path Application` limits the report to one folder. The whole repo is still analysed, so references stay correct.
- `--show dead` prints the rows of one kind: `long`, `deep`, `docs`, `async`, `fields`, `types`, `dead`, `deps` for C#, `lint` for Go and C. Ask for rows this way instead of reading result files.

| Language | Runs | Gives | Does not give |
|---|---|---|---|
| C# | Roslyn from the .NET SDK, on source only | method size and nesting, missing docs, `Async` and `_field` naming, files with several types, methods with no reference, folder dependencies | analyzer warnings, vulnerable packages |
| Go | `golangci-lint` with the config beside the script | vet, staticcheck, unused code, unchecked errors, gosec, size and complexity | vulnerable dependencies |
| C | `gcc -fanalyzer -Wall -Wextra` | memory and null errors, compiler warnings | size and complexity |

## Rules

- A tool row is a lead. Open the line before you record a finding.
- When you review a diff, keep only the rows in changed lines. Use `--path` with a changed file or folder.
- A method with no reference may be called by reflection, dependency injection or serialization.
- For C without `compile_commands.json`, include paths and defines are guesses. Report the files that did not compile as not covered.
- Say which tools ran, which were skipped and why.
- `code-check` runs no code from the repo and downloads nothing. Ask before you run `dotnet build`, `make`, `go generate` or tests, because they run code from the repo. Ask before you install a tool or download dependencies.
