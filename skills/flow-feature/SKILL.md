---
name: flow-feature
description: Takes a new feature or a change in behaviour from the request to code that is tested, reviewed and shown to work. Stops for the user twice, once to agree on what will be built and once before anything is pushed. Use when the whole job should be done and not one step of it.
disable-model-invocation: true
---

# From a request to finished code

Run the steps in order, and stop for the user at the two gates. Each step names a skill. Read `${CLAUDE_SKILL_DIR}/../<name>/SKILL.md` and follow it for that step. Write to the user in their language, at the gates too.

The request may be one vague sentence, a ticket with every detail, or a change to something half built. When the request, the chat or the project already holds what a step would produce, use that and go on. Give each step the depth that this change needs. For a small change, gate 1 is a few lines.

## 1. Settle what will be built

| Step | Skill | When |
|---|---|---|
| Settle the open decisions | plan-interview | The request can be read in more than one way |
| Write the rules with examples | plan-atdd | Always |
| Choose how to build it | principle-first-principles, then design-approach | Always |
| Design how the parts connect | design-architecture | The change crosses more than one component or changes a contract |
| Find the threats | design-threat-modeling | Input from outside, permissions, secrets or personal data are involved |

Before you write the rules, look for a question whose answer would change most of them, such as what the main word of the request means. If there is one, ask it now and wait. Keep every other question for gate 1.

If the work is too large for one session, say so and offer plan-split.

### Gate 1

Show this in one message, and write no code until the user agrees:

- first, what the user has to decide, each with a recommended answer
- the rules with their examples, with a rule for each threat that should be fixed
- the recommended approach, the other ways, and the files it touches
- what will not be done
- how the result will be shown to work on the running system
- the steps you left out, each with the reason

## 2. Build it

Work in a separate git worktree and branch, unless the session is already in one, because other sessions may be using this folder. Run the tests before the first change, so that you can tell old failures from new ones.

| Step | Skill | Who |
|---|---|---|
| Write tests from the rules | implement-test | A new subagent |
| Write the code | principle-subtract, then implement-tdd | You |
| Review the change | review-code | A new subagent |
| Check the change for security problems | verify-security | A new subagent, at the same time as the review |
| Show that each rule works | show-me-proof | You |

A subagent sees nothing of this chat. Give it the full path of the skill file, the worktree, and what it works from. The test writer gets the rules and the public interface, and not your plan for the code. The reviewers get the rules and the diff.

Fix what the review and the security check found, then run the tests again. When you disagree with a finding, leave the code as it is and list the finding at gate 2 with your reason.

Come back to the user before gate 2 when the work cannot follow what was agreed, or when several different attempts end in the same failure.

When the user changes the request on the way, find the first step whose result changes and go on from there. Remove the code that the change makes useless.

## 3. Gate 2: before anything leaves the machine

Commit on the branch. Then show this, and ask before a push, a merge request or a deploy:

- what was built, and each file outside the agreed ones with the reason
- the test result, compared with the run before the first change
- the findings you fixed, and the findings you did not, with the reason
- for each rule, the proof that it works
- what was not checked, and the steps you left out
- problems that were there before this change, which are the user's decision

The results of the steps stay in the chat. Write a document only when the user asks for one.
