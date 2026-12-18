# cunk

@/home/cuongtc9/skills/local/best-practices.md

This repo is the `cunk` Claude Code plugin (github.com/cunkoncode/skills). README.md holds the design; update it in the same change whenever a skill's contract, name, or place in the run changes.

- Write skills by Anthropic's [skill authoring best practices](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices). Read the matching skills in `local/mattpocock-skills` and `local/cursor-plugins/pstack` first.
- Short, but never compressed: full sentences, plain literal words, no aphorisms or metaphors, one term per thing, each rule stated once. A reader must understand a sentence on the first read.
- Use a number (a line or word limit) only when going past it is really wrong.
- One skill, one job, general enough for any project. Nothing project-specific (tools, paths, trackers, standards) goes in a skill; it comes from the project's files.
- Plugin skills in `skills/` all set `disable-model-invocation: true`.
- Two layers. Any skill may read a `core-*` skill's `SKILL.md` by relative path (`../core-<name>/SKILL.md`). A `core-*` skill reads no other skill, except `core-technical-writing`, which reads `core-unslop-writing`. Workflow skills never read each other; only `skills/play` joins them and names agents. Agents never name skills.
- Never hardcode a project's tracker, test runner, CI, or coding standard in a skill; give a default for when the project says nothing.
- Name a skill by its group prefix: `plan-`, `design-`, `mock-`, `implement-`, `verify-`, `show-me-`, `core-`. Only `play`, `setup` and `review-code` have none.
- A skill puts only code and tests into a target repo's codebase, without the documents and other extra files that an agent tends to add. Scratch files go under `.cunk/`, and a document is kept only when the user approves it, where the project keeps its documents.
- Evals are manual and only check how a skill behaves now. Run on haiku while iterating, and on Sonnet before closing a skill. After a run, record what happened and the proposed changes in `evals/goals/findings.json`; the user approves or comments on the goals page, and only then do you change the skill. The user judges results on the eval page. To run one, use the `run-eval` project skill (`.claude/skills/run-eval/`). The run is done only when `evals/<skill>/results.json` holds both sides. `evals/<skill>/` follows the skill's current name.
- Rename a skill's folder, its `name:`, and its evals folder together.
- To rework a skill or a group of skills, follow `evals/FLOW.md`.

## Writing the body of a skill

The reader of a skill is an agent, usually Sonnet, in a later session. Write what that reader follows most easily, in as few words as it needs.

- A person reads the description in the `/` menu. It says what the skill does and when to use it, in plain words. How the skill does its job goes in the body.
- Say in the first sentence what to do. Write direct instructions in everyday words.
- Give examples in a table or in lists that have the same parts each time.
- Spend words on what Claude would get wrong without being told, and leave out what it does anyway.
- Keep a heading over each part, such as Examples. When you delete sentences, keep the headings.
- A remark from the user says what they want. Do not paste it into the skill as a new sentence, and check the whole skill for the same kind of problem.
- When a sentence is wrong, first ask whether the skill needs it at all. Delete it instead of rewording it when Claude would do the job right without it.
- When one of Claude's habits costs the user, such as testing its own output at length, say what to do instead. Deleting the sentence that asked for it does not stop the habit.
- Teach the job and leave the rest to the agent. Add no rule that stops the agent from doing what the user asks, such as "never edit code, even when asked" or "do not commit". Keep such a rule only when the job fails without it, such as a test writer not reading production code.
- Do not name the input files, because the agent can find them. Name an output place only as a suggestion.
