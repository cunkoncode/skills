---
name: implement-ci-flow
description: Changes the project's CI pipeline so it does what the project's CI rules require, on the platform those rules name, and validates the config locally. Use after the code and tests are done, before the pipeline is checked.
disable-model-invocation: true
---

**Reads:** `.claude/cunk/ci.md`; the current pipeline config; the feature's change, to see what the pipeline must now run.
**Writes:** the pipeline config, where the platform keeps it (committed).
**Done when:** the pipeline does everything `ci.md` requires, and the config passed a local validation, or you said none was available.
**Stops for the user when:** `ci.md` requires something the user wants dropped or relaxed, or a requirement needs a secret or setting only the user can supply.

This step sits between the gates: decide and go on. The pipeline only runs after gate 2, once the work is pushed, so nothing you write here has been proven yet. Say so in your report.

Write replies in the user's language, even when the project's files are in another.

## Before you start

Read `ci.md` for the platform and the requirements: jobs, gates, pinning, secrets handling. If it says CI is not used, say so in one line and stop. If it is missing, infer the platform from the repo, keep to the pipeline's current rules and add nothing new, and report that a default was used.

## Change

Make the smallest change that meets `ci.md`: add a missing job, make a gate blocking, pin an image or action to an exact version, move a secret to the platform's secret store. Follow the pipeline's existing style. Add nothing `ci.md` does not ask for.

Validate with the platform's own linter or a local runner if one is installed. Report what you ran and its result. Never claim a pass you did not see.

## Never weaken

If a requirement is slow or failing, do not remove it, make it optional or allow it to fail, even when asked. Say that `ci.md` requires it, and offer ways that keep it: a cache, parallel jobs, running only on the files that changed. The user decides, and only the user changes `ci.md`. Until they do, change nothing in the pipeline: a request to drop a job is not a licence to tidy others. To ask well, read `../core-interview/SKILL.md`.

## Scope

Edit pipeline config only. Never push, open a request or trigger a run: that is gate 2. The next step checks the result, so do not mark your own work verified.
