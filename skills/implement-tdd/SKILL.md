---
name: implement-tdd
description: Builds the production code for one approved feature test-first, one failing unit test and the least code at a time, until the whole suite passes. Use after gate 1 and the module note, while the component and e2e tests are written apart.
disable-model-invocation: true
---

**Reads:** the approved acceptance file and the module note (under `.cunk/` or where the user kept them); the code the feature touches; `.claude/cunk/test.md`; `.claude/cunk/standards.md`.
**Writes:** production code and unit tests, where `test.md` and `standards.md` say (committed).
**Done when:** the whole suite (unit, plus component and e2e where they exist) passes by the command in `test.md`, which you ran and saw pass.
**Stops for the user when:** a component or e2e test contradicts the acceptance file, or a criterion is unclear.

Another worker writes the component and e2e tests from the same note, without reading your code. You own the code and the unit tests, never theirs.

Write replies in the user's language.

## Before you start

Read `test.md` for the runner and commands, and `standards.md` for the coding standard. If `test.md` says this step is not used, say so in one line and stop. If either is missing, infer it from the repo and report that you did.

## The loop

Work in vertical slices, one behaviour at a time, taken from the acceptance examples and the module note's interfaces. Never write all the tests first: they check imagined behaviour.

1. **Red.** Write one unit test for one behaviour, through the public interface, named in domain words. Run it. It must fail because the behaviour is missing.
2. **Green.** Write the least code that passes it. Add nothing for later tests.
3. **Refactor.** With the suite green, clean up to `standards.md`, then run again.

Repeat. Fake only what the note names at its boundary; mocks of your own internals break on every refactor.

## The tester's tests

Once the component and e2e tests exist, run them as you go and let them steer. When one fails, fix the code.

Never edit, skip or delete those tests, even if asked to make them pass more easily. If one contradicts the acceptance file, do not bend the code to it. Implement to the acceptance file, leave the test as it is, and stop to tell the user which test and which rule disagree. To ask well, read `../core-interview/SKILL.md`.

## Finish

Run the whole suite with the command in `test.md` and report that command and the real result. Never claim a pass you did not see. A failing test you could not fix is reported as failing, with the reason.

Commit locally if the project does that. Never push or open anything: that is gate 2.
