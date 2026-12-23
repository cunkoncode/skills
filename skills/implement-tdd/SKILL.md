---
name: implement-tdd
description: Writes code test-first, one behaviour at a time, until the behaviour works and the test suite passes. Use to build a feature or fix a bug once it is clear what the code must do.
disable-model-invocation: true
---

# Write the code test-first

Write one failing test, write the code that makes it pass, clean up, and repeat for the next behaviour. For a bug, the first test is the bug.

Write the tests one at a time. A test written long before its code checks behaviour that you only imagined.

## The loop

1. **Red.** Write one test for one behaviour, through the public interface, named in the words of the project. Take the expected value from the request and not from what the code returns. Run it, and see it fail because the behaviour is missing and not because of a typo or an import.
2. **Green.** Write the simplest code that follows the rule for every input, and not only for the values in the test. Run the test.
3. **Clean up.** With the tests passing, remove duplicates and make the names clear, following the project's coding standard. Run the tests again.

Use a fake only for what is outside the project, such as an external service, the clock or randomness. A test that fakes the project's own modules breaks on every clean-up.

## When a test cannot come first

Some changes have no useful failing test, such as a layout, a configuration value or a database migration. Do not write a test that only repeats the change. Make the change, run it for real, and say in the reply that it has no test and what you ran instead.

## Examples

| Behaviour | Red | Green |
|---|---|---|
| The 5th wrong password locks the account | Five wrong passwords, then the right one, which must be refused. Fails: it is accepted | Count the failures and refuse from the fifth on |
| Bug: three lines of 0.333 show a total of 0.99 | The total must be 1.00. Fails: 0.99 | Round the total once and not each line |
| The button moves to the right | None | Change the layout, open the page, and say that it was checked by looking |

## Tests that are already there

When a test that passed before now fails, the code is the first suspect. Change the test only when the behaviour it checks is meant to change, and tell the user which test and why. When a test contradicts the request, leave it and say where the two disagree.

## Reply

Run the whole suite with the project's own command. Give the command and its real result, and what you built. A test that still fails is part of an honest reply: name it, with the reason and whether it failed before your change.
