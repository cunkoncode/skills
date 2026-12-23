---
name: principle-subtract
description: Reminds the agent to subtract before it adds. Use when a change is about to add a file, a layer, a flag, a script, a check or a dependency, when a diff grows larger than the request, or when the user says that something is too complicated.
---

# Subtract before you add

Make the thing simpler first, then add only what is still missing.

If a plan or a diff already exists, check it now against the questions below. Otherwise apply them to the work that comes next.

## Ask

1. Who needs this part? If nobody asked for it and nothing fails without it, leave it out. When it protects data, money or access, do not drop it in silence: name it and ask.
2. What can go because of this change? Look for a branch, a wrapper, a copy or an option that no longer has a use.
3. Can something that is already here do the job, in this project, in the language or in a tool it already uses?

Remove only what this change touches. Tell the user about other things worth removing and leave them in place.

## Examples

| Situation | What usually happens | What to do |
|---|---|---|
| A new rule is close to an existing function | A flag and a second branch are added | Change the function so that one rule covers both cases |
| A file has to be copied to a server | A script with a checksum, retries and a log | The one copy command, because nobody asked for the rest |
| A helper has one caller | A second helper is added beside it | Move the helper into its caller, then write the new code |
| The rule does not mention empty input | A validator is added in case | Nothing, unless a caller can really send it |

## Show it

Say in short what you removed or left out because of this. "Nothing to remove" is a good answer. Do not remove something only to have an answer.
