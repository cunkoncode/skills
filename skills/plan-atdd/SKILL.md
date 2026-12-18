---
name: plan-atdd
description: Writes the acceptance rules of one feature, with examples. Use before designing or building the feature.
disable-model-invocation: true
---

# Acceptance file

Write one acceptance file for one feature: its business rules, each with examples that use real values. The file is done when another person could write every test from it without asking a question. Write it in the user's language.

If the request spans areas that each stand on their own, such as accounts and billing, propose a split and ask which part to do first.

## The user owns the rules

Every rule comes from the request or the user's answers. Spelling out what a rule already implies is fine: "lock after 5 failed logins" means the 5th failure locks and the 4th does not.

| You notice | Do |
|---|---|
| A rule seems missing, such as an empty cart | Ask the user. |
| A vague word such as "fast", "recent" or "secure" | Ask for the value. Choose it only when the user tells you to, and mark it as your choice. |
| An example whose outcome you do not know | Ask. It is not an example yet. |

To ask, read `../core-interview/SKILL.md`. Until the user answers, write the rule with `???` where the value goes and give it no examples.

## Terms

Use the project's own domain terms, one word per thing. If the request uses two words for one thing ("coupon", "voucher") or one word for two things ("account" for a login and for a paying customer), ask which is meant. Define any term the project does not define in one sentence at the top of the file. Word each action and outcome the same way everywhere.

## Rules and examples

Number rules R1, R2 and examples R1.1, R1.2. A rule is one line that says what always holds, and it must be complete without its examples.

An example is one case with real values: who acts, with which data, and the outcome. Write "Ana, cart of 200.00 EUR", never "a valid order". Give each rule these examples and no more:

- The rule doing its job.
- Both sides of every boundary, in the smallest unit the rule cares about: the 4th and 5th attempt, 23:59:59 and 00:00:00, 499.99 and 500.00.
- A rejected case, with what the person is told. When a rule hides an action from some people, show one of them trying it and being refused.

Quote exact message text only when the user gave it. Use a table when only the data changes, and Given / When / Then when an earlier event changes the outcome.

Describe business behaviour only, in domain words. Leave out endpoints, status codes, screens, fields and storage.

## Example

```markdown
# Acceptance: coupon redemption

Status: draft

## Terms

- **Coupon**: a code that takes a fixed percentage off one order.

## R1 A coupon is refused from its expiry time on

Ana has never used SAVE10 (10 % off, expires 2026-04-01 00:00:00 UTC). She redeems it on a cart of 200.00 EUR:

| ID | Time of redemption | Outcome |
|---|---|---|
| R1.1 | 2026-03-31 23:59:59 UTC | 20.00 EUR off, total 180.00 EUR |
| R1.2 | 2026-04-01 00:00:00 UTC | refused, told the coupon has expired |

## R2 A customer can redeem a coupon once

**R2.2** Second use
- Given: Ana redeemed SAVE10 on an earlier order.
- When: Ana redeems SAVE10 on a cart of 50.00 EUR.
- Then: refused, told she has already used this coupon. The total stays 50.00 EUR.

## R3 A redemption is answered within ??? seconds when ??? customers redeem at once
```

## Approval

Save the draft under `.cunk/`. Show the user each rule with its examples and ask the open questions. Fold in the answers and ask again until no `???` is left. Then ask the user to approve the file and where to keep it, suggesting the place where the project keeps its documents if it has one. After approval, set the status to approved and write the file only there. If the project has a glossary and the file defines new terms, offer to add them.
