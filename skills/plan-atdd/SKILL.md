---
name: plan-atdd
description: Settles what "done" means for one feature as business rules, each pinned down by examples with real values, both sides of every boundary and a rejected case, in the project's domain terms, so that another person can write the tests without asking back. Use when a feature's request is understood and nothing has been designed, tested or built yet.
disable-model-invocation: true
---

# Acceptance file

A sentence like "an expired coupon is refused" can be read several ways: expired at midnight or at the end of the business day, in which time zone, and refused with what message. When the person writing the tests and the person writing the code each choose a reading, their work can agree and still be wrong. This skill settles the meaning with the user before anything is built. It writes one acceptance file: the feature's business rules, each with examples that use real values. The file is finished when another person could write every test from it without asking a question.

Answer the user in their language. Write the file in the same language, unless the project's documents are written in another one.

Write no tests, code or design, even when asked. Say that they come in later steps.

## Read first

- The request and what the conversation has already settled, such as the result of an interview. Read anything the user points to, such as a spec, an issue or user stories.
- The project's glossary of domain terms, if it has one. Look for it by what it is, such as a `GLOSSARY.md` file or a page of domain terms in the docs.
- Anything in `.claude/cunk/` about acceptance criteria or domain terms. Follow it where it differs from this skill.

Code and documents can show how the product behaves today. Use what they show to ask a sharper question, not as a rule.

## Size

One file covers one feature. If the request spans areas that each stand on their own, such as accounts and billing, stop. Propose a split, say which rules go in each part, and ask which part to do first. A rule that needs many examples is usually several rules, so split it.

## Rules come from the user

Every rule in the file comes from the request or from the user's answers. You decide nothing about what the feature must do.

- A rule you think is missing, such as what happens to an empty cart, is a question for the user.
- A vague word, such as "fast", "big", "soon", "recent" or "secure", has no value a test can check. Never choose the value yourself. Ask for it.
- An example whose outcome you do not know is a question, not an example.

Spelling out what a rule already implies is not inventing. "Lock the account after 5 failed logins" means the 5th failure locks it and the 4th does not.

To ask, read `../core-interview/SKILL.md` and follow it. Until the user answers, write the rule with `???` where the missing value goes, and give it no examples.

## Terms

Call each thing by the glossary's word for it. One word names one thing, and one thing has one word.

- If the request uses two words for one thing, such as "coupon" and "voucher", or one word for two things, such as "account" for a login and for a paying customer, ask which is meant, unless the glossary settles it.
- If the file needs a term the glossary does not define, or there is no glossary, define the term in one sentence in the Terms list at the top of the file.
- Word each action and each outcome the same way everywhere in the file. Once "redeems a coupon" is used, do not switch to "applies a code". Then a reader sees at once that two examples end the same way.

## Rules and examples

Number the rules R1, R2, and their examples R1.1, R1.2, so the user and later steps can point at them. Each rule is one line that says what always holds. The rule must be complete without its examples: if an example needs something the rule does not say, add it to the rule.

Each example is one case with real values: who acts, what they do, with which data, and the outcome. Write "Ana, cart of 200.00 EUR", never "a valid order". A line without real values belongs in the rule. Each example shows one behaviour.

Give every rule these examples, and stop there, because more examples of the same kind add nothing:

- The rule doing its job.
- Both sides of every boundary, in the smallest unit the rule cares about: the 4th and the 5th attempt, one second before expiry and the exact second of expiry, 499.99 and 500.00.
- A rejected case: someone or something that must not succeed, and what they are told. When a rule hides an action from some people, add an example where they try the action anyway and are refused.

Write what the person is told, such as "refused, told the coupon has expired". Quote exact message text only when the user gave it.

Use a table when only the data changes between examples. Use Given / When / Then lines when an earlier event changes the outcome. Put what every example of a rule shares in the sentence before its examples.

Describe only business behaviour: what a person does and what they can see happen, in domain words. Leave out endpoints, status codes, screens, buttons, fields, tables and other storage details. If a sentence would have to change when the implementation changes, rewrite it without the implementation. Leave out abuse cases, because a later step adds them.

## The file

```markdown
# Acceptance: coupon redemption

Status: draft

## Terms

- **Coupon**: a code that takes a fixed percentage off one order.

## R1 A coupon is refused from its expiry time on

Ana has never used SAVE10, which gives 10 % off and expires on 2026-04-01 at 00:00:00 UTC. She redeems it on a cart of 200.00 EUR:

| ID | Time of redemption | Outcome |
|---|---|---|
| R1.1 | 2026-03-31 23:59:59 UTC | 20.00 EUR off, total 180.00 EUR |
| R1.2 | 2026-04-01 00:00:00 UTC | refused, told the coupon has expired |

## R2 A customer can redeem a coupon once

**R2.1** First use
- Given: Ana has never used SAVE10.
- When: Ana redeems SAVE10 on a cart of 50.00 EUR.
- Then: 5.00 EUR off, total 45.00 EUR.

**R2.2** Second use
- Given: Ana redeemed SAVE10 on an earlier order.
- When: Ana redeems SAVE10 on a cart of 50.00 EUR.
- Then: refused, told she has already used this coupon. The total stays 50.00 EUR.

**R2.3** Another customer
- Given: Ana redeemed SAVE10 on an earlier order. Bo has never used it.
- When: Bo redeems SAVE10 on a cart of 80.00 EUR.
- Then: 8.00 EUR off, total 72.00 EUR.

## R3 A redemption is answered within ??? seconds when ??? customers redeem at once
```

Translate the labels (Status, Terms, Given, When, Then) into the file's language, and use the same words throughout.

## Check before showing

Reread the file as a tester who has only this file. Fix what fails and check again.

- Could the tester write every test without asking a question?
- Does every rule have the rule doing its job, both sides of each boundary and a rejected case?
- Does every example use real values?
- Does every number come from the request or the user's answers, or follow from them?
- Does each thing have one name, and each name one meaning?
- Is the file free of endpoints, screens and storage details?
- Does every `???` have a question to the user?

## Approval

Save the draft under `.cunk/`. Show the user each rule with its number of examples, and ask the open questions. Fold in the answers, write the examples they make possible, and ask again until no `???` is left.

Then ask the user to approve the file and say where to keep it. If `.claude/cunk/storage.md` names a place for acceptance files, propose that place; otherwise ask. If the Terms list holds new terms and the project has a glossary, offer to add them to it. After approval, set the status to approved and write the file, and any glossary change, only to the place the user chose.
