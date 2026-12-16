---
name: show-me-why
description: Finds why code or a decision is the way it is, from the record: git history, docs, comments, issues. Use when the user asks why something was done.
disable-model-invocation: true
---

**Reads:** git log and blame, commit messages, ADRs and docs, code comments, and linked issues or PRs if reachable locally.
**Writes:** nothing; the answer stays in chat.
**Done when:** each reason given cites a source, or the answer says that no source records one.
**Stops for the user when:** the question does not name a place or decision you can locate.

A reason is only history if someone wrote it down. Look for the record, quote it, and cite where it lives. Write replies in the user's language.

## Steps

1. Locate the code or decision, then trace when it appeared: `git log -S`, `git log -L`, `git blame`, to the commit that introduced it and the ones that changed it.
2. Read those commit messages, then the docs and ADRs, code comments nearby, and any issue or PR they link, as far as they are reachable locally.
3. Answer with the reason first, then the sources.

## Cite every source

Give the path, commit hash, and date for each: `a1b2c3d, 2025-03-14, "drop retry on 409"`. Quote the line that gives the reason, briefly. If sources disagree, or the reason changed over time, show both in date order.

## When no source says why

Say so plainly: "No commit, doc, or comment records why." Name what you searched, so the user knows the gap is real. Never write a rationale that sounds plausible; an invented reason will be repeated as fact.

After that, you may offer an opinion on the choice, if it helps, under a label such as "My opinion, not history:". Keep it short and apart from the cited history.

<example>
**Why:** the retry was removed because it double-charged on timeouts.
- `7f3e9a1`, 2025-03-14: "remove retry; payment API is not idempotent".
- `docs/adr/0007-payments.md`: same reason, with the incident.
</example>
