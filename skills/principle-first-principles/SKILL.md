---
name: principle-first-principles
description: Reminds the agent to work from what is really needed instead of copying what is there. Use before choosing how to build something, when a requirement does not fit the current design or a workaround is about to be added.
disable-model-invocation: true
---

# Start from what is really needed

Work out the answer from the need and the facts, and only then compare it with what is there today.

If a plan or a design already exists, check it now with the steps below. Otherwise apply them to the work that comes next.

## Steps

1. **Need.** Say in one sentence what the user must be able to do, without naming a tool or a technique.
2. **Facts.** List what cannot be changed, such as a contract with another team, the amount of data or a law. For everything else that is treated as fixed, say who decided it. A habit is not a fact.
3. **From the start.** Say what you would build if this need had been known on the first day.
4. **Compare.** Put that next to the current design. Name the differences that matter and what it costs to close them.

Recommend closing a difference only when it costs less than living with it. The user decides about it before the work starts. When the way to build it is already agreed, name the difference and carry on as agreed.

## Examples

| Situation | What usually happens | What to do |
|---|---|---|
| A neighbouring feature has a service, a factory and an interface | The new feature gets the same three | Ask what this feature needs. If one function does it, write one function |
| Orders now need two addresses, and the table has one | `address2` is added | With two addresses known on day one there would be an address table. Name the cost of moving to it |
| "We need a queue here" | A queue is added | The need is that a slow mail server does not block the request. Compare a queue with the job table that already exists |

## Show it

Say in a few lines what the need is, which assumption turned out not to be a fact, and what you changed because of it. If the current design is what you would build anyway, say that.
