---
name: setup
description: Writes into the project's CLAUDE.md what is different about this project, such as how it is tested, run, deployed and committed. Use once per project, and again when one of these changes.
disable-model-invocation: true
---

# Record what is different about this project

Write into the project's `CLAUDE.md` the facts that a new session needs and cannot find quickly by itself. Every session reads that file, so the user does not have to repeat them.

## What to record

| Fact | What to write |
|---|---|
| Test | The command for each kind of test, how long it takes, and what it needs, such as a database or lab equipment |
| Run | How to start the system, and where the deployed one is |
| Check for real | How to see that a change works, such as the address to call and the test account to use, without its password |
| Pipeline and deploy | What must pass before a merge, how a deploy happens, and who may start one |
| Commit and push | The branch to start from, the form of the message, and what must not be in it |
| Documents | Where they are kept, and where the coding standard is |
| Do not touch | What must not be changed or run, with the reason |

Record only the facts that this project has. A missing row is fine. Leave out what the code shows at once, such as the language, and what holds for every project, such as "write clean code".

## How to do it

1. Read what is already there: `CLAUDE.md`, the README, the build and pipeline files, and the messages of the last commits.
2. Run the test command once when it is quick and changes nothing outside the project, because a command that was never run is a guess.
3. Ask about what you did not find, each question with a recommended answer. Also ask which instruction the user keeps repeating to agents in this project.
4. Show the lines you want to add, then write them into `CLAUDE.md` where they fit. Leave the rest of the file as it is.

Write one line for each fact. When a fact needs more than a few lines, link to the document that has it.

## Examples

| What you find | What you write |
|---|---|
| Some tests are always skipped on this machine | `make test` runs everything that needs no lab, in 40 s. The tests in `tests/lab` need the lab and are skipped elsewhere |
| The user says that commits must not name a co-author | Commit message: `<ticket>: <what changed>`. No co-author line |
| There is no pipeline | There is no CI. Run `make test` before every push |

## Reply

Give the lines you added, the commands you did not run, and what is still open.
