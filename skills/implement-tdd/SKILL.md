---
name: implement-tdd
description: Writes code test-first, one behaviour at a time, until the behaviour works and the test suite passes. Use to build a feature or fix a bug once it is clear what the code must do.
disable-model-invocation: true
---

# Write the code test-first

Build the change one behaviour at a time: write one test, run it and see it fail, write the code for that behaviour, run all the tests, and go on to the next behaviour. For a bug, the first test is the bug.

After the first test it is tempting to write the code for the whole request. Every later test then passes at once, and nobody has seen that it can fail. So leave a rule out of the code until its own test has failed, even when the request already states it.

Before you finish, read the request again. Each rule in it needs a test that fails when the rule is broken, and a limit needs one on each side of its edge.

A value that is only set, such as a timeout or a colour, has no behaviour to test. A test that repeats the new value proves nothing, so change the value, run the real thing, and say that it has no test.

Reply in the language the user wrote in.
