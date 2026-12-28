---
name: setup
description: Writes into the project's CLAUDE.md what is different about this project, such as how it is tested, run, deployed and committed. Use once per project, and again when one of these changes.
disable-model-invocation: true
---

# Record what is different about this project

Write into the project's `CLAUDE.md` what a new session has to know and would not find out by reading the code. Every session reads the whole file, so one short line for each fact.

- **Look for** how to test and what the tests need, how to run the system and see that a change really works, how it is deployed and by whom, how to commit, where the documents are, and what must not be touched.
- **Leave out** what the code or the README already says, such as the architecture, and what holds for every project.
- **Run a command before you write it down,** unless it changes something outside the project.
- **Ask the user what the project cannot tell you,** such as who may deploy and what they keep having to repeat to agents. Write what you know without waiting for the answers.

When the user gives you the fact to record, record that one and finish.
