---
name: flow-bugfix
description: Takes a bug from what the user saw to a fix that is tested, reviewed and shown to work, and asks before anything is pushed. Use when something is broken and should be fixed, not only explained.
disable-model-invocation: true
---

# From a bug to a proven fix

Run the steps in order. Each step names a skill. Read `${CLAUDE_SKILL_DIR}/../<name>/SKILL.md` and follow it for that step. When the chat already holds what a step would produce, such as a known cause, use that and go on. Write to the user in their language, at the gate too.

## Steps

1. **Find the cause** with show-me-cause.
2. **Tell the user** the cause, the fix you will make and the files it touches. Then go on without waiting, unless one of these is true:
   - You could not make the bug happen.
   - Another fix is about as good as yours.
   - The fix changes something that other code or other people rely on.
3. **Fix it** with principle-subtract, then implement-tdd. Work in a separate git worktree and branch, unless the session is already in one. Run the tests before the first change, so that you can tell old failures from new ones. The first failing test is the bug itself.
4. **Review the change** with review-code, in a new subagent. It sees nothing of this chat, so give it the full path of the skill file, the worktree, the cause and the diff. Fix what it found. When you disagree with a finding, leave the code as it is and list the finding at the gate with your reason.
5. **Show that the bug is gone** with show-me-proof, by repeating what made it happen in step 1.

If a fix does not work, undo it and go back to step 1. A second fix on top of the first hides the cause.

## Gate: before anything leaves the machine

Commit on the branch. Then show this, and ask before a push, a merge request or a deploy:

- the cause, the fix, and the other fixes you considered with the reason against each
- the output before and after the fix
- the test result, compared with the run before the first change
- the findings you fixed, and the findings you did not, with the reason
- other places with the same fault
- what was not checked

The results of the steps stay in the chat. Write a document only when the user asks for one.
