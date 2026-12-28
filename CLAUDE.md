# cunk

@/home/cuongtc9/skills/local/best-practices.md

This repo is the `cunk` Claude Code plugin (github.com/cunkoncode/skills). README.md holds the design; update it in the same change whenever a skill's contract, name, or place in the run changes.

- Write skills by Anthropic's [skill authoring best practices](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices). Read the matching skills in `local/mattpocock-skills` and `local/cursor-plugins/pstack` first.
- Short, but never compressed: full sentences, plain literal words, no aphorisms or metaphors, one term per thing, each rule stated once. A reader must understand a sentence on the first read.
- Use a number (a line or word limit) only when going past it is really wrong.
- One skill, one job, general enough for any project. It works when the user calls it alone, from whatever the chat and the project already hold. Test the one job with this question: does it have a second result that someone could want without the first? Then it is a second skill.
- What differs between projects (test command, pipeline, deploy, tracker, standard, commit message) goes in that project's `CLAUDE.md`, never in a skill.
- Plugin skills in `skills/` set `disable-model-invocation: true`, except `principle-subtract` and `principle-test-behavior`, which Claude may start by itself.
- Only a `flow-*` skill names other skills. When a job needs two skills, write a flow skill that joins them. A flow skill holds the order, who does each step and where to stop, and teaches no job itself. After a change, search `skills/` for the names of other skills to check this.
- A `principle-*` skill holds one way of thinking. It has the parts Ask or Steps, Examples and Show it, works before the work and on a plan or diff that already exists, and makes the agent say what changed because of it.
- Never hardcode a project's tracker, test runner, CI, or coding standard in a skill; give a default for when the project says nothing.
- Name a skill by its group prefix: `flow-`, `plan-`, `design-`, `mock-`, `implement-`, `verify-`, `show-me-`, `write-`, `principle-`. Only `setup` and `review-code` have none.
- The result of a skill is its reply, or code. It writes a file only when the file is what the user asked for, such as a standard or a mock, or when the work goes on in another session. It asks for no state, handoff or notes file.
- Rename a skill's folder, its `name:` and its row in README.md together.
- Each skill has three eval cases in `evals/cases/<skill>.json`. `python3 evals/run.py <skill>` runs them on Sonnet. Then read `evals/results/<skill>/*.md`, grade each case by its criteria, and propose changes to the skill. A case never copies an example from the skill.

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

## Rules that an agent does not need to work around

An agent under a bad rule keeps its words and misses its purpose. Check each skill against these:

- Give the criterion and not a number. "At most 3 questions" made every run ask exactly 3, with one filler or with two questions joined. "Ask what can be answered now, one decision in each question" does not.
- Give every hard rule an honest way out, such as "not run, because ..." or "no test, because ...". Without one, the agent claims that it did the thing.
- When the agent decides to skip a step or to reject a finding, it must show that to the user with the reason.
- Be strict only where a mistake is hard to undo or where a shortcut helps the agent. There, prefer a structure over words: a separate subagent for the tests, or a permission for the push.
- Decide how much freedom the job needs: high (only the goal), medium (a frame) or low (exact steps). When one skill needs two levels, it is often two jobs.
