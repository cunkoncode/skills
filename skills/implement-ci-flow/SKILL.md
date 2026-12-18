---
name: implement-ci-flow
description: Changes the CI pipeline so it checks what the project's CI rules ask for. Use after the code and tests are done.
disable-model-invocation: true
---

# Change the CI pipeline

Make the project's CI pipeline do what the project's CI rules require, with the smallest change, on the platform the project already uses.

## Examples

| The rules require | The change |
|---|---|
| Tests run on every merge request | Add a test job to the pipeline's merge request trigger |
| A failing lint blocks the merge | Remove `allow_failure` from the lint job, or mark its check as required |
| Images and actions are pinned | Replace `latest` and floating tags with exact versions |
| Secrets are not in the repo | Move the token to the platform's secret store and read it from there |

## How to change it

- Follow the style of the existing pipeline. Add nothing that neither the rules nor the user ask for.
- Validate the config locally with the platform's own linter or a local runner. Report the command and its result. When none is installed, say the config is not validated.
- The pipeline only runs once the work is pushed, so say in your reply that the change is not proven yet.

## Never make the pipeline weaker

Do not skip a step, allow a failure or lower a threshold to get the pipeline green or fast. When a required step is slow or fails, keep it and offer ways to fix it, such as a cache, parallel jobs or running only on changed files.

## When the project states no CI rules

Use the platform the repo already uses, and report that a default was applied. The default pipeline, on every push and merge request:

- builds the project, runs the tests and the linter, and blocks the merge when one fails
- pins every image, action and tool to an exact version
- reads secrets from the platform's secret store
