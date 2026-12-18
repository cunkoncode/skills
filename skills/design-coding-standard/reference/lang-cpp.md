# C++

Defaults for programs written in C++. Read it with a kind file: it covers the language, and the kind file covers what the program runs as. Read [base.md](base.md) first for how to read the tables.

## Language and build

| Decision | standard | strict | light | Ask |
|---|---|---|---|---|
| Language standard | C++17, or the newest standard that every toolchain of the project supports. Compiler extensions off. | The standard that the chosen rule set supports | C++17 or newer | if unclear |
| Warnings | `-Wall -Wextra -Wpedantic -Wconversion -Wshadow -Wnon-virtual-dtor -Woverloaded-virtual`, and warnings are errors in CI | adds `-Wold-style-cast -Wcast-align -Wundef -Wformat=2` | `-Wall -Wextra` | no |
| Coding rule set | The C++ Core Guidelines checks of `clang-tidy` | MISRA C++:2023 or AUTOSAR C++14, named in the file, with every deviation recorded | none beyond the warnings | always |
| Exceptions and RTTI | Exceptions on hosted platforms for failures that the caller cannot continue from. Not for normal control flow. | The kind file may forbid exceptions and RTTI. If it does, they are off in the build. | same as `standard` | always |

## Format and naming

| Decision | standard | strict | light | Ask |
|---|---|---|---|---|
| Formatter | `clang-format` with a committed `.clang-format`. Its output is the standard. | same | same | no |
| Names | `PascalCase` for types, `snake_case` for functions, variables and namespaces, `UPPER_CASE` only for macros. Checked by `clang-tidy` `readability-identifier-naming`. | same | same | if unclear |

## Errors

| Decision | standard | strict | light | Ask |
|---|---|---|---|---|
| How a function reports failure | Exceptions, or one result type for the whole program where exceptions are off. Not both for the same kind of failure. | The result type, when exceptions are off | The project's existing style | always |
| Checking | A function whose result must be used is marked `[[nodiscard]]`. | same | same | no |
| Casts | `static_cast` and the other named casts. No C-style cast. | same | same | no |

## Memory, resources and concurrency

| Decision | standard | strict | light | Ask |
|---|---|---|---|---|
| Ownership | Every resource is owned by an object that releases it (RAII). No owning raw pointer. `std::unique_ptr` by default, and `std::shared_ptr` only with a reason in a comment. | No `new` or `delete` outside the places the file lists | same as `standard` | no |
| Class rules | Rule of zero. If a class needs a destructor, it also defines or deletes the copy and move operations. | same | same | no |
| Interfaces | `override` on every override, `explicit` on single-argument constructors, `enum class` for new enums. | same | same | no |
| Headers | No `using namespace` in a header. Include guards or `#pragma once`, one of them. | same | same | no |
| Threads | `std::scoped_lock` or `std::lock_guard` for mutexes. No detached threads. An atomic with a memory order other than the default carries a comment. | same | same | no |
| Mixing with C | `extern "C"` only at the boundary with C code. | same | same | no |

## Security

| Decision | standard | strict | light | Ask |
|---|---|---|---|---|
| Input from outside the program | Checked for length and range before use, using `std::span`, `std::string_view` or a size argument instead of bare pointers. | same | A length check | no |

## Required tools

| Decision | standard | strict | light | Ask |
|---|---|---|---|---|
| Static analysis | `clang-tidy` with `bugprone-*`, `cppcoreguidelines-*`, `cert-*`, `performance-*` and `clang-analyzer-*`. No new finding in CI. | adds an analyzer that can check the named rule set | The compiler warnings | if unclear |
| Sanitizers | AddressSanitizer and UndefinedBehaviorSanitizer on the tests. ThreadSanitizer on the tests of code that uses threads. | same | none | no |

## Sources

Read for background, nothing copied: C++ Core Guidelines; SEI CERT C++ Coding Standard; MISRA C++:2023; AUTOSAR C++14 Coding Guidelines; the Clang documentation of `clang-tidy` and the sanitizers.
