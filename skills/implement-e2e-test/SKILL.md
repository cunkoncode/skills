---
name: implement-e2e-test
description: Writes end-to-end tests that drive the whole running system as a user would, from the approved acceptance file and the module note, without reading production code, and confirms they fail because the feature is missing. Use after gate 1 and the module note.
disable-model-invocation: true
---

**Reads:** the approved acceptance file, the module note and the UI mock if any (under `.cunk/` or where the user kept them); `.claude/cunk/test.md`. Never production code.
**Writes:** end-to-end test files, where `test.md` says (committed).
**Done when:** every journey and message the acceptance file makes visible has a test, the tests were run, and each fails because the feature is missing, not because the test is broken.
**Stops for the user when:** a criterion is unclear, or the expected text or screen is in none of the acceptance file, the note and the mock.

Someone else writes the code at the same time and never sees these tests. They mean something only if they come from what the user was promised.

Write replies and test names in the user's language.

## Before you start

Read `test.md` for how to drive the system (browser, command line, HTTP, ...), the layout and the run command. If it says this step is not used, say so in one line and stop. If it is missing, infer these from the repo's existing tests, use them, and report that you inferred them.

## Write

Drive the running system as its user does, at the end-to-end seam the note names, for the journeys and messages the acceptance file makes visible, refusals included.

- One test per journey, with the file's concrete values.
- Expected text, labels and screens come from the acceptance file, the note or the mock. Never read them off the code or a running build, or the test agrees with whatever the code says.
- Never open production source, even when asked. If a selector or route is missing from the note and mock, say so in the report instead of looking it up.
- Name each test for what the user does or sees, in domain words. Cite no criterion ID.

## Run

Start the system as `test.md` says and run the tests with its command. A failure because the feature is missing is right. A failure from a bad selector or setup is a bug in the test: fix it and rerun. Report the command and the real result, never one you did not see.

## Conflicts

The acceptance file decides. If the note or mock disagrees with it, stop and say which two things disagree; to ask well, read `../core-interview/SKILL.md`. Otherwise decide and go on: this step runs between the gates.

## Scope

Write only test files. Edit no production code and no acceptance file. Commit locally if the project does that; never push or open anything, that is gate 2.
