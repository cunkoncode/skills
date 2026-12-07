---
name: atdd
description: Turns a feature's acceptance criteria and threats into acceptance.md. Use when a feature's criteria are settled and nothing has been designed or built yet.
disable-model-invocation: true
---

Turn acceptance criteria into an `acceptance.md` for one feature: each business rule, pinned down by concrete examples, in the words of the domain.

The file holds only business requirements; the rest is decided later, from this file. Write no tests, code, or design, even when asked: say that this step writes only acceptance.md.

No open question goes in the file. Where the criteria leave something out, write `???` in its place and ask about it in chat.

## Inputs

Every project keeps these in its own place and format, so look for them by what they are, not by file name:

| Input | What counts | If none is found |
|---|---|---|
| Criteria | acceptance criteria, requirements, user stories, a spec, an issue | Take them from the user's request |
| Threats | a threat model, abuse cases, security requirements | Go on without them, and say so in the Sources line. |

Use what the user points to first: a path, a link, or text earlier in the conversation. Otherwise look where the project keeps its docs, such as a docs folder or a folder per feature. If several candidates fit and you can't tell which one is meant, ask. Name every source you used in the Sources line, with its path.

Keep the IDs the criteria and threats already have. If they have none, number them AC1, AC2, … and T1, T2, … in source order.

Write `acceptance.md` beside the criteria, in the project's folder for that feature. If the project has no such folder, use `docs/features/<feature>/acceptance.md`.

## Workflow

Copy this checklist into your reply and tick it off as you go:

```
- [ ] 1. Read the inputs; note what is missing
- [ ] 2. Size check
- [ ] 3. Testability check; list the gaps
- [ ] 4. Rules and examples
- [ ] 5. Write acceptance.md, with ??? for each gap
- [ ] 6. Self-check, fix, repeat
- [ ] 7. Show the user the summary and the open questions; wait
- [ ] 8. Fold in the answers; repeat until confirmed
```

[Complete example](#complete-example) at the end shows a finished file with gaps, and the chat message that goes with it.

### 2. Size check

One acceptance.md covers one feature. Stop if the criteria span several areas that each stand on their own (identity and inventory, say) or hold more than about 15 criteria. Propose a split by area, list the criteria in each part, and ask which part to do first.

### 3. Testability and gaps

A criterion is testable when it names a trigger, an observable outcome, and every number the outcome depends on. Each of these is a gap:

- A trigger, an outcome, or a number is missing ("export is fast": fast for how many rows, measured how?).
- The criterion can be read two ways, and the examples would differ between them.
- A threat works against a rule, or the criteria don't say how to stop it (locking accounts after failures lets anyone lock someone else's account).

Spelling out what a criterion already implies is not a gap: "lock after 5 failures in 15 minutes" means the 5th failure locks and the 4th does not. Neither is the wording of a message: write what the person is told ("told the account is locked"), and quote exact text only when the criteria give it.

Never fill a gap with a sensible guess. An invented threshold becomes a test, and then a requirement nobody chose. Write `???` exactly where the missing piece would go (`95 % of exports of ??? rows finish within ??? s`, or `???` in an outcome cell), so a reader sees what is missing and nothing else is guessed. For a criterion whose meaning is unknown, quote it as the section heading and write `???` as its only line.

Every `???` matches one open question asked in chat, under the same criterion ID.

### 4. Rules and examples

For each criterion and each threat, state the rule in one line, choose its examples and their form, and write them out. Write everything the criteria settle; put `???` only where they don't.

#### What examples are for

A rule written as a sentence can be read several ways. The rule is the section heading: one line saying what always holds (list its parts under the heading if it has several). An example is one case with concrete values: these values, this action, this outcome. Each example becomes one acceptance test, and together they show where every limit falls and who is refused.

A line with no concrete values ("a locked account can't log in") is a rule, not an example: put it in the heading or the list under it. The rule must be complete without its examples; if an example needs something the rule doesn't say, add it to the rule.

#### Choosing examples

Pin each rule down with a few examples:

- **Key example:** the rule doing its job.
- **Boundary:** one example on each side of every limit, such as 499,999 and 500,000, the 4th and 5th attempt, or one second before expiry and the moment of expiry.
- **Forbidden side:** for a rule that restricts something, someone who must not be able to do it, and what they get back. "Users see only their own invoices" needs "user A asks for user B's invoice" as much as it needs the happy path.

Stop there. More examples of the same rule add cost without adding meaning.

**Hiding is not refusing.** When a criterion says some users don't see an action, add a forbidden-side example where those users try the action anyway and are refused.

**Abuse cases.** For each threat, write at least one abuse example in its own section under the threat's ID, told as the attacker would try it. If the threats already come as abuse cases, use those. A threat that no automated test can show, such as one that needs a config review, goes in the Not automated line with the reason.

#### Forms

Pick the form by what varies in the rule:

| What varies | Form |
|---|---|
| Only the data: inputs map to an outcome | Example table |
| A state and the events that change it | State table |
| A sequence where order matters, or an attack | Step example |

**Example table.** A lead sentence says who does what; the table gives one example per row, each with its own ID. A role × action permission matrix is an example table too: one row per pair, with the forbidden pairs included. Add a Note column only when it helps the reader see why a row is there. AC1 and AC2 in the [complete example](#complete-example) are example tables.

**State table.** One row per state and event; when more than one event matters, add an Event column. A pair that matters but that the criteria don't settle is a gap: mark it `???`.

```markdown
## AC2 An order can be cancelled until it ships

The customer cancels their order:

| ID | Order is | Outcome | Order becomes |
|---|---|---|---|
| AC2.1 | placed | cancelled | cancelled |
| AC2.2 | paid | cancelled, payment refunded in full | cancelled |
| AC2.3 | shipped | refused, told the order has shipped | shipped |
| AC2.4 | cancelled | refused, told the order is already cancelled | cancelled |
```

**Step example.** Use this when the order of steps is the point (something done earlier changes what happens later), for a journey from start to finish, and for abuse examples. Bold ID and a short name, then up to three labelled lines: what has happened before, the action, the outcome. Leave out the Before line when nothing needs to have happened. A journey's When may chain actions with "then". AC3 and T1 in the [complete example](#complete-example) are step examples.

#### Writing examples

- **Actions, not mechanics.** "Ana asks what shipping costs", "Bob sets a new password", never a button, a page, or a request.
- **Outcomes a person can check.** What happens and what the person is told: "refused, told the order has shipped", "a refund of 120,000 is issued". Write it where it is used when you can. If the same long outcomes or starting states recur across many rules, define them once in a table at the end of the file and use their names.
- **One wording per action and per outcome.** Once "redeems a coupon" is used, don't switch to "applies a code". The same outcome reads the same everywhere, so readers and agents see at once that two examples end the same way.
- **A refusal that must reveal nothing.** Write its outcome word for word like the outcome for something that doesn't exist, and say so in a Note: "same as for an unknown invoice".
- **Shared values in the lead sentence.** What every row of a rule shares (who acts, which coupon, its discount and expiry) goes in the sentence before the table.
- **Concrete values.** "Ana, cart 99,000, outer zone", never "a valid order".
- **One behaviour per example.** One action; its outcome is about that action.
- **IDs.** Every example has the ID `<criterion>.<n>`, such as `AC2.3` or `T1.1`. Tests carry this ID in their names, so coverage can be traced back.

#### Needed to test

List what a test must be able to control or observe that the actions and outcomes alone don't give, with the IDs of the examples that need it. Each one becomes a requirement on the design: something the system has to allow. Say what is needed, not how to provide it: "set the current time", "see whether a refund was issued", "send two redemptions at the same moment".

### 5. Write acceptance.md

Always use this structure, in the language of the criteria, with the labels for that language. Keep the IDs as they are.

````markdown
# Acceptance: <feature>

- **Status**: draft
- **Sources**:
    - <criteria path>
    - <threats path, or "no threat model found">
    - <"answers in chat, <date>", if any>
- **Needed to test**:
    - <need> (<example IDs>)
- **Not automated**:
    - <criterion or threat>: <why>

## AC1 <rule in one line>

<example table, state table, or step examples>

## T1 <threat, stated as the rule it breaks>

<step examples, told as the attacker would try it>
````

- Sections follow the criteria in source order, then the threats.
- Leave out the Needed to test line when nothing is needed. Keep the Not automated line, with "nothing", so readers know it was considered.

Labels by language:

| English | Vietnamese |
|---|---|
| Status: draft / confirmed / confirmed except <IDs> | Trạng thái: nháp / đã xác nhận / đã xác nhận trừ <ID> |
| Sources | Nguồn |
| no threat model found | không tìm thấy threat model |
| answers in chat, <date> | trả lời trong chat, <ngày> |
| Needed to test | Để kiểm được cần |
| Not automated | Không kiểm tự động |
| Before / When / Outcome | Trước đó / Khi / Kết quả |
| Note | Ghi chú |

For another language, translate the labels once and use the same words throughout the file.

### 6. Self-check

Reread acceptance.md from the top, as a reader who knows nothing else would. Fix what fails and check again, until every item holds.

- Every criterion and threat has its own section, or a reason in the Not automated line.
- Every example has concrete values and an ID; a line without concrete values is in the rule, not among the examples.
- The same action and the same outcome are worded the same way everywhere in the file.
- Every limit has an example on each side of it. Every restricting rule has a forbidden-side example.
- Everything a test must control or observe beyond the actions and outcomes is in the Needed to test line, with the IDs of the examples that need it.
- No number appears that the criteria or the user's answers don't give or imply.
- Every `???` has a question for the chat; no question is written in the file.
- Nothing names an endpoint, status code, screen layout, selector, click, table, class, or library.

### 7. Show the user

Write the chat message as the one in the [complete example](#complete-example): the path, each section with its rule and number of examples (mark the ones with `???`), the Not automated line, then the open questions, the most blocking first, each with one answer that would make it testable. Ask the user to answer and to confirm or correct the rest. Then end your turn and wait.

### 8. Answers and confirmation

When the user answers, replace each `???` it settles, write the examples that depended on it, and add "answers in chat, <date>" to the Sources line. Show the summary again with any questions that remain.

The status stays draft while any `???` remains. When the user confirms, set it to confirmed; if they confirm while gaps remain, write the IDs still open, as in "confirmed except AC4". Don't start on design, tests, or code.

## Complete example

The criteria are AC1 "a coupon is redeemed at most once per account", AC2 "a coupon can't be used from its expiry time on", AC3 "checkout shows the discount", and AC4 "redemption is quick". The threats are T1 "two parallel requests redeem the same coupon twice" and T2 "guessing valid codes". AC4 gives no number, and the criteria don't say how T2 should be stopped.

The file:

````markdown
# Acceptance: coupon-redeem

- **Status**: draft
- **Sources**:
    - docs/features/coupon-redeem/spec.md
    - docs/features/coupon-redeem/threat-model.md
- **Needed to test**:
    - set the current time (AC2.1, AC2.2)
    - send two redemptions at the same moment (T1.1)
    - send redemptions at a set rate for a sustained period (AC4.1)
- **Not automated**: nothing

## AC1 A coupon is redeemed at most once per account

A customer with an empty cart redeems SAVE10 (10 % off, expires 2026-04-01 00:00 UTC):

| ID | Customer | Has redeemed SAVE10 before | Outcome | Note |
|---|---|---|---|---|
| AC1.1 | Ana | no | 10 % off Ana's cart | key example |
| AC1.2 | Ana | once | refused, told she has already used this coupon | |
| AC1.3 | Eve | no | 10 % off Eve's cart | Ana's use doesn't block Eve |

## AC2 A coupon is refused from its expiry time on

Ana, who has never redeemed SAVE10, redeems it (SAVE10 expires 2026-04-01 00:00 UTC):

| ID | Time of redemption | Outcome | Note |
|---|---|---|---|
| AC2.1 | 2026-03-31 23:59:59 UTC | 10 % off Ana's cart | one second before expiry |
| AC2.2 | 2026-04-01 00:00:00 UTC | refused, told the coupon has expired | at expiry |

## AC3 Checkout shows the discount after redemption

**AC3.1** Discount on checkout
- Before: Ana has a cart of 200,000 and has never redeemed SAVE10.
- When: Ana redeems SAVE10 at checkout.
- Outcome: checkout shows a discount of 20,000 and a total of 180,000.

## AC4 Redemption answers quickly under load

**AC4.1** Redemptions under load
- When: customers redeem coupons at ??? redemptions a second.
- Outcome: ??? % of redemptions answer within ??? ms.

## T1 Parallel requests must not redeem a coupon twice

**T1.1** Two redemptions at the same moment
- Before: Ana has never redeemed SAVE10.
- When: Ana redeems SAVE10 twice at the same moment.
- Outcome: one gives 10 % off Ana's cart; the other is refused, told she has already used this coupon.

## T2 Guessing valid codes must be stopped

**T2.1** Many wrong codes from one account
- When: Ana tries ??? wrong codes within ???.
- Outcome: ???
````

The chat message:

```markdown
I wrote docs/features/coupon-redeem/acceptance.md (draft):

- AC1 One redemption per coupon per account: 3 examples
- AC2 Refused from the expiry time on: 2 examples
- AC3 Checkout shows the discount: 1 example
- AC4 Answers quickly under load: 1 example, with ???
- T1 Parallel requests don't redeem twice: 1 example
- T2 Guessing codes is stopped: 1 example, with ???
- Not automated: nothing

Two gaps are marked ??? in the file:

1. AC4 "redemption is quick": how quick, under what load? For example: "95 % of redemptions answer within 300 ms at 50 redemptions a second."
2. T2 guessing codes: after how many wrong codes, within what time, is an account stopped, and what is it told? For example: "after 10 wrong codes in an hour, the account can't redeem for an hour and is told to try later."

Answer these, or correct anything above, and I'll update the file.
```
