# cunk

A toolbox of Claude Code skills for building software the DevSecOps way: plan, design, build, test, check and prove, with security in each stage. Each skill does one job and works on its own. A few flow skills join them so that a whole job runs with only two gates.

```
/plugin marketplace add cunkoncode/skills
/plugin install cunk@cunkoncode
```

To try a local clone: `claude --plugin-dir /path/to/skills`.

## Which one to type

| You have | Type |
|---|---|
| A feature or a change, vague or exact | `/cunk:flow-feature` |
| Something broken | `/cunk:flow-bugfix` |
| A text that other people will read | `/cunk:flow-document` |
| One step of a job | the skill for that step, from the [table below](#skills) |
| A feeling that the agent is going the wrong way | a `principle-*` skill |
| A project where you repeat the same instructions | `/cunk:setup` |

## Three kinds of skill

| Kind | Holds | Knows other skills |
|---|---|---|
| Single skill | How to do one job well | No |
| `flow-*` | The order of the steps, who does each, and where to stop. It teaches no job itself | Yes, it is the only kind that does |
| `principle-*` | One way of thinking, with questions to ask and what to show | No |

When a job needs two skills, a flow skill joins them. A single skill never calls, reads or expects another one.

What differs between projects, such as the test command, the pipeline, the deploy and the form of a commit message, stays in the project's `CLAUDE.md`. Every session reads that file, so a skill does not have to ask for it. `setup` writes it.

## How a feature goes through

```
 a request: vague, exact, or a change to something half built
   │
   │  plan-interview     only when something is open
   │  plan-atdd          rules with real examples
   │  design-approach    the ways to build it, after principle-first-principles
   │  design-architecture, design-threat-modeling   when the change needs them
   ▼
 ═══ Gate 1: you agree on the rules, the approach, the files it touches and how it will be proven ═══
   │
   │  implement-test     a new agent, which does not see the plan for the code
   │  implement-tdd      after principle-subtract
   │  review-code, verify-security   new agents, at the same time
   │  show-me-proof      on the running system
   ▼
 ═══ Gate 2: you see the proof and what was not checked, before a push, a merge request or a deploy ═══
```

- **It starts where the work is.** A step whose result already exists is not done again.
- **It shows what it skipped.** A step that was left out, and a review finding that was not fixed, is listed at the gate with the reason.
- **The request may change on the way.** The flow goes back to the first step whose result changes, and removes the code that became useless.
- **It works in its own git worktree,** so that several sessions can work on one project.
- **Results stay in the chat.** A file is written only when it is the thing you asked for, or when work goes on in another session, as with `plan-split`. When a session is lost, run it again.

## Skills

| Stage | Skill | Its one job |
|---|---|---|
| Whole job | `flow-feature` | From a request to tested, reviewed and proven code |
| | `flow-bugfix` | From a bug to a proven fix |
| | `flow-document` | Write a document, then remove what reads as AI-written |
| Project | `setup` | Write into `CLAUDE.md` what is different about this project |
| Plan | `plan-big-request` | Draw the big picture of a large project or problem for a person to read |
| | `plan-interview` | Settle the open questions behind a request |
| | `plan-atdd` | Say what "done" means, as rules with real examples |
| | `plan-split` | Cut large work into cards that separate sessions can finish |
| Design | `design-approach` | Show the ways to build it and what each costs, for you to choose |
| | `design-architecture` | Design how a feature fits into the system: data flow, owners, contracts |
| | `design-threat-modeling` | Find how a design can be attacked, and rank the threats |
| | `design-coding-standard` | Write the project's coding standard, with what checks each rule |
| Mock | `mock-ui` | A clickable page that shows how a feature will work |
| | `mock-prototype` | Answer a question by running a small throwaway program |
| Build | `implement-test` | End-to-end and component tests, written without reading the code |
| | `implement-tdd` | Code, written test-first |
| | `implement-ci-flow` | Write or change the pipeline |
| Check | `review-code` | Review code against a standard, with an HTML map for a module or larger |
| | `verify-security` | Find secrets, vulnerable dependencies and holes in written code |
| | `verify-blast-radius` | Find what a change affects beyond the edited lines |
| | `verify-ci` | Find what the pipeline lets through |
| Understand | `show-me-why` | Why the code is the way it is |
| | `show-me-cause` | Where a bug comes from |
| | `show-me-proof` | Whether it really works |
| Write | `write-document` | Write a text that its reader understands |
| | `write-unslop` | Remove what makes a text read as AI-written |
| Think | `principle-subtract` | Remove before you add, and leave out what nobody asked for |
| | `principle-first-principles` | Start from the need and not from what is there |
| | `principle-test-behavior` | Test what the caller sees |

Deploy and operation have no skill. How they are done differs in every project, so they belong in its `CLAUDE.md`.

## Principles

A principle is more than a reminder in two ways:

- **It works at any moment.** Before the work it steers what comes next. When a plan or a diff already exists, it checks that.
- **It has to show something.** The reply says what was changed because of it, or that nothing had to change. This way you can see whether it had an effect.

There are three ways to use one:

| You want | Do |
|---|---|
| To remind the agent now | Type `/cunk:principle-subtract` |
| To have it noticed at the right moment | Nothing. Claude may start `principle-subtract` and `principle-test-behavior` by itself |
| To have it apply always in one project | Add a line to that project's `CLAUDE.md`, such as "Apply cunk:principle-subtract to every code change" |

Every other skill runs only when you type it or when a flow reaches it. `principle-first-principles` is one of them, because it can reopen a design that you already agreed on.

Each `SKILL.md` is the source of truth for its skill.
