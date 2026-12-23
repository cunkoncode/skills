---
name: implement-ci-flow
description: Writes or changes the CI pipeline so that it does what the project asks of it. Use to add a pipeline, add a step to one, or fix one that lets failures through.
disable-model-invocation: true
---

# Change the pipeline

Make the pipeline do what the project or the user asks, with the smallest change, on the platform the project already uses.

## What to put in

Take the steps from the user's request and from what the project says about its pipeline. When neither says anything, build the project and run the tests that exist, and make a failure stop the merge or the deploy.

Offer anything more, such as a linter, a scan or pinned versions, in the reply with what it would catch. Add it when the user agrees.

## How to change it

- Follow the style of the existing pipeline.
- Read secrets from the platform's secret store and never write one into the file.
- Check the file with the platform's own linter or a local runner. When there is none, say that the file was not checked.

## Do not make it weaker in silence

A pipeline is easy to turn green by skipping a step, ignoring a failure or lowering a threshold. When a step is slow or fails, find out why, and offer a fix such as a cache, parallel jobs or running it only for the files that changed. When the user asks for a weaker step, make the change and say what now gets through.

## Examples

| The request | The change |
|---|---|
| Run the tests on every merge request | Add a test job to the merge request trigger |
| Lint must block the merge | Remove `allow_failure` from the lint job |
| Build and deploy only, there are no tests | A build job, and a deploy job that runs only when the build passed |
| The pipeline takes 40 minutes | Find the slowest job first, then cache what it downloads |

## Reply

Give what changed, how you checked the file, and what you would add. The pipeline runs only after a push, so say that the change is not proven until then.
