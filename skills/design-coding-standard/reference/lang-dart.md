# Dart and Flutter

Defaults for programs written in Dart, including Flutter apps. Read it with a kind file: it covers the language, and the kind file covers what the program runs as. Read [base.md](base.md) first for how to read the tables.

## Language and build

| Decision | standard | strict | light | Ask |
|---|---|---|---|---|
| Versions | Dart 3 with sound null safety. The Flutter channel is `stable`, and its version is fixed in one place (the `environment` section of `pubspec.yaml`, or a version manager's file). | same | same | if unclear |
| Analyzer | `analysis_options.yaml` includes `flutter_lints` (or `lints` for a package without Flutter). | includes a stricter set (`very_good_analysis` or equal) and turns on `strict-casts`, `strict-inference` and `strict-raw-types` | `flutter_lints` | if unclear |
| Warnings | `dart analyze` has no findings in CI, including infos. | same | Warnings and errors only | no |

## Format and naming

| Decision | standard | strict | light | Ask |
|---|---|---|---|---|
| Formatter | `dart format`. CI fails when the code is not formatted. | same | same | no |
| Names | `UpperCamelCase` for types, `lowerCamelCase` for members and variables, `lowercase_with_underscores` for files, packages and libraries. | same | same | no |

## Errors

| Decision | standard | strict | light | Ask |
|---|---|---|---|---|
| How a function reports failure | An exception for a failure the caller cannot continue from. A sealed result type for failures that are normal, such as a rejected sign-in. | same | Exceptions | if unclear |
| Catching | Catch a named exception type (`on SomeException`). Never catch `Error`. No empty `catch`. | same | same | no |
| Null assertions | No `!` without a comment that says why the value cannot be null. `late` only for a value that start-up sets. | same | same | no |

## Memory, resources and concurrency

| Decision | standard | strict | light | Ask |
|---|---|---|---|---|
| Futures | Every future is awaited or handled. A future left running on purpose is wrapped in `unawaited` with a comment (lint `unawaited_futures`). | same | same | no |
| Releasing | A `StreamSubscription`, controller, timer or animation is cancelled or disposed by the object that created it. | same | same | no |
| After `await` | A widget checks `mounted` before it uses its `BuildContext`. | same | same | no |
| Heavy work | Work that blocks a frame, such as parsing a large file, runs in an isolate. | same | same | no |

## Security

| Decision | standard | strict | light | Ask |
|---|---|---|---|---|
| Secrets | None in the app or its repo. Anything shipped in an app can be read. | same | same | no |
| Tokens and personal data | Stored in the platform's secure storage, not in shared preferences. | same | same | no |
| Network | HTTPS only. | adds certificate pinning where the file says which hosts | HTTPS only | if unclear |
| Release builds | Built with `--obfuscate` and `--split-debug-info`. | same | not required | if unclear |

## Required tools

| Decision | standard | strict | light | Ask |
|---|---|---|---|---|
| Checks | `dart format --set-exit-if-changed .` and `flutter analyze` (or `dart analyze`) pass. | same | `dart analyze` | no |
| Packages | `dart pub outdated` is read at each release. Pub dependencies are fixed by the committed `pubspec.lock` for an app. | The lock file for a package too | same as `standard` | no |

## Sources

Read for background, nothing copied: Effective Dart; the Flutter documentation on architecture and on app size and performance; the documentation of `flutter_lints` and the Dart analyzer.
