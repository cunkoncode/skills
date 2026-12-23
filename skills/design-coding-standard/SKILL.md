---
name: design-coding-standard
description: Writes a project's coding standard, where each rule names the tool or the review that checks it. Use when a project starts or when its standard changes.
disable-model-invocation: true
---

# Coding standard

Write the coding standard for each program in the project, name what checks each rule, and ask the user only what the repo cannot answer. The standard is one file, the standard file, that developers and agents follow when they write and review code.

Terms used here:

- A **program** is one thing that is built and run on its own: a firmware image, a daemon, a service, a command line tool, an app.
- A **part** is a layer, a module or a feature folder inside a program. One part **depends on** another when its code imports it.
- The **kind** of a program says what it runs as. The **tier** says how strict its rules are.

## 1. Read the project

Read the standard file if it exists, then the docs, build, tool configuration and CI files, and the source tree. Search the imports across the source tree, because the name of a folder does not show what its code depends on.

This is to understand the project and propose well, not to review it. Do not list code that differs from a rule. Code that holds only a framework's starter files counts as a new project.

## 2. Find the programs and pick the reference files

List each program: its path, language and version, kind, and what it is for. One repo can hold programs of different kinds. Each gets its own section in the standard file.

Read [base.md](reference/base.md) always. Then read the language file and the kind file that match the program, and no others. If a program's language or kind has no reference file, say so, use base.md, the project's own configuration and the language's official style guide, and tell the user that these parts do not come from a reference.

Ask only about what the repo does not show, each question with a recommended answer.

## 3. Decide

The standard is defined from the start, whether the code is new or old. What the project already does is a reason for a proposal, not a record to copy. A tool configuration that the project uses and that works is a strong reason to keep it. When you propose to change it, say what it would cost.

**Tier.** Set it by what a defect costs, as base.md says.

**Code structure.** Offer only the structures from the kind file that suit this program. If only one does, say so and do not invent others. When the code already follows a structure, it is one of the options. Name a pattern only if the code really follows it. When the user named a structure, include it, and say plainly if it is more than the program needs.

Recommend the simplest structure that is enough. Each layer, interface or split in it must meet a need that you found in the project or heard from the user, and you name that need. A need that might appear later does not count.

**Every other section.** Take the value for the program's tier. Where the repo shows a practice or a tool configuration for the same decision, use it. Ask only where the Ask column says `always`, or says `if unclear` and the repo does not show the answer.

## 4. Write the draft

Write it at once, from the tier defaults and what the project shows, and do not wait for answers. The user may already have chosen and asked you to write; then write, and ask nothing more.

- Write the standard file by the layout and rules in [base.md](reference/base.md). Keep it where the project keeps its documents, or suggest a place, and write "Status: draft" at the top. If a standard file already exists, replace the sections of the programs you decided and keep the rest. If a line elsewhere contradicts the new rules, show it to the user.
- Include a rule because this program needs it, and not because a tool happens to have it.
- For a rule that a tool can check, name the tool and its setting in the `Checked by` column, and say whether the setting is already on. Turning it on changes the project's build, so offer it in the reply as the next step. When the code structure is still open, add its dependency rules after the user chooses.
- A decision with `always` that the repo does not answer gets the tier default in the draft, and you ask about it in the reply.

## 5. Reply

Put this in the reply, not in a file:

1. For each program, one line: path, language, kind, tier, and the reason for the tier.
2. Where the draft is, and which tool settings its rules need that are not on yet.
3. When the structure is open, for each option its name, a short description and a plain-text diagram where an arrow means "depends on", using the project's own names for parts. Then one table that compares the options on what differs for this program, such as where one real feature would go, what it costs to reach it from the current code, and what would make the structure no longer enough. Then your recommendation and the reason for it.
4. The decisions marked `always` that the repo does not answer, and any tool you propose to add with what it would add and cost.
5. When the user had already chosen, what you decided for them, so they can change it.

Do not list the defaults in a table and do not repeat the draft. Name them in one sentence and point to the draft.

## 6. Accept

The draft stays a draft until the user accepts it. Change it for their answers, and add the dependency rules. Then remove the status line and suggest this line for the project's `CLAUDE.md`, with the path of the file:

> Follow `<path>`. Read its Common section and the section of the program you change, and run that section's required tools before you report the work done.

## Examples

| Request | What you do | What you answer |
|---|---|---|
| "Set the coding standard for this Go service." The repo has `.golangci.yml` and the structure is open. | Draft with the `standard` defaults and the existing linter configuration, and mark the linters that are not on yet. | Program line, draft path, the structure options with diagram, table and recommendation, the settings to turn on, and a question about what a defect costs. |
| "Use hexagonal, standard tier, write it." | Write the draft with the structure, and name the depguard rule that checks each dependency. | Program line, draft path, the settings to turn on, then what you decided for them. |
| "Standard for our C firmware." The repo does not say how heap and unrecoverable faults are handled. | Draft with the tier defaults and the project's `.clang-tidy`. | Program line, draft path, and two questions: the heap policy and the failure policy. |
