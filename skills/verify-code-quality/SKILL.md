---
name: verify-code-quality
description: Reviews the feature's diff against the approved acceptance file, the module note, the coding standard, and the abuse cases, and reports findings without fixing them. Use after the implement steps, before the pipeline is touched.
disable-model-invocation: true
---

**Reads:** the diff of the feature branch against its base; the approved acceptance file, the module note and the abuse cases or threat list if present (under `.cunk/` or where the user kept them); `.claude/cunk/standards.md`.
**Writes:** findings in chat and a short draft under `.cunk/` (scratch, never committed).
**Done when:** every changed file was read against those sources and the findings, or a plain "nothing significant", are reported.
**Stops for the user when:** a rule in the acceptance file contradicts the standard or an abuse case, so no fix could satisfy both.

This step sits between the gates: decide and go on. Nothing leaves the machine.

Write replies in the user's language.

## Before you start

Get the diff against the branch's base. If `standards.md` says this step is not used, say so in one line and stop. If it is missing, review against the conventions the repo already follows and report that a default was used.

## What to look for

- **Behaviour against a rule.** Does the code do what each acceptance rule says? Look hardest at boundaries: empty, zero, the limit, one past it, repeat calls.
- **Standard violations.** Only what a `standards.md` line forbids.
- **Holes the change opens.** Unchecked input, missing authorisation, secrets in code or logs, and any abuse case the code does not stop.
- **Dead or stub code.** Unused branches, TODO bodies, code that returns a fixed value to pass a test.

Running the tests as evidence is fine; a green suite does not clear a rule no test covers.

## Findings

Each finding has four parts: where (`file:line`), what is wrong, which source it breaks (the rule, the `standards.md` line, the abuse case, or "plain risk"), and severity (high, medium, low). Order by severity.

Findings are about the change. Problems that were already there and that the change doesn't touch get one line under "Seen, out of scope". A clean result is a short "nothing significant", and that is a good outcome. Never pad with nitpicks or refactors the change did not need.

## Scope

Never fix, even when asked. The implement steps own the code: say so, and stop at the findings. The draft under `.cunk/` is what the fixing step reads. Never post a comment anywhere: that is gate 2.
