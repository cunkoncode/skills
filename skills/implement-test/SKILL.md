---
name: implement-test
description: Writes end-to-end and component tests from what the system must do, without looking at how the code does it. Use before the code exists, or to add an independent check to code that already does.
disable-model-invocation: true
---

# Write tests from the outside

Write tests that prove what the system must do. Work from the rules, which can be in the chat, a ticket or a document, and from the public interface.

## What to read

A test written from the code repeats the mistakes of the code. So take what you expect from the rules, and only the names from the code.

| Read | Leave closed |
|---|---|
| The rules, an interface description, a mock | The bodies of functions |
| Names a test has to use: signatures, types, routes, commands, screen labels | Private helpers |
| The existing tests, which show how this project tests | The code's own calculations of the expected value |

When you had to read a function body to make a test run, say which one in the reply. When the rules do not say what should happen, list that as a gap instead of taking the answer from the code.

## Choose the level

Test each rule at the lowest level that still proves it.

| Kind | What it does | What belongs here |
|---|---|---|
| End-to-end | Drives the whole running system as its user does, such as a browser, a command line or HTTP | The few journeys that matter most, with one refusal |
| Component | Calls one module through its public interface, with fakes only for what is outside the project | Every other rule |

Leave unit tests to whoever writes the code.

## Write

- Cover each example in the rules, with its real values. When a rule has no example, test both sides of its limit and a refusal.
- Check what a caller or a user sees: returned values, errors, and what an outside system receives.
- Make each test fail when the behaviour breaks and still pass when only the internals change.
- Name each test for the behaviour, such as "a used code is refused".
- Keep the two kinds apart, in the project's own folders or in `e2e/` and `component/`.

## Examples

| Rule | Kind | Test |
|---|---|---|
| A customer can use a coupon once | Component | Redeem SAVE10 twice for Ana. The second one is refused as already used |
| A customer pays with a coupon | End-to-end | Sign in, add an item of 200.00, enter SAVE10, pay. The receipt shows 180.00 |

## Run

Run both kinds. Before the code exists, a failure because the feature is missing is right. A failure from a typo, an import or a wrong selector is a mistake in the test, so fix it and run again.

## Reply

Give the command and the real result for each kind, the rules that have no test with the reason, and the gaps and contradictions you found in the rules.
