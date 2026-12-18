# Native program on Linux

For a C or C++ program that runs on Linux, such as a daemon, a system tool or an agent. Read it with a language file (C or C++), and [base.md](base.md) first for how to read the tables. Code that runs inside the kernel is not covered: it follows the kernel's own coding style.

## Code structure

**Kinds of code** to place in the file: entry point and start-up; command line and configuration reading; the main loop or the event loop; business logic; protocol parsing; access to the operating system (files, sockets, devices, processes); logging; code shared between parts. Leave out the kinds the program does not have.

**Structures that suit this kind:**

- **A few modules.** Source files grouped by function and a `main` that wires them. For a small program.
- **A library and a thin executable.** The logic is a library. The executable parses options, builds the parts and runs. For a program that has tests, or more than one executable.
- **Several processes.** A daemon and one or more clients that talk to it over a socket or a message bus. For a program that needs separate privileges or a crash that stays in one process.

**Needs that justify more structure:**

- A library: tests or a second executable have to link the logic.
- A part that wraps the operating system: logic is tested without real files, sockets or devices.
- Several processes: one part needs privileges that the rest should not have, or a failure must not take the rest down.

## Language and build

| Decision | standard | strict | light | Ask |
|---|---|---|---|---|
| Build system | The one the repo uses (CMake, Meson or Make). Builds are outside the source tree. The build exports `compile_commands.json`. | same | same | if unclear |
| Hardening flags | `-D_FORTIFY_SOURCE=2` (or 3) with optimization, `-fstack-protector-strong`, `-fPIE -pie` and `-Wl,-z,relro,-z,now`. | same, and the flags are checked on the built binary | not required | no |
| Platform code | Calls to the operating system are in one named part. The logic does not call them. | same | allowed anywhere | no |

## Errors

| Decision | standard | strict | light | Ask |
|---|---|---|---|---|
| System calls | The result of each call is checked. `EINTR` is handled. A short `read` or `write` is handled. `errno` is read straight after the failing call. | same | same | no |
| Exit status | The program exits with 0 on success and non-zero on failure. A daemon exits with non-zero when it cannot start. | same | same | no |

## Memory, resources and concurrency

| Decision | standard | strict | light | Ask |
|---|---|---|---|---|
| File descriptors | Each descriptor has one owner and is closed on every path. Every open call sets close-on-exec (`O_CLOEXEC`). | same | same | no |
| Signals | A handler only sets a `volatile sig_atomic_t` flag or writes to a pipe. The main loop shuts down on `SIGTERM` and `SIGINT`. | same | same | no |
| Concurrency model | The file names one: an event loop (`epoll`), threads, or processes. Code that is not thread-safe, such as `strtok` and `localtime`, is replaced by its `_r` version, or is not used in a thread. | same | same | always |
| Threads | Every thread has an owner that joins it. Shared data that changes is guarded, and the guard is named in a comment. | same | same | no |

## Security

| Decision | standard | strict | light | Ask |
|---|---|---|---|---|
| Privileges | The program does not run as root. When it needs a privileged port or device, it opens it first and then drops privileges. | same, and a systemd unit (or equal) limits it further (`NoNewPrivileges`, `ProtectSystem`, a system call filter) | not required | if unclear |
| Input | Everything from a socket, file, environment variable, argument or message is untrusted, and checked for length and range before use. | same, and parsers are fuzzed | same as `standard` | no |
| Running other programs | No `system()` and no `popen()` with a string that contains outside data. Use `execve` with an argument array. | same | same | no |
| Files | A file is opened first and then checked through its descriptor, not checked and then opened. Temporary files come from `mkstemp`. | same | same | no |

## Configuration

| Decision | standard | strict | light | Ask |
|---|---|---|---|---|
| Sources | One order of precedence, written down: command line, then environment, then file, then defaults. The defaults are safe. | same | same | no |

## Logging

| Decision | standard | strict | light | Ask |
|---|---|---|---|---|
| Where | A daemon under systemd writes to standard error or the journal. It does not detach itself. Levels are used. | same | same | no |
| What | No secrets and no personal data. | same | same | no |

## Required tools

| Decision | standard | strict | light | Ask |
|---|---|---|---|---|
| Analysis | The language file's static analysis, using `compile_commands.json`. | same | same | no |
| Sanitizers | The language file's sanitizers on the tests, and ThreadSanitizer for code with threads. | same, and `valgrind` or an equal tool on a run of the program | not required | no |
| Fuzzing | Not required. | Each parser of outside data has a fuzz target that runs in CI for a set time. | not required | if unclear |

## Sources

Read for background, nothing copied: the man pages of the system calls in use; systemd documentation on service hardening; the OpenSSF compiler options hardening guide; SEI CERT C and C++ Coding Standards.
