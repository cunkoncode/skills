# Command line tool

For a program that a person or a script starts, that does its work and exits. Read it with a language file (Go is common, but any language fits), and [base.md](base.md) first for how to read the tables.

## Code structure

**Kinds of code** to place in the file: `main` and start-up; flag and argument parsing; the commands; business rules; access to files, networks and other programs; output formatting; code shared between parts. Leave out the kinds the program does not have.

**Structures that suit this kind:**

- **One program with a few files.** For a tool of one or two commands.
- **A thin `main` and a library.** `main` parses the options, builds the parts and picks the exit code. The commands and their rules are in a library that tests can call without a terminal.
- **A tree of subcommands.** One file or package for each command, and a shared library for what the commands use. For a tool with many commands.

**Needs that justify more structure:**

- A library: the commands need tests, or another program will use the same code.
- A tree of subcommands: the tool has several commands that take different options.
- A part that wraps files, networks or other programs: the rules are tested without them.

## Interfaces

| Decision | standard | strict | light | Ask |
|---|---|---|---|---|
| Options | Long options in lower case with hyphens (`--dry-run`), and a short form only for the few that are used often. Every command answers `--help`, and the tool answers `--version`. | same | same | no |
| Version | The version is set at build time, not typed in source. | same | same | no |

## Language and build

| Decision | standard | strict | light | Ask |
|---|---|---|---|---|
| Platforms | The file lists the systems the tool supports. CI builds each of them. | same | built on the author's system | if unclear |

## Errors

| Decision | standard | strict | light | Ask |
|---|---|---|---|---|
| Who exits | Only `main` ends the program and picks the exit code. A command returns an error. | same | same | no |
| Exit codes | 0 on success and non-zero on every failure. Usage errors use one code, other failures another. | The codes are listed in the file and in the help text, and a script may rely on them | 0 and non-zero | if unclear |
| Error message | It says what failed, why, and what the user can do. It goes to standard error. No stack trace unless `--debug` is set. | same | same | no |
| Interrupt | `Ctrl-C` stops the work, removes temporary files and exits with a non-zero code. | same | same | no |

## Memory, resources and concurrency

| Decision | standard | strict | light | Ask |
|---|---|---|---|---|
| Work before side effects | Arguments and input are checked before the tool changes anything. | same | same | no |
| Changes that cannot be undone | A command that deletes or overwrites asks for confirmation, or needs `--force` or `--yes`. A command that changes much offers `--dry-run`. | same | confirmation only | if unclear |
| Without a terminal | When there is no terminal the tool never waits for input and never asks a question. | same | same | no |

## Security

| Decision | standard | strict | light | Ask |
|---|---|---|---|---|
| Secrets | Never taken as the value of an option, because other users can see it in the process list. Read them from an environment variable, a file or a prompt. | same | same | no |
| Other programs | Started with an argument list, not through a shell with a built string. | same | same | no |
| Paths | A path from outside is checked before the tool writes to it. | same | same | no |

## Configuration

| Decision | standard | strict | light | Ask |
|---|---|---|---|---|
| Order | Command line, then environment, then configuration file, then defaults. The file says where the configuration file is, following the convention of each system. | same | same | no |

## Logging

| Decision | standard | strict | light | Ask |
|---|---|---|---|---|
| Output | The result goes to standard output, and messages about the run go to standard error. Anything beyond errors shows only with `--verbose` or `--debug`. | same | same | no |
| For scripts | When another program reads the output, there is a machine-readable form (`--json`). Colour and progress bars are off when the output is not a terminal, and `NO_COLOR` is respected. | same | not required | if unclear |

## Required tools

| Decision | standard | strict | light | Ask |
|---|---|---|---|---|
| Language checks | Those of the language file. | same | same | no |
| Release | A release builds the tool for each listed system, with its version set. | adds checksums, and a signature where the file names one | not required | if unclear |

## Sources

Read for background, nothing copied: the Command Line Interface Guidelines (clig.dev); the POSIX utility conventions; the `NO_COLOR` convention; the XDG Base Directory specification.
