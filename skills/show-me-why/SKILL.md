---
name: show-me-why
description: Explains why code or a decision is the way it is, from git history and documents. Use to learn why something was done.
disable-model-invocation: true
---

# Show me why

Tell the user why code or a decision is the way it is. Take each reason from the record, say where it comes from, and say plainly when the record gives no reason. A reason that sounds right but was never written down gets repeated as fact.

## Where to look

- Git history: find the commit that introduced the code, and the commits that changed it later. The last commit on a line is often only a rename or a reformat, so go back past it.
- The text around the code: comments, docs, decision records.
- Issues and merge requests that the commits or docs link to, when you can reach them.

## How to answer

- Give the reason first, then its sources.
- For each source give the commit hash or file path, the date, and a short quote of the line that gives the reason.
- When sources disagree or the reason changed over time, show each one in date order.
- When nothing records a reason, say "Nothing in the record says why", and list what you searched. Do not offer a guess in its place.

## Examples

| The user asks | What you find | What you answer |
|---|---|---|
| Why did we remove the retry on payments? | A commit message and a decision record that both give the reason | The reason, then `7f3e9a1`, 2025-03-14, "remove retry; payment API is not idempotent", and the decision record path |
| Why is this timeout 47 seconds? | The commit that added it has the message "fix timeout" and nothing else | "Nothing in the record says why." The commit and the places you searched |
| Why do we use two queues here? | An old commit says one thing, a later doc says another | Both reasons in date order, with the sources, and which one the code follows today |
