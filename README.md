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
   ├─ foggy or too large ──► plan-big-request ──► one scratch file
   ▼
 plan-atdd ──► design-architecture ──► design-threat-modeling ──► mock-ui / mock-prototype (if needed)
   │
 ═══ Gate 1: the user approves the acceptance file, and says whether and where to keep it ═══
   │
 design-component
   ──► implement-component-test + implement-e2e-test (tester) ‖ implement-tdd (devops)
   ──► verify-code-quality, verify-test-pyramid
   ──► implement-ci-flow ──► verify-ci
   │
 ═══ Gate 2: before anything leaves the machine (push, merge request, a write to an outside system) ═══
   ▼
 [OUT] code and tests, committed; any document the user approved, where the project keeps it
```

`design-coding-standard` is outside this run: you use it about once per project, to set how the code is organised. `review-code` is outside it too: you use it to audit code that already exists.

A step the project does not use is skipped (see [Project files](#project-files)).

## Rules

- **You start every skill.** Every skill sets `disable-model-invocation: true`.
- **One skill, one job.** A skill states the outcome of its step. The project says how to reach it, in `.claude/cunk/`. A skill never hardcodes a project's tracker, test runner, CI, or coding standard.
- **Two layers.** Any skill may read a `core-*` skill's `SKILL.md`. A `core-*` skill reads no other skill, except `core-technical-writing`, which reads `core-unslop-writing`. Workflow skills never read each other: only `play` joins them, and only `play` names agents.
- **Two gates.** The user approves the acceptance file at gate 1. Gate 2 is enforced by the `permissions.ask` rules that `setup` writes into the repo's `.claude/settings.json`.
- **Only code and tests are committed.** Everything else a skill writes is a scratch file under `.cunk/`, kept out of git through `.git/info/exclude`. A document is kept only when the user approves it, at the place `storage.md` names, and it stays short. Losing scratch files costs a rerun, nothing more.
- **Tests and code are written apart.** `implement-component-test` and `implement-e2e-test` never read production code. `implement-tdd` never edits those tests. During a run the acceptance file decides when they disagree, and the user settles it if a criterion is unclear.
- **Tests describe themselves.** A test names the behaviour in domain words and cites no criterion ID, so it still reads right after the acceptance file is gone.

## Project files

`setup` walks the user through these and asks only about what is missing. Each file says how this project does one step, or that the project does not use that step.

| File | Says | Read by |
|---|---|---|
| `test.md` | how tests are written and run (Playwright, a command line, ...) | `design-component`, `implement-*-test`, `implement-tdd`, `verify-test-pyramid`, `core-blast-radius` |
| `standards.md` | the project's coding standard, including how its code is organised (`design-coding-standard` writes that section) | `design-component`, `implement-tdd`, `verify-code-quality` |
| `ci.md` | whether CI is required, and what it must run | `implement-ci-flow`, `verify-ci` |
| `tracker.md` | the forge and tracker (GitHub, GitLab, ...) | `play` |
| `storage.md` | where each kind of approved document is kept (repo path, Confluence, ...) | `play` |

When a file is missing, a skill infers the method from the repo or uses its default, and the run reports what it assumed at the next gate. When a document has no place in `storage.md`, the user is asked at the gate and the answer is written there.

## Skills

| Group | Skill | Job |
|---|---|---|
| Entry | `play` | Pick a playbook, run its steps here or hand them to agents, stop at the gates |
| | `setup` | Configure `.claude/cunk/` and the gate 2 rules for this repo |
| Core | `core-interview` | Settle decisions with the user in short rounds |
| | `core-blast-radius` | Check what else a change can break, and prove it by running code |
| | `core-technical-writing` | Write a document to the doc standard |
| | `core-unslop-writing` | Strip AI tells from prose |
| Plan | `plan-big-request` | Turn a foggy or large request into a map in one scratch file: destination, out of scope, slices, open decisions. Run it again on the map to settle one decision at a time |
| | `plan-atdd` | Write the acceptance file for a feature |
| Design | `design-coding-standard` | Set how the project's code is organised: parts, what may depend on what, where code goes. About once per project |
| | `design-threat-modeling` | Model a feature's design with STRIDE before any code, rank the threats, have you decide fix, accept or later and name owners, then write abuse cases for the fixes. Leaves the acceptance file as it is |
| | `design-architecture` | Shape the system for one feature: components, data flow, who owns each piece of state, trust boundaries, API and data contracts. Compares designs when there is a real choice. Before gate 1 |
| | `design-component` | Shape the modules: interfaces and the seams tests attach to. After gate 1 |
| Mock | `mock-ui` | Quick clickable mock of what the user does, what happens in the system and what comes back, before coding |
| | `mock-prototype` | Small throwaway program that really runs, to answer whether something works, how fast it is or how it behaves |
| Implement | `implement-component-test` | Component tests from the acceptance file |
| | `implement-e2e-test` | End-to-end tests from the acceptance file |
| | `implement-tdd` | Production code, one red-green slice at a time |
| | `implement-ci-flow` | Change the pipeline to what `ci.md` requires |
| Verify | `verify-code-quality` | Review the diff against the acceptance file and `standards.md` |
| | `verify-test-pyramid` | Check the suite's shape and find criteria with no test |
| | `verify-ci` | Check the pipeline against `ci.md` |
| Review | `review-code` | Audit existing code against a standard or a reference: a module, feature, diff or whole project. Asks for the scope when you name none. A module or larger also gets an HTML review map. For C#, Go and C it first runs its own `scripts/code-check`, which uses the .NET SDK, `golangci-lint` and `gcc` where they are installed |
| Show me | `show-me-your-work` | Run the real system, collect evidence, and explain it |
| | `show-me-how` | Explain how a piece of code works by tracing it |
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
.claude/cunk/            setup; how this project does each step (committed)
.claude/settings.json    setup adds the gate 2 permissions.ask rules
.cunk/                   scratch: drafts, the acceptance file before approval, mocks (never committed)
```

Approved documents go where `storage.md` says.
