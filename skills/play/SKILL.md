---
name: play
description: Runs one request through the cunk steps, up to a merge request. Use to start any cunk run.
disable-model-invocation: true
---

# Play a request through

Take the request to a merge request: pick the playbook, say its steps in a few lines, then run them without asking until a gate. Write in the user's language.

## Playbooks

A small change alters behaviour that already exists and adds no route, data flow, boundary or contract. Anything that does is a new feature, because the design steps exist to catch those.

| Situation | Steps |
|---|---|
| New feature | plan-atdd, design-architecture, design-threat-modeling, mock-ui or mock-prototype if needed, **gate 1**, design-component, then implement-test (tester) in parallel with implement-tdd (devops), then review-code, verify-test-pyramid (tester), implement-ci-flow (devops), verify-ci (devops), **gate 2** |
| Small change | plan-atdd, **gate 1**, implement-test (tester) in parallel with implement-tdd (devops), review-code, **gate 2** |
| Bug fix | show-me-proof to reproduce the bug by running it, implement-test for a failing test that reproduces it, implement-tdd to fix it test-first, show-me-proof to prove the fix by running it, **gate 2** |
| Foggy or large request | plan-big-request first, then New feature on the slice the user picks |
| Pipeline | verify-ci, implement-ci-flow, verify-ci, **gate 2** |
| Understand | show-me-how, show-me-why, or show-me-proof |
| Try an idea | mock-ui or mock-prototype |
| Write a document | core-technical-writing, then core-unslop-writing (support-po) |
| Security review | design-threat-modeling and core-blast-radius, then review-code |

When the request fits no playbook, say so and ask what the user wants.

## Running a step

The other skills cannot be invoked as skills. A step that needs the user or this conversation runs here: read `../<skill>/SKILL.md` and follow it. A step that needs no conversation can go to an agent (`cunk:tester`, `cunk:devops`, `cunk:support-po`). The agent sees nothing of this chat, so give it the skill file's absolute path, the input files and the output expected. Start the agents of parallel steps in one message. Tester steps and devops steps stay apart, so tests and code are written apart.

## The gates

**Gate 1.** Show the acceptance file and the design drafted with it. Ask the user to approve them, and to say whether and where to keep the acceptance file. Start nothing after gate 1 until they approve.

**Gate 2.** Before anything leaves the machine (a push, a merge request, a deploy), stop and ask. Give a short summary: what is ready, the commits, test and review results, and what was assumed. Write an approved document where the project keeps its documents.

## Gate 2 rules

Before the first step, check that the project's `.claude/settings.json` has `permissions.ask` rules for the commands that push, open or merge a merge request, deploy, or cannot be undone. Add the missing ones and tell the user in one line. Use the commands this project really uses, from what the project has recorded or from the repo, and merge into the file without dropping or reordering anything.

```json
{
  "permissions": {
    "ask": ["Bash(git push *)", "Bash(git push --force*)", "Bash(gh pr create *)", "Bash(gh pr merge *)"]
  }
}
```

## Skipping

Skip a step the project says it does not use. When a step seems to add nothing to this request, mark it as skipped, with the reason, in the steps you show at the start, so the user can ask for it. Where the project says nothing, use the step's default and report at the next gate what was assumed.

## Resuming

There is no handoff file. Work out where a run stands from the repo: the `.cunk/` drafts, the branch and its commits, and whether the tests are red or green. Say where it stands and what comes next, then continue from the first step that is not done.
