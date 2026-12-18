---
name: implement-test
description: Writes the end-to-end and component tests of a feature before its code exists. Use after the acceptance rules are approved.
disable-model-invocation: true
---

# Write the tests before the code

Write tests that prove each rule of the approved acceptance file, before the code exists. Someone else writes the code at the same time and never sees these tests, so the tests must come only from what the user was promised.

## Do not read production code

Work from the acceptance rules and the module note (and the UI mock, if there is one). A test written from the code repeats the code's mistakes. This also holds for expected text, labels, screens, selectors and routes: take them from the acceptance file, the note or the mock, never from the source or a running build. When one is missing there, say so in the report instead of looking it up.

## Choose the level

Test each rule at the lowest level that still proves it.

| Kind | What it does | How many |
|---|---|---|
| End-to-end | Drives the whole running system as its user does, such as a browser, a command line or HTTP | Only a few key user journeys, refusals included |
| Component | Calls one module through its public interface, with the fakes the note names | Every other rule |

Unit tests are not written here. The code writer writes them, test-first.

## Write

Read `../core-test-behavior/SKILL.md` first, and check each test you write against it.

- One test per example of the acceptance file, with its concrete values. Expected values come from the file.
- Test both sides of each boundary and each refusal the file has.
- Component tests assert what a caller sees: returned values, raised errors, effects visible through the fakes. End-to-end tests assert what the user sees.
- Name each test for the behaviour in domain words, such as "a used code is refused". Cite no criterion ID.

## Keep the kinds apart

It must be clear at a glance which tests are end-to-end and which are component tests. Follow the project's folders and naming. When it has none, use `e2e/` and `component/` folders under the tests folder, and never put both kinds in one file. Take the runner, the way to drive the system and the run command from the project's test notes; when there are none, infer them from the existing tests and report that you did.

## Run

Start the system if the end-to-end tests need it, then run both kinds. A failure because the feature is missing is right. A failure from a typo, an import, a bad selector or a broken fake is a bug in the test: fix it and run again. Reply with the command and the real result, listed by kind, and never a result you did not see.

## Conflicts

The acceptance file decides. When the note or the mock disagrees with it, or a rule cannot be tested as written, stop and say which two things disagree; to ask well, read `../core-interview/SKILL.md`. Otherwise choose and go on, because this step runs between two approvals.
