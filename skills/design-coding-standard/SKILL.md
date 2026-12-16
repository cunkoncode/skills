---
name: design-coding-standard
description: Decides how the code of a whole project is organised (its parts, which may depend on which, and where each kind of code goes) and records the user's choice in .claude/cunk/standards.md. Use when a project starts, to write down the structure that existing code follows, or when the user wants to change that structure.
disable-model-invocation: true
---

# Code structure

Help the user decide how the code of the whole project is organised, then write the decision down so that later design, implementation and review follow it. Designing one feature, such as its API contracts or function signatures, is not part of this job.

In this skill, a **part** is a layer, a module or a feature folder. One part **depends on** another when its code imports it.

The only file you may change is `.claude/cunk/standards.md`, and only after the user has chosen. Do not create, move or rewrite code or folders, and do not commit.

Write replies in the user's language, headings and labels included.

## 1. Read the project

Read `.claude/cunk/standards.md` if it exists, the README and design documents, the build files and the source tree. Then search the imports across the source tree, because the name of a folder does not show what its code depends on. If you did not check some of the code, say which.

Code that holds only a framework's starter files counts as a new project.

## 2. Existing code: describe it first

Before anything else, describe the structure the code uses now:

- a diagram of the parts and what each depends on
- where each kind of code goes (the kinds are listed in step 5)
- the places where the code breaks its own pattern, with file and line
- the differences from `standards.md`, if that file already describes a structure

Use the name of a pattern only if the code really follows it. Otherwise describe the structure in plain words, for example "grouped by layer, except two feature folders".

If the user has not asked for a change, do not propose one. Ask whether to record the current structure and, for each place that breaks the pattern, whether the rules should allow it or treat it as old code. If the user wants it recorded, go to step 5.

## 3. Choose the options

Do this for a new project, or when the user asked for a change.

If the project cannot tell you something that would change your options or your recommendation, ask first. Typical examples are what the program will do, how much business logic it will have, which outside systems it talks to and how many people will work on it. To ask well, read `../core-interview/SKILL.md`.

A structure combines separate choices:

- **How code is grouped:** by kind (all request handlers together) or by feature.
- **Which way dependencies point:** each layer depends on the one below it (for example API, application, domain, infrastructure), or the business logic depends on nothing and uses databases and outside systems through interfaces (hexagonal, also called ports and adapters).
- **Whether reading and writing use separate models** (CQRS).

A few plain modules, or the structure the framework already proposes, are also options, and often the best ones.

Offer only structures that suit this project. If only one does, say so and do not invent others. When the user asked for a change, the current structure is one of the options. When the user named a structure, include it, and say plainly if it is more than the project needs.

Recommend the simplest structure that is enough. Each layer, interface or split in it must meet a need that you found in the project or heard from the user, and you name that need. A need that might appear later does not count. Needs that justify more structure:

- Grouping by feature: there are many features, and they change separately.
- Interfaces between business logic and outside systems: there is real logic to test without a database or network, or an interface has two or more implementations now or in an agreed plan.
- CQRS: reads need a different data model from writes, or have a very different load.

## 4. Present them

Put all of this in the reply itself, not in a file:

1. For each option, its name, a short description and a plain-text diagram in a code block, where an arrow means "depends on". Use the project's own names for features and parts.
2. One table that compares the options on what differs for this project. Useful rows are where the code of one real feature would go, what can be tested without a database, how much extra code each feature needs, what it costs to get there from the current code, and what would make the structure no longer enough.
3. Your recommendation and the reason for it.

Then ask which one the user wants, and wait.

## 5. Record the choice

If a rule is still undecided, for example whether one feature may depend on another, ask before writing.

Write a `## Code structure` section in `.claude/cunk/standards.md`:

- Replace an existing section about structure, and keep the rest of the file.
- If a line elsewhere in the file contradicts the new rules, show it to the user and ask what to do.
- If the file does not exist, create it with this section only, and tell the user that it holds no other coding conventions yet.

Write each rule so that a reviewer can tell from a diff whether the change breaks it. "Keep the business logic clean" cannot be checked. "`src/domain/` imports nothing from `src/infrastructure/` and no database or HTTP library" can.

The section holds:

- the structure and why it was chosen, in one or two sentences
- each part, its path and what it may depend on
- where each kind of code goes: entry points (request handlers, commands, jobs, screens), input validation, business rules, data access, calls to outside systems, code shared between parts, and start-up and wiring. Leave out the kinds the project does not have.
- if some existing code does not follow the rules, its paths and how to treat it

If the project holds several programs with different structures, give each one its own subsection.

<example>

```markdown
## Code structure

Grouped by feature, without shared layers, because the features change separately and have little business logic.

| Part | Holds | May depend on |
|---|---|---|
| `src/features/<name>/` | everything for one feature | `src/shared/`; another feature only through its `index.ts` |
| `src/shared/` | database client, sign-in, logging | no feature |
| `src/main.ts` | start-up and wiring | any part |

Where code goes:

- Request handlers and input validation: `src/features/<name>/routes.ts`
- Business rules: `src/features/<name>/rules.ts`, which imports no database or HTTP library
- Database queries: `src/features/<name>/queries.ts`
- Calls to an outside service: a file named after the service, in the feature that uses it, or in `src/shared/` when two features use it

Old code: `src/controllers/` does not follow these rules. Fixes there are fine. New features do not go there.
```

</example>

After writing, tell the user what you wrote, and that no code was moved and nothing was committed.
