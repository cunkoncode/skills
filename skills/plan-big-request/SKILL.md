---
name: plan-big-request
description: Draws the big picture of a large project or problem as a document a person can read later, and keeps it up to date as the user answers and changes things. Use to see what something is, where it is going, what has to change and what is still unknown.
disable-model-invocation: true
---

# Plan a big request

Write an overview of a large project or problem for a person to read, possibly later and without the chat. It shows what the thing is, where it is heading, what has to change and why, and what parts it consists of. Settle what can be settled now. Name what cannot, and leave it to be decided later.

The overview is not the architecture design, code, tickets or acceptance criteria, and it does not say what to do first.

## What the overview holds

Use the parts that help the reader see the whole, and leave out a part that has nothing in it.

| Part | What it holds |
|---|---|
| Summary | What it is, why it matters and where it should end up. Mark the destination as a proposal until the user confirms it |
| Today | What it does now, each fact with where you learned it (a file, a document, a link or "the user said"), and what has to change. A defect belongs here only when it changes the big picture |
| Future | What is certain, what is possible, and what is not planned, each with the reason. Certain means that the user or a document said it. What you worked out yourself is a proposal |
| Out of scope | What a reader might expect but this will not do, with the reason |
| Shape | The current and the target shape in blocks, as text diagrams. Tie each change to a function or a future direction that needs it |
| Parts | Each part of the work, marked as clear, to decide, or nobody knows yet |
| Decided | What the user has already chosen |
| Questions to decide | What someone can answer now by choosing. Give your recommended option and the reason, or "no basis" |
| What nobody knows yet | What nobody can answer today, and what would clear it: an experiment, a measurement, a document, a person |

## Clarify what you can

- A vague request still gets an overview now. Write what is known, propose the destination, and put the rest under questions and what nobody knows yet. Ask afterwards.
- Look up what can be looked up: the repo, documents, the web. Never ask the user for what you can find.
- Ask what the user can answer now, each question with a recommended answer.
- Leave the rest in the overview. Do not split what nobody knows into smaller pieces, because the answer may turn it into several questions or none.
- The problem may not be software and may have no repo. The same parts apply.

## Writing

Write for the person who will read it, in their language, in plain words. Do not use working labels such as "slice" or "frontier". Name things as the user names them.

## Review rounds

When the user comes back with answers, comments or changes, update the same document and do not start a new one.

| What happened | What to change |
|---|---|
| The user decided something | Move it to Decided, and adjust the parts and diagrams that depended on it |
| The user dropped something | Move it to Out of scope or "not planned", with the reason |
| A new part appeared | Add it with its status |
| An answer cleared what nobody knew | Turn it into a decision, a question or a clear part |

The document must read on its own after each round. Reply with a short account of what changed this round, then ask what the change opened up that the user can answer now.

## Reply

The overview is one document. Save it where the project keeps its documents, or suggest a place, and give the user the path with the questions they can answer now.

## Examples

| Request | What you do |
|---|---|
| "I am rewriting our network management system" | Read the repo and its documents. Write what it does today, where it should go, why the architecture must change, the current and target blocks, and the parts with their status. Ask what the user can answer now |
| "Move our team from three tools to one" | No repo. Write what each tool is used for, what the one tool must cover, what stays out, and the parts: data, people, habits, cost. Mark what nobody knows yet, such as whether the new tool handles the biggest team's volume |
| "We want something like Notion for our team", no details | Write the overview from what is known, propose a destination, and mark it as a proposal. Most parts are "to decide" or "nobody knows yet". Ask who it is for and what is wrong today |
