---
name: show-me-how
description: Explains how a piece of code works by following what it does when it runs. Use to learn how something works.
disable-model-invocation: true
---

# Trace the path

Help the user understand how a piece of code works. Read the code from the entry point, such as the route, command or handler, and follow it one call at a time until the question is answered. Explain what you read, not what the names suggest.

## Answer

Start with one sentence that answers the question. Then give the path as numbered steps, each with `file:line` and what happens there. At every place where the path branches (a condition, an error, a retry, an async hop), say which way the question's case goes and name the other branches.

When the code does not show something, such as deployment or a service outside the repository, say "the code does not show this" and do not fill the gap with a guess.

## Examples

| Question | Answer |
|---|---|
| Where is the timeout set? | One or two lines with the `file:line` of the value and the place that reads it |
| How does login work? | The numbered path from the route to the session, with the branch for a wrong password |
