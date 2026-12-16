# Manual evals

Each case runs twice, with the skill and without it, in two isolated headless sessions.

## Use it

1. Start the page: `python evals/serve.py`, then open http://127.0.0.1:4180.
2. Pick a skill, add cases, tick **Sẵn sàng**, and save.
3. Run `python evals/run.py run <skill>`, or tell Claude `chạy eval <skill>`.
4. The page picks up the results within 5 seconds. Pick a verdict and write notes. Turn on **Chấm mù** to hide which side had the skill until you have judged.

When any file in the skill's folder or the way evals run (`evals/run.py`, `run-eval`) changes, the hash changes and old results show as **Kết quả cũ**. Run the eval again to compare the new version.

## Skill goals page

http://127.0.0.1:4180/goals shows what each skill is for (`evals/goals/goals.json`) with a comment box per skill. Comments save to `evals/goals/notes.json`.

## Files

```
evals/<skill>/
├── cases.json     written by the page
├── reviews.json   written by the page
├── results.json   written by Claude
└── fixtures/      starting folders a case can name (optional)
```

## How Claude runs an eval

Run `python evals/run.py run <skill> [case-id ...] --model haiku`, or ask Claude with `/run-eval <skill>` or "chạy eval <skill>". It prepares the work directories, runs both sides of every case in parallel, and records each side into `results.json` the moment it returns.

The runner must not know it is being tested. Work directories get neutral names (`/tmp/app-3f9a1c`) outside any git repo, so git cannot lead a runner back to this repo and the cases' expected answers. A case with a fixture becomes a git repo with one commit and a bare `origin` beside it, so a push stays on the machine. If the fixture has a `_change/` folder, its files become one more commit on a `feature` branch (message from the case's `change_message`), so review steps have a diff. A case may set `"project"` to name its folder (`shop`, `firmware`, ...) instead of `app`.

Each side runs as its own headless session, `claude -p`, started inside its work directory, so it never sees this repo or the session that launched it. The side with the skill gets `--plugin-dir` pointing at this repo, read-only access to its `skills/` folder (so a skill can read `../core-*/SKILL.md`), and starts with the real `/cunk:<skill>` command; a case's `context` is put before the prompt as earlier conversation. Edits are allowed inside the work directory, and so is Bash. MCP connectors are off (`--strict-mcp-config`), so a runner cannot reach outside systems. Check a result's files if one side seems to know too much.
