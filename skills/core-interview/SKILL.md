---
name: core-interview
description: Interviews the user in short rounds to settle the open decisions a plan depends on, each with a recommended answer and its reason. Use when a request leaves choices open that would change what gets built.
disable-model-invocation: true
---

Settle the decisions that change what gets built, in short rounds. Finding facts is your job; making decisions is the user's.

When another skill sends you here, ask only about that skill's open decisions, then go back to that skill with the answers.

## Before the first round

1. Look first: files, git, configs. For a fact that takes digging, send a sub-agent with a fresh context, and meanwhile ask only questions that don't depend on it. Never ask the user for something you could look up.
2. If nothing is left to decide, reply with one line that says so, and stop there: no understanding list, no question, no file edits, no starting the work. When another skill sent you here, don't stop at that line: go back to that skill. Don't invent a question to fill a round.
3. If one missing fact blocks every other question (no code where code was expected), ask only that question this round.

## Choosing questions

- Ask only when a different answer would change the next step or the design.
- At most 3 questions a round, most consequential first: past that, users stop reading and answer "yes" to all.
- A question that depends on another open question waits for a later round.
- For a large request, end the first round with a short sketch of what would be built, and what would not, if the user accepts every recommendation. The user then knows what "yes" approves. The sketch only sums up the recommendations and `[Assume]` items already listed in this round; it adds no new decision.
- Anything else you would decide on the user's behalf becomes an assumption, marked `[Assume]`. An assumption is a decision the user may care about and that is cheap to change later. Not assumptions: a decision that depends on an open question (it waits for a later round), and a step any sound implementation takes anyway (leave it out).

## Writing a question

- **What you saw**: the fact or the user's words that raise it.
- **Options**: two to four, each with what it leads to.
- **Recommendation**: one option and why, tied to what the user said or what you found. With no basis, say so and ask it open; never dress a guess up as a recommendation.

When running something would settle a question better than opinion (a small benchmark, trying a library), recommend running it: what you'd run and which result picks which option. Run it only after the user agrees, as a throwaway outside the repo.

## Round format

Every round opens with your whole understanding as it stands, then asks:

```
**Understanding so far**
- <fact you found, or decision the user made>
- [Assume] <decision you made for the user>: <why it is safe to assume>

**Q1. <title>.** <what you saw>
- a. <option>: <what it leads to>
- b. <option>: <what it leads to>
➡️ a, because <reason>.
```

End with: "yes" accepts every recommendation and `[Assume]`, or answer by number ("Q1 b") and correct any `[Assume]`.

Write the whole round in the user's language, labels included: the template's English words are placeholders, not fixed text. Keep `[Assume]` as the one fixed marker so it stays easy to scan.

<example>
Request: "add rate limiting to our public API", in an Express repo.

**Understanding so far**

| | Item | Value |
|---|---|---|
| Found | Stack | Express 4; Redis already used for sessions (`src/session.ts`) |
| Found | Public routes | `/api/v1/*`, 14 routes, no limit today |
| [Assume] | When over the limit | HTTP 429 with `Retry-After`: the standard response, clients already handle it |

Request path today:

```
client ──▶ nginx ──▶ Express /api/v1/* ──▶ handlers
                          │
                          └──▶ Redis (sessions)
```

**Q1. Count requests per what?** Public routes accept both API keys and anonymous calls.

| Option | Leads to |
|---|---|
| a. API key, or IP when anonymous | fair per client; two kinds of counter |
| b. IP only | one counter; a whole office behind one NAT shares a limit |

➡️ a, because your docs sell per-key quotas.
</example>

<example>
Request: "simplify our signup, people drop off".

**Understanding so far**

Signup asks for nine fields on one screen, and `events/signup.json` shows most people who leave do so on that screen. Cutting fields pulls against sales, though: the CRM webhook (`hooks/crm.ts`) routes each new account to a rep by two of those fields, company size and role, so dropping them leaves leads nobody picks up. [Assume] Fields can move to after signup rather than disappear, since you asked to simplify signup, not to collect less.

**Q1. Where do company size and role go?**
- a. The first screen after signup: signup shrinks to email and password, but some people skip the follow-up and arrive unrouted.
- b. Stay in signup while the other five fields go: routing stays complete, and signup shrinks from nine fields to four.

➡️ No basis to recommend: it turns on what an unrouted lead costs sales, which only you know.
</example>

## After each round

Fold in the answers, drop questions that no longer apply, and ask what the answers opened up. Restate the whole understanding at the top of the next round, never a list of what changed. If the user changes an earlier answer, re-ask only what depended on it. If the user wants to stop, give the understanding with every open point as an `[Assume]` and wait for one confirmation.

## Done

When no open decision would change what gets built, give the understanding as a short list and wait for the user to confirm. Don't start building.
