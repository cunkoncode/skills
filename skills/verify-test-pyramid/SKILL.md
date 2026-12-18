---
name: verify-test-pyramid
description: Checks whether a feature's tests prove every acceptance rule. Use after the tests are written.
disable-model-invocation: true
---

# Check the tests against the rules

Tell the user whether the tests prove every acceptance rule of the feature, and whether each rule is proven at the right level. Report findings only. The user decides what to do with them.

## How to check

For each acceptance rule, find the tests that prove it by what they do, not by their names. Read what each test sets up, what it runs and what it asserts, and judge whether it proves the rule by `../core-test-behavior/SKILL.md`. Run the suite only when reading cannot settle a doubt.

## What to report

| Finding | What it means |
|---|---|
| No test | No test exercises the rule. This matters most. |
| Looks covered | A test carries the rule's name or runs its code, but asserts nothing about the outcome the rule states. |
| Wrong level | The rule is proven at a level that does not fit it. |

The right level for a rule:

| Level | Should hold |
|---|---|
| End-to-end | A few key user journeys, from the user's action to the visible result |
| Component | The rules of one module, through its public interface |
| Unit | The code writer's details, such as one function's edge cases |

A rule that is proven only by a slow end-to-end test, when a component test would do, is at the wrong level. So is a user journey that has no end-to-end test. A suite made mostly of end-to-end tests is too slow and too fragile, and the user should hear that.

## Examples

| Rule | What you find | What you report |
|---|---|---|
| A coupon cannot be used twice | No test applies a coupon twice | No test |
| An expired token is refused | `test_expired_token` calls the check and asserts only that it does not raise | Looks covered: the refusal is never asserted |
| Total is rounded to 2 decimals | Proven only by a browser test that fills the whole checkout form | Wrong level: a component test of the pricing module would do |

## Reply

List the findings, the worst first. For each one give the rule, the test (`file:line`) when there is one, and what is wrong. When every rule is proven at the right level, say so in one line and do not invent gaps.
