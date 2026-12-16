# cunk

This repo is the `cunk` Claude Code plugin (github.com/cunkoncode/skills). README.md holds the design; update it in the same change whenever a skill's contract, name, or place in the run changes.

- Write skills by Anthropic's [skill authoring best practices](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices). Read the matching skills in `local/mattpocock-skills` and `local/cursor-plugins/pstack` first.
- Short, but never compressed: full sentences, plain literal words, no aphorisms or metaphors, one term per thing, each rule stated once. A reader must understand a sentence on the first read.
- Use a number (a line or word limit) only when going past it is really wrong.
- One skill, one job, general enough for any project. Nothing project-specific (tools, paths, trackers, standards) goes in a skill; it comes from the project's files.
- Plugin skills in `skills/` all set `disable-model-invocation: true`.
- Two layers. Any skill may read a `core-*` skill's `SKILL.md` by relative path (`../core-<name>/SKILL.md`). A `core-*` skill reads no other skill, except `core-technical-writing`, which reads `core-unslop-writing`. Workflow skills never read each other; only `skills/play` joins them and names agents. Agents never name skills.
- A skill states the outcome of its step and reads the method from the target project's `.claude/cunk/<file>.md`. Never hardcode a project's tracker, test runner, CI, or coding standard in a skill; give a default for when the file is missing.
- Name a skill by its group prefix: `plan-`, `design-`, `mock-`, `implement-`, `verify-`, `show-me-`, `core-`. Only `play`, `setup` and `review-code` have none.
- In a target repo a skill commits only code and tests. Anything else it writes goes under `.cunk/` and is kept only after the user approves it, at the place `storage.md` names.
- Evals are manual and only check how a skill behaves now. Run on haiku while iterating, and on Sonnet before closing a skill. After a run, record what happened and the proposed changes in `evals/goals/findings.json`; the user approves or comments on the goals page, and only then do you change the skill. The user judges results on the eval page. To run one, use the `run-eval` project skill (`.claude/skills/run-eval/`). The run is done only when `evals/<skill>/results.json` holds both sides. `evals/<skill>/` follows the skill's current name.
- Rename a skill's folder, its `name:`, and its evals folder together.
- To rework a skill or a group of skills, follow `evals/FLOW.md`.
