---
name: verify-ci
description: Checks what a CI pipeline lets through that it should stop. Use after the pipeline changes, or when a broken change was merged although the pipeline was green.
disable-model-invocation: true
---

# Check what the pipeline lets through

Read the pipeline and tell the user which failures can pass it. Compare it with what the project says its pipeline must stop. Changing the pipeline is the user's decision.

When the project says nothing about that, do not invent requirements. Report what gets through as a fact, and let the user say whether it matters.

## What to look for

| Finding | What it means |
|---|---|
| Step missing | The project requires a step that the pipeline does not have |
| Failure gets through | The step runs, but its failure stops nothing: it is allowed to fail, skipped on some branches, not required for the merge, or its threshold is lower than the project asks |
| Secret exposed | A secret can reach a log or a step that does not need it |
| Result not repeatable | The same commit can give another result, for example because an image uses `latest` |

Some of this is not in the pipeline file, such as which checks are required for a merge. When you cannot read that setting, say so and name where the user finds it.

## Examples

| Pipeline line | What you report |
|---|---|
| `ci.yml:14` `continue-on-error: true` on the test job | Failure gets through: a failing test does not stop the merge |
| `ci.yml:30` the test job has `if: github.ref == 'refs/heads/main'` | Failure gets through: merge requests are never tested |
| `ci.yml:41` `echo $API_TOKEN` in a build step | Secret exposed: the token is written to the log |
| No lint step, and the project asks for none | Nothing, or one line under facts |

## Reply

List the findings, the worst first. For each one give `file:line`, what gets through, and the requirement it breaks if there is one. Then list what you could not see. When the pipeline stops everything it should, say so in one line.
