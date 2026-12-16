---
name: setup
description: Configures how this project does each step, in .claude/cunk/, and adds the permission rules that stop a run before anything leaves the machine or cannot be undone. Asks only about what is missing. Use once per repo, before the first play.
disable-model-invocation: true
---

**Reads:** the repo (configs, README, existing tests, CI files, git remote, docs folders); `.claude/cunk/*.md`; `.claude/settings.json`; `.git/info/exclude`.
**Writes:** the missing files among `.claude/cunk/test.md`, `standards.md`, `ci.md`, `tracker.md`, `storage.md`; `permissions.ask` rules in `.claude/settings.json`; one line in `.git/info/exclude`. Never code, never a commit or a push.
**Done when:** all five files exist, the gate 2 rules are in place, `.cunk/` is excluded from git, and the report is sent.
**Stops for the user when:** a file can only be answered by them (where approved documents live, which tracker, whether CI is required).

Other skills read these files instead of guessing, so each one must say how this project does a step, or that it does not use that step. Write replies in the user's language.

## 1. Read the repo first

Find the test runner and its command, the CI platform and its jobs, the coding conventions (linter and formatter configs, existing code), the forge and tracker (remote URL, CI file, templates), and any docs folders. Then read what `.claude/cunk/` already holds.

## 2. The five files

For each of `test.md`, `standards.md`, `ci.md`, `tracker.md`, `storage.md`:

- It exists: leave it alone.
- The repo answers it: write it from what you found, and mark it "inferred" in the report.
- Only the user can answer it: ask.

Keep each file short: the method in a few lines, or "this project does not use this step". Ask only about what is missing, at most 3 questions a round, each with a recommendation, through `../core-interview/SKILL.md`. Never ask about project context, team size or maturity: no file needs it.

## 3. Gate 2: permission rules

Gate 2 is the one stop that holds even in autonomous modes, so it is a rule in the repo, not a promise in a skill. Add a `permissions.ask` entry for every action that leaves the machine or cannot be undone: pushing, opening or merging a merge or pull request, writing to the tracker or any outside system (the forge's CLI and HTTP clients this project uses), deploys, force operations.

```json
{
  "permissions": {
    "ask": [
      "Bash(git push *)",
      "Bash(git push --force*)",
      "Bash(gh pr create *)",
      "Bash(gh pr merge *)",
      "Bash(curl -X POST *)"
    ]
  }
}
```

The names above are examples; use the CLIs this repo actually uses. Merge into an existing `settings.json` without dropping or reordering anything, and skip rules already there. Say in one line why: the run stops there for the user.

## 4. Keep scratch out of git

Add `.cunk/` to `.git/info/exclude` if it is missing. Not `.gitignore`: scratch files should leave no trace in the repo.

## 5. Report

List which files were written (inferred or answered), which already existed, the rules added, and what is still open. If everything was already configured, say so in one line and change nothing else.
