# cunk

Hand-run skills, agents, and playbooks for DevSecOps practice, from a request to a green merge request: Plan, Design, Code, Build, and Test. Each skill does one job, each agent holds one role, and the `play` skill joins them into playbooks.

```
/plugin marketplace add cunkoncode/skills
/plugin install cunk@cunkoncode
/cunk:setup
/cunk:play
```

To try a local clone: `claude --plugin-dir /path/to/skills`.

## How a run goes

The user enters at the start and at two gates. Between the gates the agent runs without asking.

```
 [IN] a request
   ├─ big picture first ──► plan-big-request ──► one overview file
   ▼
 plan-atdd ──► design-architecture ──► design-threat-modeling ──► mock-ui / mock-prototype (if needed)
   │
 ═══ Gate 1: the user approves the acceptance file, and says whether and where to keep it ═══
   │
 design-component
   ──► implement-test (tester) ‖ implement-tdd (devops)
   ──► review-code, verify-test-pyramid
   ──► implement-ci-flow ──► verify-ci
   │
 ═══ Gate 2: before anything leaves the machine (push, merge request, deploy) ═══
   ▼
 [OUT] code and tests, committed; any document the user approved, where the project keeps it
```

`design-coding-standard` is outside this run: you use it about once per project, to set the coding standard of each program. `review-code` also runs on its own, to audit code that already exists.

A step the project does not use is skipped (see [Project files](#project-files)).

## Rules

- **You start every skill.** Every skill sets `disable-model-invocation: true`.
- **One skill, one job.** A skill teaches its job. The agent finds the project's tools and files in the repo, so a skill never hardcodes a project's tracker, test runner, CI, or coding standard, and gives a default for when the project says nothing.
- **Two layers.** Any skill may read a `core-*` skill's `SKILL.md`. A `core-*` skill reads no other skill, except `core-technical-writing`, which reads `core-unslop-writing`. Workflow skills never read each other: only `play` joins them, and only `play` names agents.
- **Two gates.** The user approves the acceptance file at gate 1. Gate 2 is enforced by the `permissions.ask` rules that `play` adds to the repo's `.claude/settings.json` when they are missing.
- **Only code and tests go into the codebase.** A skill adds no documents or other extra files to the code. Scratch files go under `.cunk/`. A document is kept only when the user approves it, where the project keeps its documents, and it stays short. Losing scratch files costs a rerun, nothing more.
- **Tests and code are written apart.** `implement-test` never reads production code. `implement-tdd` never edits those tests. During a run the acceptance file decides when they disagree, and the user settles it if a criterion is unclear.
- **Tests describe themselves.** A test names the behaviour in domain words and cites no criterion ID, so it still reads right after the acceptance file is gone.

## Project files

What the repo already shows (test runner, language, CI config, code style) the agent finds each time. `setup` records once only what the repo cannot tell, and asks only about what is missing. The suggested place is `.claude/cunk/` or a short section in the project's `CLAUDE.md`.

| Record | Says | Written by |
|---|---|---|
| Documents | where each kind of approved document is kept (repo path, Confluence, ...) | `setup` |
| Tracker | the forge and tracker (GitHub, GitLab, ...) | `setup` |
| CI rules | what the pipeline must do, when the project has no written CI rules | `setup` |
| Coding standard | how the code of each program is written | `design-coding-standard` |

When the project says nothing, a skill uses its default, and the run reports what it assumed at the next gate.

## Skills

| Group | Skill | Job |
|---|---|---|
| Entry | `play` | Take one request to a merge request: pick the playbook (bug fix included), run its steps here or through agents, add the gate 2 rules, stop only at the two gates |
| | `setup` | Record once what the repo cannot tell an agent: where approved documents are kept, the tracker, and what CI must do |
| Core | `core-interview` | Settle decisions with the user in short rounds |
| | `core-blast-radius` | Check what else a change can break, and prove it by running code |
| | `core-technical-writing` | Write a document to the doc standard |
| | `core-unslop-writing` | Strip AI tells from prose |
| | `core-test-behavior` | Judge whether a test fails when the behaviour breaks and keeps passing when only the internals change |
| Plan | `plan-big-request` | Draw the big picture of a large project or problem as a document a person can read later: what it does today, where it is heading, what has to change and why, the parts and their status, decided items, questions to decide and what nobody knows yet. Updates the same overview in every review round |
| | `plan-atdd` | Settle what "done" means for one feature: business rules with real-value examples, so tests can be written without asking back |
| Design | `design-coding-standard` | Set the coding standard of each program from reference profiles: one for the language (C, C++, C#, Java, Go, Dart, TypeScript and JavaScript) and one for the kind of program (microcontroller firmware, native Linux, backend service, command line tool, app with a screen), at a strict, standard or light tier. Writes a draft standard for the team and agents, turns each rule a tool can check on in the project's tool configuration, and asks only what the repo cannot answer. About once per project |
| | `design-threat-modeling` | Model a feature's design with STRIDE before any code, rank the threats, have you decide fix, accept or later and name owners, then write abuse cases for the fixes. Leaves the acceptance file as it is |
| | `design-architecture` | Shape the system for one feature: components, data flow, who owns each piece of state, trust boundaries, API and data contracts. Compares designs when there is a real choice. Before gate 1 |
| | `design-component` | Shape the modules for one approved feature: signatures, errors and the seams tests plug into, so tests and code are written apart at the same time. After gate 1 |
| Mock | `mock-ui` | Quick clickable mock of what the user does, what happens in the system and what comes back, before coding |
| | `mock-prototype` | Small throwaway program that really runs, to answer whether something works, how fast it is or how it behaves |
| Implement | `implement-test` | Black-box end-to-end and component tests for the acceptance rules, written before the code and kept apart by kind |
| | `implement-tdd` | Production code for an approved feature or a bug fix by red-green-refactor, removing before adding and fixing bugs at their cause, until the whole suite passes; writes the unit tests |
| | `implement-ci-flow` | Change the pipeline so it does what the project's CI rules require, without weakening it |
| Verify | `verify-test-pyramid` | Check that the tests prove every acceptance rule, each at the right level, and report the gaps |
| | `verify-ci` | Check that the pipeline blocks what the project's CI rules require |
| Review | `review-code` | Audit existing code against a standard or a reference: a module, feature, diff or whole project. Asks for the scope when you name none. A module or larger also gets an HTML review map. For C#, Go and C it first runs its own `scripts/code-check`, which uses the .NET SDK, `golangci-lint` and `gcc` where they are installed |
| Show me | `show-me-proof` | Run the real system to prove a claim, a fix or an acceptance rule works or fails |
| | `show-me-how` | Trace the real path code takes when it runs, with file:line at each step |
| | `show-me-why` | Find why code or a decision is the way it is, from the record |

Each `SKILL.md` is the source of truth for its skill.

## Agents

| Agent | Owns | Never |
|---|---|---|
| `tester` | Component and e2e tests, verdicts against the acceptance file | Edits production code |
| `devops` | Frontend, backend, unit tests, CI | Edits acceptance tests |
| `support-po` | Documents for people | Makes a product decision; edits code or tests |

Agents name no skills and cannot invoke them (`disallowedTools: Skill`). Each one runs only when you or a playbook names it, for example `@agent-cunk:tester`.

## Files a repo gets

```
.claude/cunk/            setup and design-coding-standard: what the repo cannot tell (suggested place)
.claude/settings.json    play adds the gate 2 permissions.ask rules
.cunk/                   scratch: drafts, the acceptance file before approval, mocks (never committed)
```

Approved documents go where the project keeps its documents.
