# C#

Defaults for programs written in C#. Read it with a kind file: it covers the language, and the kind file covers what the program runs as. Read [base.md](base.md) first for how to read the tables.

## Language and build

| Decision | standard | strict | light | Ask |
|---|---|---|---|---|
| .NET version | The newest long-term-support release that the hosting supports, set in one place (`Directory.Build.props` or the project file). | same | same | if unclear |
| Nullable reference types | On for the whole program (`<Nullable>enable</Nullable>`). | same, and a null-forgiving `!` needs a comment | On for new projects | no |
| Warnings | Warnings are errors in CI (`-warnaserror`). Analyzers run during the build (`EnforceCodeStyleInBuild`, `AnalysisLevel` set to the latest). | adds `AnalysisMode` `All` | Warnings shown, not errors | no |

## Format and naming

| Decision | standard | strict | light | Ask |
|---|---|---|---|---|
| Formatter and style | A committed `.editorconfig` holds the style and naming rules. `dotnet format --verify-no-changes` passes. | same | same | no |
| Names | `PascalCase` for types and public members, `camelCase` for parameters and locals, `_camelCase` for private fields, an `I` prefix for interfaces, an `Async` suffix for methods that return a task. | same | same | no |

## Errors

| Decision | standard | strict | light | Ask |
|---|---|---|---|---|
| How a method reports failure | Exceptions for failures the caller cannot continue from. A result value for failures that are normal, such as a validation error. | same | Exceptions | if unclear |
| Catching | No `catch (Exception)` unless the code logs and handles the error at a boundary, or rethrows with `throw;`. No empty `catch`. | same | same | no |
| `async void` | Only for event handlers. | same | same | no |

## Memory, resources and concurrency

| Decision | standard | strict | light | Ask |
|---|---|---|---|---|
| Async | `async` all the way up. No `.Result`, `.Wait()` or `.GetAwaiter().GetResult()` on a task. A public async method takes a `CancellationToken`. | same | The token is optional. | no |
| Resources | An `IDisposable` or `IAsyncDisposable` is in a `using` or `await using`, or owned by an object that disposes it. | same | same | no |
| HTTP clients | Created through `IHttpClientFactory`, not per request. | same | same | no |
| Shared state | No mutable static state. Shared data that changes is guarded, or owned by one object. | same | same | no |

## Security

| Decision | standard | strict | light | Ask |
|---|---|---|---|---|
| Queries | Parameters only. No SQL built from strings. | same | same | no |
| Secrets | Read from configuration or a secret store. Never in source or in a committed settings file. | same | same | no |
| Unsafe APIs | No `BinaryFormatter`. No custom cryptography: use `System.Security.Cryptography`. | same | same | no |

## Required tools

| Decision | standard | strict | light | Ask |
|---|---|---|---|---|
| Build and analysis | `dotnet build -warnaserror` with the .NET analyzers, and `dotnet format --verify-no-changes`, with no findings. | adds a second analyzer package that the file names | `dotnet build` | if unclear |
| Packages | `dotnet list package --vulnerable --include-transitive` is empty. | same | A scan, not required to pass | no |

## Sources

Read for background, nothing copied: Microsoft's C# coding conventions and .NET Framework Design Guidelines; the documentation of the .NET code analysis rules.
