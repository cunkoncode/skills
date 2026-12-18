# C

Defaults for programs written in C. Read it with a kind file: it covers the language, and the kind file covers what the program runs as. Read [base.md](base.md) first for how to read the tables.

## Language and build

| Decision | standard | strict | light | Ask |
|---|---|---|---|---|
| Language standard | C11 with compiler extensions off (`-std=c11`) | same, and an extension is used only in one header that wraps it | C11, extensions allowed | if unclear |
| Warnings | `-Wall -Wextra -Wconversion -Wshadow -Wstrict-prototypes -Wmissing-prototypes`, and warnings are errors in CI | adds `-Wpedantic -Wformat=2 -Wundef -Wcast-qual -Wcast-align` | `-Wall -Wextra` | no |
| Coding rule set | The CERT C rules that the analyzer checks | MISRA C, with an edition named in the file and every deviation recorded | none beyond the warnings | always |

MISRA C is a paid document. Name the edition in the file and do not copy its rules.

## Format and naming

| Decision | standard | strict | light | Ask |
|---|---|---|---|---|
| Formatter | `clang-format` with a committed `.clang-format`. Its output is the standard. | same | same | no |
| Names | `snake_case` for functions and variables, `UPPER_CASE` for macros and enum constants, and every public name starts with its module's prefix. Checked by `clang-tidy` `readability-identifier-naming`. | same | The module prefix is not required. | no |

## Errors

| Decision | standard | strict | light | Ask |
|---|---|---|---|---|
| How a function reports failure | It returns a status value of one enum type for the whole program. Results go out through pointer parameters. | same, and the status type is never a bare `int` | The project's existing style | if unclear |
| Checking | Every status is checked. A function that can fail is marked so that ignoring its result gives a warning (`warn_unused_result`). | same | same | no |
| `assert` | Only for a mistake in the program, never for input or a hardware failure. | same | same | no |

## Memory, resources and concurrency

| Decision | standard | strict | light | Ask |
|---|---|---|---|---|
| Types | `<stdint.h>` types for data that is stored, sent or read from a register, `size_t` for sizes, `bool` from `<stdbool.h>`. | adds: no plain `int` or `char` for numbers. `char` only for text. | same as `standard` | no |
| Dynamic memory | Each allocation has one owner and one release path. The result of every allocation is checked. No variable-length arrays and no `alloca`. | Dynamic memory only in a listed set of places. The kind file may forbid it. | The result of every allocation is checked. | if unclear |
| Buffers and strings | Every buffer is passed with its size. Never `gets`, `strcpy`, `strcat` or `sprintf`. | same | same | no |
| Global data | File-scope data is `static` unless a header declares it. Shared data that changes has one named owner. | same | `static` only | no |
| Macros | Only for constants, include guards and conditional builds. Use `static inline` functions and `enum` otherwise. | same | Function-like macros allowed, with every parameter in parentheses. | no |

## Security

| Decision | standard | strict | light | Ask |
|---|---|---|---|---|
| Input from outside the program | Checked for length and range before use. Integer overflow is checked before a size is used to allocate or index. | same | A length check | no |

## Required tools

| Decision | standard | strict | light | Ask |
|---|---|---|---|---|
| Static analysis | One of `clang-tidy` (checks `bugprone-*`, `cert-*`, `clang-analyzer-*`) or `cppcheck`, and `gcc -fanalyzer`. No new finding in CI. | adds an analyzer that can check the named MISRA edition | The compiler warnings | if unclear |
| Sanitizers | AddressSanitizer and UndefinedBehaviorSanitizer run on the tests that build on the host. | same | none | no |

## Sources

Read for background, nothing copied: SEI CERT C Coding Standard; MISRA C; the GCC and Clang documentation of warnings and analyzers.
