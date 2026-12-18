---
name: implement-tdd
description: Writes the code for a feature or a bug fix, test-first. Use after the tests are written.
disable-model-invocation: true
---

# Implement a feature or a bug fix test-first

Write the production code for one approved feature or one bug fix so that the whole test suite passes. You write the unit tests. Another person writes the component and end-to-end tests, or the test that reproduces the bug, and they are the independent check on your code.

## The loop

Work in vertical slices, one behaviour at a time, taken from the acceptance examples and the interfaces in the design. For a bug fix the slice is the bug. Do not write all the tests first, because they would check behaviour you imagined.

1. **Subtract.** Look at the code this slice touches. Remove or simplify what makes this slice simpler, such as dead branches, duplicates and layers with one caller. Keep the diff about the feature or the fix, and tell the user about other cleanups instead of doing them.
2. **Red.** Write one unit test for one behaviour, through the public interface, named in domain words. Read `../core-test-behavior/SKILL.md` and apply it to the test. Run it. It must fail because the behaviour is missing.
3. **Green.** Write the least code that passes it, built from what the rule and its test require.
4. **Refactor.** With the suite green, clean up to the project's coding standard, then run again.

Repeat until the whole suite passes, including the component and end-to-end tests once they exist. Run them as you go and let them steer. Fake only what the design names as a boundary, because mocks of your own internals break on every refactor.

## Fixing a bug

- Fix it at the first place the code made a wrong decision. A guard, a retry, a swallowed error or a clamped value that hides the symptom is not a fix, unless the state it handles is legitimate.
- Make the smallest change that keeps the contracts of the nearby code.
- When the same fault exists in other places, say where, and fix them only when the user asks.

## Subtract before add, and first principles

| Situation | What an agent usually does | What to do instead |
|---|---|---|
| The new rule is close to an existing function | Adds a flag or a parameter and a new branch | Remove the branch the rule makes unneeded, or split the function so both rules stay plain |
| The slice needs a value that another module already computes | Writes a second copy next to it | Call the existing code. When it cannot be called, change it |
| A neighbouring feature uses a service, a factory and an interface | Copies the same three layers for the new feature | Ask what this rule needs. When one function does it, write one function |
| The test passes with five lines | Adds a config option or an extension point "for later" | Stop at the five lines. Add structure when a failing test needs it |
| A helper is used once, in the code you touch | Leaves it and adds another beside it | Inline it, or reuse it, before adding anything |
| The rule does not mention an input case | Adds a validator, a parser or a guard for it | Add only what the rule or a failing test requires |

## Tests written by someone else

You do not edit, skip or delete the component and end-to-end tests. When one fails, fix the code. When one looks wrong, for example it contradicts the acceptance examples, implement what the acceptance examples say, leave the test as it is, and tell the user which test and which rule disagree.

## Existing tests

Do not weaken or delete an assertion of a test that is already in the repo to get the suite green. Change it only when the behaviour it checks really changes under the acceptance rules, and tell the user which test and why.

## Finish

Run the whole suite with the project's test command. Report that command and the real result. A test you could not fix is reported as failing, with the reason.
