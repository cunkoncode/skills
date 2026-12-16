---
name: verify-ci
description: Checks the CI pipeline against the project's CI rules and reports findings without editing the pipeline. Use after the pipeline was changed, before gate 2.
disable-model-invocation: true
---

**Reads:** `.claude/cunk/ci.md`; the pipeline config.
**Writes:** findings in chat and a short draft under `.cunk/` (scratch, never committed).
**Done when:** every requirement in `ci.md` was checked against the pipeline and the findings, or a plain "nothing significant", are reported.
**Stops for the user when:** `ci.md` contradicts itself, or two requirements cannot both hold.

This step sits between the gates: decide and go on. The pipeline has not run yet, so you judge the config by reading it. Say that plainly.

Write replies in the user's language.

## Before you start

Read `ci.md`. If it says CI is not used, say so in one line and stop. If it is missing, use the default checks below and report that a default was used.

## What to check

Go through `ci.md` line by line, then the pipeline once more for these:

- **Missing or soft jobs.** A required job that is absent, or present but allowed to fail, skipped on some branches, or not required to merge.
- **Unpinned inputs.** An image, action or dependency on a floating tag such as `latest` or a branch name, where an exact version or digest is wanted.
- **Secrets that can leak.** A secret echoed, passed on a command line, written to an artifact, or exposed to a step or a fork that does not need it.
- **Too many rights.** A job or token with write access, or a privileged runner, where read would do.

## Findings

Each finding has four parts: where (job name, and `file:line` if known), what is wrong, which source it breaks (the `ci.md` line, or "plain risk"), and severity (high, medium, low). Order by severity.

Report a plain risk only if it can leak a secret or let a required check be skipped; leave low-severity notes out. A clean result is a short "nothing significant", and that is a good outcome. Do not pad it with style opinions the pipeline does not owe anyone.

## Scope

Never edit the pipeline, even when asked. The implement step owns it: say so, and stop at the findings. The draft under `.cunk/` is what that step reads. Never push, trigger a run or comment anywhere: that is gate 2.
