---
name: core-test-behavior
description: Checks whether a test proves the behaviour it claims. Other skills read it when they write or review tests.
disable-model-invocation: true
---

# Test behaviour

Judge each test by two imagined edits. Do not run them. Read the test and decide what would happen.

1. **Break the behaviour.** Imagine a wrong value, a skipped effect or a doubled effect. The test must fail. If it still passes, it proves nothing.
2. **Change only the internals.** Imagine renaming a helper, merging two functions or changing the order of internal steps, with every observable result kept the same. The test must still pass. If it fails, it is pinned to the implementation.

Keep a test that passes both checks. Rewrite or delete any other test.

## What counts as behaviour

Behaviour is what a caller can observe through the interface:

- return values
- errors that callers branch on
- state a caller can read back through the interface
- effects on outside systems, such as what an external service receives

Private helpers, internal call order and intermediate data are not behaviour.

## Signs that a test proves nothing

- The expected value is computed the way the code computes it. Take it from a known literal, a worked example or the acceptance rule.
- The assertion is loose: no crash, not null, any value.
- The assertion is on data the test built itself.
- The test says something never happens, and no other test has a case where it would happen.

When you write the code and its test together, write the expected value from the rule before you write the code. A value copied from the code's output passes by construction.

## Signs that a test is pinned to the implementation

- It mocks the project's own modules. Mock only what is outside the project, such as an external service, the clock or randomness.
- It asserts internal call counts or call order.
- It tests a private method.
- It checks a result through a side channel, such as querying the database, instead of reading it back through the interface.
- It asserts an error's message text when callers branch on its type.

## Examples

| The test | The edit it gets wrong | What to write instead |
|---|---|---|
| `total = sum(i.price for i in items)`, then `assert order_total(items) == total` | Break: a wrong formula in the code is repeated in the test, so it passes | `assert order_total([Item(10), Item(5)]) == 15` |
| `assert response is not None` after `create_user(...)` | Break: any wrong user passes | Read the user back with `get_user(id)` and assert its name and email |
| Mocks the project's `PriceCalculator` and asserts `calculate` was called once | Internals: merging the calculator into `Order` fails the test | Call `Order.total()` with real items and assert the total |
| After `create_user`, runs `SELECT * FROM users` and checks the row | Internals: a schema change fails the test | Call `get_user(id)` and assert the result |
| `assert "Card declined" in str(err)` when callers catch `PaymentDeclined` | Internals: rewording the message fails the test | Assert that `PaymentDeclined` is raised |
| Asserts that `notify_admin` was never called, in a test where nothing could trigger it | Break: removing the check in the code still passes | Add a case that should trigger it and assert one email reaches the mail service, then assert none for the case that must not |
| Asserts the mail service received a message with the right recipient and subject | Neither: it fails when the message is wrong and passes after internal changes | Keep it |
