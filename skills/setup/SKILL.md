---
name: setup
description: Records where the repo keeps documents, which tracker it uses and what its CI must check. Use once per repo, before the first play.
disable-model-invocation: true
---

# Set up a repo

Record the few facts about this repo that an agent cannot find in the repo itself, so that later runs do not ask again. Ask only about what is missing or what the user wants to change.

## What to record

| Item | What to write |
|---|---|
| Where approved documents are kept | The folder for acceptance files and design notes |
| The tracker | Which tracker the project uses, or that it has none |
| What the CI pipeline must do | The checks every change must pass, only when the project has no written CI rules |

Do not record what the repo already shows, such as the test runner and its command, the language, the CI config and the code style. An agent finds these each time. The coding standard is not part of this skill.

## How to do it

1. Look at what is already recorded and at the repo: the project's CLAUDE.md, `.claude/cunk/`, the README, the docs folders, the git remote, the CI files. Skip every item that these already answer.
2. Ask about the rest through `../core-interview/SKILL.md`, each question with a recommendation taken from what you found.
3. Write each answer in a few lines. "This project does not use this" is a valid answer.

## Where to record

Suggest a place and let the user choose. For example, one short file per item in `.claude/cunk/` (`storage.md`, `tracker.md`, `ci.md`), or a short section in the project's CLAUDE.md. Use the place the project already uses for such notes, if it has one.

## Examples

| What the repo shows | What you do |
|---|---|
| `docs/acceptance/` holds acceptance files with an "approved" status | Record that folder and do not ask |
| The remote is on GitHub, but nothing says where work is tracked | Ask which tracker, and recommend GitHub issues |
| `.github/workflows/` exists and no CI rules are written anywhere | Ask what the pipeline must do, and recommend the checks its jobs already run |
| Everything is already recorded | Say so in one line, and change only what the user asks to change |

## Reply

List what you recorded and where, what was already there, and what is still open.
