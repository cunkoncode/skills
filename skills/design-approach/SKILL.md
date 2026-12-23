---
name: design-approach
description: Shows the reasonable ways to build something, what each one touches and what it costs, so that the user can choose before any code is written. Use when it is clear what is wanted but not how it should be done.
disable-model-invocation: true
---

# Choose how to build it

Show the user the reasonable ways to do this and recommend one, then wait for the choice. A wrong choice costs a sentence now and a rewrite later.

## Find the ways

Read the code that each way would change, down to the callers, so that the files you name are real and none is missing.

- Look for the smallest change that meets the request.
- Look for a way that needs no new code, such as a setting, something that already exists, or removing what causes the problem.
- Compare only ways that you would defend. Two ways that differ only in names or folders are one way.

When one way is clearly right, say so with the files it touches and the reason, and leave out the table and the question.

## Show them

Start with your recommendation and the reason. Then one table:

| Column | What it holds |
|---|---|
| Way | What happens, in one sentence that the user understands without opening the code |
| Touches | The files or parts that change, and how many |
| You get, you lose | What differs for the user or for the people who run it |
| To undo it later | What it takes, such as one revert, or moving data back |

Under the table, name what you could not confirm by reading, and what would change your recommendation.

## Example

"Show in the product list when the stock figure is out of date."

**Recommended: 1.** The list already returns the time of the last update, so nothing new has to be stored.

| Way | Touches | You get, you lose | To undo it later |
|---|---|---|---|
| 1. Compare the last update with the limit each time the list is read | 2 files: the list query and its response | Always right. The list cannot be sorted by it | One revert |
| 2. A job marks products as out of date every minute | 5 files, a new column and a job | Can be sorted. The mark can be up to a minute late | Remove the column and the job |

Not confirmed: whether anyone needs to sort by it. If so, choose 2.
