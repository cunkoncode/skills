---
name: play
description: Entry point that picks the playbook for the user's situation, or runs the one the user names, then runs its steps here or through agents and stops at the two gates. Use to start any cunk run.
disable-model-invocation: true
---

**Reads:** the user's request; the repo's state (`.cunk/` drafts, the branch and its commits, test results); `.claude/cunk/*.md`, above all `tracker.md` and `storage.md`.
**Writes:** nothing itself; each step writes what its skill writes.
**Done when:** the playbook's steps are done, or the run stands at a gate with a short summary shown.
**Stops for the user when:** at gate 1, at gate 2, when a step's own "Stops for the user when" fires, and when the request fits no playbook.

Pick the playbook from the request, or take the one the user names. A small change alters behaviour that already exists and adds no route, data flow, boundary or contract; anything that does is a new feature, because those are what the design steps exist to catch. Say the steps in a few lines, then run them. Write in the user's language.

## Playbooks

| Situation | Steps |
|---|---|
| New feature | plan-atdd, design-architecture, design-threat-modeling, mock-ui or mock-prototype if needed, **gate 1**, design-component, then implement-component-test and implement-e2e-test (tester) in parallel with implement-tdd (devops), then verify-code-quality and verify-test-pyramid (tester), implement-ci-flow (devops), verify-ci (devops), **gate 2** |
| Small change | plan-atdd, **gate 1**, tests (tester) in parallel with implement-tdd (devops), verify-code-quality, **gate 2** |
| Foggy or large request | plan-big-request first, then New feature on the slice the user picks |
| Pipeline | verify-ci, implement-ci-flow, verify-ci, **gate 2** |
| Understand | show-me-how, show-me-why, or show-me-your-work |
| Try an idea | mock-ui or mock-prototype |
| Write a document | core-technical-writing, then core-unslop-writing (support-po) |
| Security review | design-threat-modeling and core-blast-radius, then verify-code-quality |

## Running a step

The other skills cannot be invoked as skills. A step that needs the user or this conversation runs here: read `../<skill>/SKILL.md` (beside this skill's folder) and follow it. A step that needs no conversation can go to an agent (`cunk:tester`, `cunk:devops`, `cunk:support-po`). The agent sees nothing of this chat, so give it the skill file's absolute path, the input files, and the output expected. Start the agents of parallel steps in one message. Tester steps and devops steps stay apart, so tests and code are written apart.

## The gates

**Gate 1.** Show the acceptance file and what was drafted with it. Ask the user to approve it and say whether and where to keep it. Start nothing after gate 1 until they approve.

**Gate 2.** Before anything leaves the machine (a push, a merge request, a write to an outside system), stop and ask. Give a short summary: what is ready, the commits, test and review results, and what was assumed. Use `tracker.md` to name the forge and the action. Write an approved document to the place `storage.md` names.

Between the gates, run without asking.

## Skipping

Skip a step the project's `.claude/cunk/*.md` says it does not use. A small request may skip steps that would add nothing. Say which were skipped and why, and report at each gate what was assumed where a project file is missing.

## Resuming

There is no handoff file. Work out where a run stands from the repo: the `.cunk/` drafts, the branch and its commits, and whether the tests are red or green. Say where it stands and what comes next, then continue from there. Never redo an approved step.
