---
name: verify-ci
description: Checks whether the CI pipeline blocks what the CI rules say it must. Use after the pipeline changes.
disable-model-invocation: true
---

# Check the pipeline against the CI rules

Tell the user whether the CI pipeline blocks what the project's CI rules say it must block. Report findings only. The user decides what to do with them.

## How to check

Read the pipeline and compare it with the project's CI rules. When the project states none, use this default: build, tests and lint run on every push and merge request, a failure blocks the merge, versions are pinned, and secrets come from the platform's store. Say which one you used. Judge by reading the pipeline. Trigger a run only when the user asks.

## What to report

| Finding | What it means |
|---|---|
| Step missing | The rules require a step and the pipeline has none. |
| Failure gets through | The step exists, but a failure does not block the merge. |
| Secret exposed | A secret can leak, or reaches a step that does not need it. |
| Version not pinned | An image, action or dependency uses a floating tag such as `latest`. |

A failure gets through when the step is allowed to fail, is skipped on some branches or events, is not required to merge, or has its threshold lowered.

## Examples

| Pipeline line | What you report |
|---|---|
| `ci.yml:14` `continue-on-error: true` on the test job | Failure gets through: a failing test does not block the merge |
| `ci.yml:30` the test job has `if: github.ref == 'refs/heads/main'` | Failure gets through: merge requests are never tested |
| `ci.yml:22` `--cov-fail-under=40` while the rules ask for 80 | Failure gets through: the coverage threshold is lowered |
| `ci.yml:41` `echo $API_TOKEN` in a build step | Secret exposed: the token is written to the log |
| The rules require lint and the pipeline has no lint step | Step missing |

## Reply

List the findings, the worst first. For each one give the pipeline line (`file:line`), what is wrong, and the rule it breaks. When the pipeline blocks everything the rules require, say so in one line and do not invent gaps.
