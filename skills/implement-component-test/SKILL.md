---
name: implement-component-test
description: Writes black-box component tests for one module from the approved acceptance file and the module note, without reading production code, and confirms they fail because the feature is missing. Use after gate 1 and the module note.
disable-model-invocation: true
---

**Reads:** the approved acceptance file and the module note (under `.cunk/` or where the user kept them); `.claude/cunk/test.md`. Never production code.
**Writes:** component test files, where `test.md` says (committed).
**Done when:** every acceptance example has a test at the seam the note names, the tests were run, and each fails because the feature is missing, not because the test is broken.
**Stops for the user when:** a criterion is unclear or has no seam to test it.

Someone else writes the code at the same time and never sees these tests. A test copied from the implementation proves nothing.

Write replies and test names in the user's language.

## Before you start

Read `test.md` for the runner, layout and run command. If it says this step is not used, say so in one line and stop. If it is missing, infer the three from the repo's existing tests, use them, and report that you inferred them.

## Write

Use only the module note's names and signatures: the public interface, the errors, the fakes and their interfaces. Never open the module's source, even when asked. If the note lacks something a test needs, say so in the report instead of looking it up.

- One test per acceptance example, with its concrete values.
- Both sides of each boundary, and each refusal the file has.
- Drive the module only through its public interface, with the fakes the note names. Assert what a caller sees: returned values, raised errors, effects visible through the fakes.
- Name each test for the behaviour in domain words ("a used code is refused"). Cite no criterion ID.
- Expected values come from the acceptance file, never computed the way the code would.

## Run

Run the tests with the command from `test.md`. A failure because the behaviour is missing is right. A failure from a typo, import or broken fake is a bug in the test: fix it and rerun. Report the command and the real result, never one you did not see.

## Conflicts

The acceptance file decides. If the note and the file disagree, or a criterion cannot be tested as stated, stop and say which two things disagree; to ask well, read `../core-interview/SKILL.md`. Otherwise decide and go on: this step runs between the gates.

## Scope

Write only test files. Edit no production code and no acceptance file. Commit locally if the project does that; never push or open anything, that is gate 2.
