---
name: review-code
description: Reviews code against a standard and reports findings with file:line evidence and severity. Works in any language on a repo, module, feature, diff, PR or single concern such as security or readability. Use when asked to review or audit code, compare it with a reference implementation or coding guide, or find risks, dirty code or dead code. Asks for the scope when the request does not state one.
disable-model-invocation: true
---

# Review code

Use whatever read and search tools you have. Nothing here assumes a language.

Scale every step to the scope, but skip none.

- **Short diff.** Steps 1 to 3 take a minute. Still glance at `docs/` and sibling folders, because a rule may cover exactly that small unit. Verify by rereading the lines you cite. Report a short list.
- **Whole service.** Do each step in full.

Read [review areas](reference/review-areas.md) while surveying and [finding format](reference/finding-format.md) while recording.

## 1. Fix the scope before reading code

Take four decisions from the request, the conversation or the repo's docs. Ask only for what is missing.

| Decision | Options |
|---|---|
| **Scope** | whole project, one module or folder, a diff or PR, one feature or flow such as login |
| **Standard** | a reference implementation, ADRs or a coding guide, the repo's own conventions, general best practice |
| **Lens** | security, correctness and contracts, reliability, readability and dirty code, tests, deployment. Default: all, in risk order |
| **Output** | see below |

Output:

- Always answer in chat.
- Add a report file when the scope is large or the user asks. Write it under `.cunk/` unless told where, and never commit it, because old reports in a repo mislead later reviews.
- For a module, feature or whole project, also build an [interactive HTML review map](reference/visual-map.md), unless the user declines.

**Ask before reading code when the request states no scope.** Do not ask if the answer would not change the work:

- the repo is small
- the target is named, such as a file or a PR
- the code was edited earlier in this conversation
- the user left the choice to you, as in "any change" or "whatever matters most"

Glance at the top-level folders first, so the options name real ones. Ask once, with your recommendation first, using `AskUserQuestion` if available. See [the example](examples/scope-clarification.md).

**When nobody can answer,** as in a subagent or a pipeline, do not stall. Put your questions at the top of the report, each with the assumption you took, and continue.

### Vague scopes

**A feature or flow** is not a folder.

- Find its entry points, such as a route, handler or consumer.
- Trace who may call it, including authentication and authorization, and what it reaches, including persistence and external calls.
- List the files you traced.
- If the name matches nothing literally, list the plausible readings. Review the broadest one that is still a single feature. For "check invoice", review the whole invoice feature and trace the checking paths first. Name the other readings as not covered.

**A change.**

- With git, use the diff or commit. For "any change", use the latest.
- Without version control, use files edited this session, then the newest modification times.
- If neither identifies a change, ask which files changed.
- If you cannot ask, or the user left the choice to you, say that no change can be identified. Review one cohesive unit you can read fully and call it a module review. Prefer authorization, a contract with another system or a message handler over a helper.

Write the scope, and what it leaves out, in the report header.

## 2. Learn the standard first

Read the standard before the code, so you judge against it and not against taste.

- **Find it.** Use the one the user named. Otherwise look in `.claude/cunk/standards.md`, `docs/`, ADR folders and coding guides, and for a reference repository in sibling folders, parent folders and the user's home folder. If you find none, use the repo's own conventions, then general best practice. Say what you chose and why.
- **Say which sections apply,** which you skipped and why.
  - A rule does not apply when its subject is absent, such as message rules in a service without messaging.
  - A rule still applies when the code solves the same problem another way. Folder layout, layer separation, error model and naming gaps are violations, not "a different architecture".
  - Move those gaps into one grouped migration list only if the standard marks the code as legacy or the user says so.
- **Check the reference.** Open its counterpart for each area you judge. "The reference does X" needs a file from the reference. Confirm that numbers and paths in docs and ADRs exist before you cite them.
- **Intentional choices are not findings,** such as shared libraries the user deliberately left out. If the code references something absent from the repo, check whether the reference repo provides it. If not, it is unverified, not a defect.
- **Earlier review files are leads, not evidence.** Do your own pass first. Then check them for missed areas, confirm in the code anything you take, and say so.

## 3. Survey the scoped code

**Run the tools first.** For C#, Go or C, your first command in this step is:

```
python3 ${CLAUDE_SKILL_DIR}/scripts/code-check <repo>
```

`${CLAUDE_SKILL_DIR}` is the folder that holds this file. Do this before any `grep`, `wc` or read of a source file, also when the scope is one folder. Take sizes, naming, unused code, dependency directions and linter warnings from its output. Do not count them again by hand. [Tools by language](reference/tools.md) lists what each run covers. If the command cannot run, say so in the report and use search.

List the entry points, what the code calls, what calls it, its rough size and where the risky code is. This list sets the reading order.

If the scope is too large to read end to end, roughly more than a few thousand lines:

- Rank areas by risk. Authorization, external contracts, persistence, background workers and message handling usually come first.
- Read the top areas end to end before measuring readability or checking fine points of the standard.
- Report the rest as not covered, or offer to continue area by area.

A few traced findings beat many guessed ones.

For a module, feature or whole project, also take the inventories for the [deep checks](reference/visual-map.md) over the whole scope:

- every entry point and its guard
- classes or modules and their dependencies
- each written rule of the standard
- sizes and long methods

Use search or a throwaway script for what no tool gives. An odd guard or a dependency against the layers shows where to read next.

Track coverage in three groups. An unread in-scope area is never out of scope.

- **Out of scope:** agreed to leave out.
- **Not covered:** in scope, not read in depth.
- **Unverified:** needs a running system, or code that is not here.

Leave generated or vendored code, such as migrations, `*.g.*` and build output, out of measurements and say so. Measure with `wc`, `grep` or language tools, not by eye, and say how. If nothing can be built or linted, say which numbers are heuristic and check the top candidates by hand.

## 4. Compare and read, in order of risk

Work through the [review areas](reference/review-areas.md) for the chosen lens. Check each candidate issue, harder for a more severe claim:

1. Open the code at the exact line.
2. Look for what could disprove it: the callee, other usages, the config.
3. Look for a mitigation elsewhere, such as a retry, a reconciliation job or a check in the caller. If one exists, report the remaining risk and name the mitigation, or drop the finding.
4. [Record it](reference/finding-format.md).

When the cause is in shared code, such as a guard, helper, mapper or base class, check every in-scope caller and the sibling paths that skip it. One cause may deny access on one path and leave another open. The worst case sets the severity.

Facts come from files you opened. Mark a claim that needs a running system as **inferred**.

## 5. Verify before reporting

- Reopen the cited lines of every critical and high finding, and any line you did not open in this session.
- Recount every number you quote, including counts per severity and the fix order.
- Drop findings that the user's corrections or the surrounding code disprove, and say so. Do not just reword them.
- Check severity against the [rubric](reference/finding-format.md).

## 6. Write the report

Write for whoever must act on it.

- Include the verdict, findings by severity, coverage, and a fix order if there are more than a handful of findings.
- Add a comparison table or a readability section when the standard or lens calls for one.
- For a diff, keep to changed lines and their direct callers, as a short list.
- If important in-scope areas were not covered, say "partial review" in the verdict and name them.
- Write in the user's language.

For the shape, see the [whole project](examples/full-project-review.md) and [one module](examples/scoped-review.md) examples. Do not copy their sections or findings.

Build the [HTML map](reference/visual-map.md) from the final findings and inventories. Ids, evidence and counts must match the report.

## 7. Hand over

Tell the user:

- the verdict in one or two sentences
- counts per severity
- where the report is
- what was not covered or not verified
- that the review is static, if nothing was run

Offer the next step, such as fixes or cleanup. Do not start it.

## Rules

- A finding is one claim, its evidence, and a concrete fix or the question that decides it. No evidence, no finding.
- Put a candidate you could neither confirm nor rule out in a short list of open leads, with its location and what would decide it.
- Never modify the code. Do not build or run it unless the user asks, because builds and tests can have side effects.
