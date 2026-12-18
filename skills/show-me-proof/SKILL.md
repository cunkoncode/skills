---
name: show-me-proof
description: Runs the real system to prove whether something works. Use when proof is needed, not an explanation.
disable-model-invocation: true
---

# Prove it by running

Run the real, built system for each claim, show the command and what it really printed, and say whether the claim works or fails. Reading the code does not prove anything.

## What to do

1. Write each claim as one line: a claim, a fix, or one rule of the acceptance file.
2. Run the system the way a user would, and run each claim on its own.
3. Copy the command and its output from the run, trimmed to the lines that matter. Never retype output from memory.
4. Give a verdict for each claim: works, fails, or not run.

## Examples

| Claim | What you run | What you answer |
|---|---|---|
| An expired token gets `401` | `curl` on `/me` with an expired token | `200` came back, so it fails. Show the command and the output. |
| The import skips duplicate rows | The real import command on a file with duplicates | The row counts before and after, so it works. |
| The fix stops the crash on empty input | The command that crashed before, with empty input | No crash and exit code `0`, so it works. |

## When it fails

Put the failed claim at the top of the reply and call it failed. Do not call a failure a partial pass.

## When it cannot be run

When a runtime, a service or a credential is missing, mark the claim "not run" and say why and what would be needed to run it. A check by reading the code is "read, not run" and never counts as a run.

## Reply

For each claim, give the claim, the command, the output and the verdict.
