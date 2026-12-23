---
name: plan-atdd
description: Settles what "done" means for a feature or a change, as rules with real examples that can be tested. Use when the goal is known and has to be exact before it is designed, built or tested.
disable-model-invocation: true
---

# Write the rules with examples

Write down what must be true when the work is done: rules, each with examples that use real values. The rules are good when another person could write the tests from them without asking a question. Write in the user's language.

If the request covers areas that each stand on their own, such as accounts and billing, propose a split and ask which part to do first.

## Who decides a rule

A rule comes from the request or from the user's answers. Spelling out what a rule already implies is fine: "lock after 5 failed logins" means that the 5th failure locks and the 4th does not.

| You notice | What to do |
|---|---|
| A word with one ordinary meaning, such as "immediately" | Write the rule with that meaning: the first request after it is already refused |
| A word that cannot be tested, such as "fast" or "recent" | Propose a value when the project gives you a reason for one, and mark it `(proposed)`. Otherwise put it under Open |
| A rule that nobody mentioned, such as what happens with an empty cart | Put it under Open as a question, with a recommended answer |
| An example whose outcome you do not know | Put it under Open. It is not an example yet |

The user can then see three things: what they decided, what you proposed, and what is open.

## Terms

Use the project's own words, one word per thing. If the request uses two words for one thing ("coupon", "voucher") or one word for two things ("account" for a login and for a paying customer), ask which is meant. Define a word in one sentence when the project does not define it.

## Rules and examples

Number rules R1, R2 and examples R1.1, R1.2. A rule is one line that says what always holds, and it is complete without its examples. When a line needs "and" to join two things that can fail separately, write two rules.

An example is one case with real values: who acts, with which data, and the outcome. Write "Ana, cart of 200.00 EUR" and not "a valid order". Choose examples that each show something different:

- the rule doing its job
- both sides of each limit, in the smallest unit the rule cares about, such as 499.99 and 500.00
- a refused case, with what the person is told

Use a table when only the data changes, and Given / When / Then when an earlier event changes the outcome.

Describe what someone using the system sees. Leave out how it is built, such as storage and classes.

## Example

```markdown
**Coupon**: a code that takes a fixed percentage off one order.

## R1 A coupon is refused from its expiry time on

Ana has never used SAVE10 (10 % off, expires 2026-04-01 00:00:00 UTC). She redeems it on a cart of 200.00 EUR:

| ID | Time of redemption | Outcome |
|---|---|---|
| R1.1 | 2026-03-31 23:59:59 UTC | 20.00 EUR off, total 180.00 EUR |
| R1.2 | 2026-04-01 00:00:00 UTC | refused, told the coupon has expired |

## R2 A customer can redeem a coupon once

**R2.1** Second use
- Given: Ana redeemed SAVE10 on an earlier order.
- When: Ana redeems SAVE10 on a cart of 50.00 EUR.
- Then: refused, told she has already used this coupon. The total stays 50.00 EUR.

## R3 A redemption is answered within 2 seconds (proposed: the checkout page gives up after 3)

## Open

- Can a coupon be combined with a sale price? I recommend no, because no order does that today.
```

## Reply

Show the rules in the reply, then what is open. Take in the answers and show the rules again.

The rules are ready when nothing under Open changes what gets built. When the user does not know an answer either, leave it open and say what would settle it.
