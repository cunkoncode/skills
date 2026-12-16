---
name: verify-test-pyramid
description: Checks the shape and coverage of the test suite for one feature against the project's test rules and the approved acceptance file, and reports gaps without writing tests. Use after the implement steps, before the pipeline is touched.
disable-model-invocation: true
---

**Reads:** the approved acceptance file (under `.cunk/` or where the user kept it); the feature's tests; `.claude/cunk/test.md`.
**Writes:** findings in chat and a short draft under `.cunk/` (scratch, never committed).
**Done when:** every acceptance example was matched to a test, or to a gap, and the findings, or a plain "nothing significant", are reported.
**Stops for the user when:** an example cannot be tested at any level, so the acceptance file itself needs a decision.

This step sits between the gates: decide and go on. Nothing leaves the machine.

Write replies in the user's language.

## Before you start

Read `test.md`: it says which kind of test covers which kind of rule. If it says this step is not used, say so in one line and stop. If it is missing, use the default (fast unit tests for logic, component tests for a module's rules, a few end-to-end tests for whole journeys) and report that a default was used.

## What to check

Walk the acceptance file example by example and find its test, by behaviour, not by name.

- **No test.** An example nothing exercises. This is the most important finding.
- **Wrong level.** A rule only reachable through a slow end-to-end test when a component test would do. Slow suites get skipped.
- **Wrong shape.** Many end-to-end tests and few fast ones, or the reverse, against what `test.md` asks.
- **Empty tests.** A test that runs but asserts nothing about the example.

Reading is enough; run the suite only for evidence.

## Findings

Each finding has four parts: where (`file:line` of the test, or the example with no test), what is wrong, which source it breaks (the acceptance example, the `test.md` line, or "plain risk"), and severity (high for an untested example, otherwise medium or low). Order by severity.

A clean result is a short "nothing significant", and that is a good outcome. Do not invent gaps to look thorough.

## Scope

Never write or edit a test, even when asked. Tests are written in their own step, apart from the code, so they stay independent of it: say the test-writing step owns the missing tests, without naming agents or skills, and stop at the findings.
