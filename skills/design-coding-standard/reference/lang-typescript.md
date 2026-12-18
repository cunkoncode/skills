# TypeScript and JavaScript

Defaults for programs written in TypeScript, and for JavaScript, which follows the same rules without the types. Read it with a kind file: it covers the language, and the kind file covers what the program runs as. Read [base.md](base.md) first for how to read the tables.

## Language and build

| Decision | standard | strict | light | Ask |
|---|---|---|---|---|
| Runtime version | One Node.js long-term-support release, fixed in `engines` and in a version file. For a browser app, the browsers that the project names. | same | same | if unclear |
| Compiler options | `tsconfig.json` has `"strict": true`, `noImplicitOverride` and `noFallthroughCasesInSwitch`. | adds `noUncheckedIndexedAccess` and `exactOptionalPropertyTypes` | `"strict": true` | no |
| JavaScript | `checkJs` is on and public functions have JSDoc types. A new program is written in TypeScript. | same | same | if unclear |
| Modules | ES modules. No import cycle. | same | same | no |

## Format and naming

| Decision | standard | strict | light | Ask |
|---|---|---|---|---|
| Formatter | One formatter, Prettier, with a committed configuration. The linter does not format. CI checks formatting. | same | same | no |
| Names | `UpperCamelCase` for types and classes, `lowerCamelCase` for variables and functions, `UPPER_CASE` for constants. | same | same | no |

## Errors

| Decision | standard | strict | light | Ask |
|---|---|---|---|---|
| Throwing | Only `Error` or a subclass of it. | same | same | no |
| Catching | `catch (error: unknown)`, and the code narrows the type before it uses it. No empty `catch`. | same | same | no |
| Promises | Every promise is awaited or handled (lint `no-floating-promises` and `no-misused-promises`). | same | same | no |

## Memory, resources and concurrency

| Decision | standard | strict | light | Ask |
|---|---|---|---|---|
| Types that escape the checker | No `any`: use `unknown` and narrow it. No `@ts-ignore`: `@ts-expect-error` with a reason is allowed. A non-null `!` needs a comment. | The lint rules forbid all of them, and a deviation is recorded | `any` allowed in tests and in glue code | no |
| Data from outside | Checked at the boundary by one schema validation library that the project picks, because types do not exist at run time. | same | A hand-written check | if unclear |
| Listeners and timers | Whatever code adds, such as an event listener, a subscription or a timer, it removes. | same | same | no |

## Security

| Decision | standard | strict | light | Ask |
|---|---|---|---|---|
| Dynamic code | No `eval` and no `new Function`. | same | same | no |
| HTML | No `innerHTML` or `dangerouslySetInnerHTML` with a value that is not sanitized. | same | same | no |
| Secrets | None in code that is sent to a browser: all of it can be read. On a server, read from configuration or a secret store. | same | same | no |

## Required tools

| Decision | standard | strict | light | Ask |
|---|---|---|---|---|
| Type check | `tsc --noEmit` passes. | same | same | no |
| Linter | ESLint with `typescript-eslint` and its type-checked recommended set. No new finding in CI. | its strict type-checked set | its recommended set | if unclear |
| Packages | The lock file is committed and CI installs from it (`npm ci` or the manager's equivalent). The audit command reports no high severity finding. | same | An audit, not required to pass | no |

## Sources

Read for background, nothing copied: the TypeScript handbook and `tsconfig` reference; the `typescript-eslint` documentation; the Google TypeScript Style Guide; the Node.js release schedule.
