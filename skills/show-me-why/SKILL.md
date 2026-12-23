---
name: show-me-why
description: Explains why code or a decision is the way it is, from the git history and the documents. Use to learn why something was done before changing or removing it.
disable-model-invocation: true
---

# Show me why

Tell the user why code or a decision is the way it is. Take the reason from what people wrote down, and say where it comes from. A reason that sounds right but was never written down gets repeated as fact.

## Where to look

- The git history: the commit that introduced the code, and the commits that changed it later. The last commit on a line is often only a rename or a reformat, so go back past it.
- The text around the code: comments, documents, decision records.
- The issues and merge requests that the commits link to, when you can reach them.

## How to answer

- Give the reason first, then its sources: the commit or the file, the date, and a short quote of the line that gives the reason.
- When sources disagree or the reason changed over time, show each one in date order.
- When nothing records a reason, say "Nothing in the record says why" and list what you searched. You can add what you think the reason was, marked as your guess, with what points to it.

## Examples

| The user asks | What you find | What you answer |
|---|---|---|
| Why did we remove the retry on payments? | A commit message and a decision record that both give the reason | The reason, then `7f3e9a1`, 2025-03-14, "remove retry; payment API is not idempotent", and the path of the decision record |
| Why is this timeout 47 seconds? | The commit that added it says "fix timeout" and nothing else | "Nothing in the record says why." The commit and the places you searched. My guess: the load balancer closes at 50 seconds (`lb.conf:8`) |
| Why do we use two queues here? | An old commit says one thing, a later document another | Both reasons in date order, with the sources, and which one the code follows today |
