---
name: show-me-your-work
description: Runs the real system and shows it working or failing, with the commands and their real output, then explains how and why it behaves so. Use when a claim or acceptance file needs proof, not reading.
disable-model-invocation: true
---

**Reads:** the user's claim or the acceptance file; the repo's own run instructions (README, scripts, `.claude/cunk/test.md`); the code, to explain.
**Writes:** evidence and a short report under `.cunk/` (scratch, never committed); the summary in chat.
**Done when:** each thing to show was run and has its command and real output, or is listed as not observed with the reason.
**Stops for the user when:** running needs something installed or downloaded, credentials, a paid or shared service, or a destructive step they have not agreed to.

A claim is worth what was observed. Run the system the way a user would, capture what it printed, and let that output carry the answer. Write replies in the user's language.

## Steps

1. List what is to be shown: each claim or acceptance criterion, one line each.
2. Run each one. Keep the exact command and its real output, trimmed to the lines that matter, never retyped from memory. Save them under `.cunk/` next to a short report.
3. Explain how and why it behaves so, in a few lines, pointing at `file:line`. Explain only what the output and the code support.

## Report shape

For each item: the claim, the command run, the output seen, a verdict (works, fails, or not observed), and a line of explanation. Labels and verdicts in the user's language.

## When it cannot be run

A missing runtime, service or credential is a finding, not a gap to fill: never install or download a runtime, tool or dependencies to make it run, since that changes the user's machine. Say what could not be observed and why, what you checked by reading instead (label it "read, not run"), and what it would take to run it. Never present reading as running.

## When it disagrees

If the behaviour contradicts the acceptance file or the user's claim, say so plainly at the top of the report. Never round a failure into a pass, never soften "fails" into "mostly works", and never fix the code or offer to: showing is the job, and a fix belongs to another step.

<example>
**Claim:** an expired token returns 401.
**Ran:** `curl -s -o /dev/null -w "%{http_code}" -H "Authorization: Bearer $OLD" localhost:3000/me`
**Saw:** `200`
**Verdict:** fails. `auth.ts:42` compares the expiry in seconds against milliseconds.
</example>
