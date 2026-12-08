---
name: core-blast-radius
description: Finds what a code change affects beyond the edited lines and proves it by running the project's code. Use before writing a change, during code review, or when the user asks what a change affects or could break.
disable-model-invocation: true
---

# Blast radius

Find out what this change affects outside the lines it edits. A list of callers is not the answer. The reader wants to know what will behave differently, and how you know. Report only. Never edit the project's code.

## Steps

1. **Read the change**, whether it is a diff, a branch or a plan. If you cannot tell which change the user means, ask. If it is not written yet, read the code it would modify. Work out what will behave differently, including side effects the author may not intend.
2. **Check what leaves the program.** Find everything it sends or saves that contains the changed part, such as API responses, files, messages, database rows and logs. Then find who reads each one: other code, other programs, scheduled jobs or people.
3. **Check what a code search misses:** data saved before the change, configuration, environment variables, and the source of the libraries the change calls, at the version the project uses.
4. **Prove the points that decide the answer.** Usually one or two do, such as "every saved order has a whole-number price". Run the project's real code, with a test or a small script, to see whether each is true. `.claude/cunk/test.md` says how to run it. If that file is missing, work it out from the repo. If the change is not written yet, give the current code the input that the change would create.

When you prove a point:

- Put your scripts in a temporary folder outside the project.
- Do not copy the project's logic into your script or rewrite it in another language, because that only tests your copy.
- If you cannot run the real code, mark the point "not checked" and say what you would need to run it.
- Do not install packages or connect to shared or production systems.

## Report

Reply in chat, in the user's language, headings and labels included. Name each thing by what it does, then give its file and line. Use these parts, in this order, and leave out the empty ones:

1. **Verdict**, first line, with the reason in one sentence: **Safe** (nothing breaks), **Not safe** (something breaks), or **Not known yet** (you could not check something that decides the answer).
2. **Table of what is affected**, worst first: what breaks, what behaves differently, and what looks at risk but is fine. Say whether you ran it, only read it, or did not check it.
3. **Proof:** the command and the output it really printed. A one-line result can stay in the table.
4. **What to do:** before the code is written, what the plan must handle. In review, what to fix before merging.
5. **Release and undo:** only if the release order matters or reverting the code is not enough. If something cannot be undone, such as deleted data, say so right under the verdict.
6. **Also noticed:** a problem that has nothing to do with this change's effect gets one line at most, with no analysis. This is not a code review.

If nothing relies on the changed part, such as a new text label, say so in one sentence and stop.

<example>
A review:

**Not safe to merge:** the nightly invoice export crashes on orders saved before this change.

| Affected | Effect | How we know |
|---|---|---|
| Nightly invoice export, `billing/export.py:41` | Crashes on old orders | Ran it |
| `GET /orders`, read by the mobile app | Sends `1050` where it sent `"10.50"` | Ran the handler. The app is not in this repo: not checked |
| Order search, `orders/search.py:12` | None | Read it: never uses the price |

**Proof**

```
$ python /tmp/blast/export_old_order.py    # calls billing.export.run() on a price of "10.50"
ValueError: invalid literal for int() with base 10: '10.50'
```

**Fix before merging:** make the export accept prices saved as `"10.50"`.
</example>

<example>
Before the code is written:

**Not safe as planned:** the audit worker crashes if `user_id` is renamed to `account_id`.

| Affected | Effect | How we know |
|---|---|---|
| Audit worker, `audit/consume.py:18` | Will crash | Ran it on an event with `account_id`: `KeyError: 'user_id'` |
| Other readers of the `user.created` event | Unknown | Not checked: needs the broker's list of subscribers |

**The plan must handle:** send both fields until every reader uses `account_id`.
</example>
