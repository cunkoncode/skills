---
name: run-eval
description: Run the eval cases for one cunk skill, with and without the skill, and write the results where the eval page shows them. Use when the user says "chạy eval <skill>", "eval <skill>", or names this skill.
argument-hint: <skill> [case-id ...] [haiku|sonnet|opus]
---

# run-eval

The page (`python evals/serve.py`) reads nothing but `evals/<skill>/results.json`, so **the run is not done until every side of every case is recorded there**.

Arguments: $ARGUMENTS

1. Parse a skill name from `skills/`, optional case ids, and an optional model. The default model is `haiku`.
2. Run, in the background:

   ```
   python evals/run.py run <skill> [case-id ...] --model <model>
   ```

   With no case ids it runs every case with `"ready": true`. Each side is a real headless Claude Code session (`claude -p`) started inside its own work directory; the side with the skill loads this repo as a plugin and starts with the real `/cunk:<skill>` command. The script records each side into `results.json` as it finishes.
3. Check that it printed `recorded` for both sides of every case. Rerun a case id whose side failed.
4. Report in two or three lines which cases were recorded and that http://127.0.0.1:4180/#<skill> shows them. Do not say which side is better unless you were asked to grade.
