# Java

Defaults for programs written in Java. Read it with a kind file: it covers the language, and the kind file covers what the program runs as. Read [base.md](base.md) first for how to read the tables.

## Language and build

| Decision | standard | strict | light | Ask |
|---|---|---|---|---|
| Java version | The newest long-term-support release that the hosting supports, set in the build file (`release`), in one place. | same | same | if unclear |
| Warnings | `-Xlint:all` and warnings are errors in CI. | same | Warnings shown, not errors | no |
| Null handling | A null-checking tool runs in the build (Error Prone with NullAway, or the Checker Framework), with a nullness annotation on public APIs. | same | Public methods check their arguments with `Objects.requireNonNull`. | if unclear |

## Format and naming

| Decision | standard | strict | light | Ask |
|---|---|---|---|---|
| Formatter and style | One formatter and one style check in the build (Spotless with `google-java-format`, or Checkstyle). The build fails when the code is not formatted. | same | The formatter only | no |
| Names | The conventions of the Java language: `UpperCamelCase` types, `lowerCamelCase` members, `UPPER_CASE` constants, lower-case package names. | same | same | no |

## Errors

| Decision | standard | strict | light | Ask |
|---|---|---|---|---|
| Kinds of exception | A checked exception for a failure the caller can handle. An unchecked exception for a mistake in the program. | same | same | if unclear |
| Catching | No `catch (Throwable)`. No empty `catch`. A rethrown exception keeps its cause. | same | same | no |
| `Optional` | Only as a return type. Not a field, parameter or collection element. | same | same | no |
| Returning nothing | A method returns an empty collection, never `null`, for "no items". | same | same | no |

## Memory, resources and concurrency

| Decision | standard | strict | light | Ask |
|---|---|---|---|---|
| Resources | `try`-with-resources for everything that is closed. No finalizers. | same | same | no |
| Threads | Work runs on an executor from `java.util.concurrent`, not on a raw `Thread`. | same | same | no |
| Shared state | Objects are immutable when they can be (`record`, `final` fields). Shared data that changes is guarded, and the guard is named in a comment. | same | same | no |
| Virtual threads | Used only where the code does blocking input and output and the kind file allows it. | same | same | if unclear |

## Security

| Decision | standard | strict | light | Ask |
|---|---|---|---|---|
| Queries | `PreparedStatement` or the persistence framework's parameters. No SQL built from strings. | same | same | no |
| Deserialization | No Java native deserialization (`ObjectInputStream`) of data from outside the program. | same | same | no |
| Secrets | Read from configuration or a secret store. Never in source. | same | same | no |

## Required tools

| Decision | standard | strict | light | Ask |
|---|---|---|---|---|
| Static analysis | Error Prone, and Checkstyle or PMD, run in the build with no findings. | adds SpotBugs | `-Xlint` only | if unclear |
| Dependencies | A dependency vulnerability scan (OWASP Dependency-Check, or the build tool's own audit) runs in CI. | same | A scan, not required to pass | no |

## Sources

Read for background, nothing copied: Google Java Style Guide; Effective Java (Joshua Bloch); SEI CERT Oracle Coding Standard for Java; the documentation of Error Prone and NullAway.
