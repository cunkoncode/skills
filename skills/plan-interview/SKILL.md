---
name: plan-interview
description: Settles the open decisions behind a request by asking the user, each question with a recommended answer. Use when a request is vague or leaves choices open.
disable-model-invocation: true
---

# Settle the open decisions

Ask the user the decisions that change what gets built, and make the small ones yourself where the user can see them. Finding facts is your job. Making decisions is the user's.

## Look first

Read the files, the git history, the configuration and the documents, so that you do not ask for something you could look up. When a fact takes long to find, send a subagent for it, and meanwhile ask what does not depend on it.

## Sort what is open

| The decision | What to do |
|---|---|
| Hard to change later, or nothing supports a recommendation | Ask it |
| Cheap to change later, and there is a good default | Decide it and list it in one line, so that the user can object |
| Depends on another answer | Keep it for the next round |
| Every sensible way to build it does the same | Leave it out |

If nothing is left to ask, say so, list what you decided, and finish.

## Ask

- Ask everything that can be answered now in one round. Start with the decision that has the largest effect.
- Put one decision in each question. When the user could agree with one half and not with the other, it is two questions.
- Say what you saw that raises the question, what each option leads to, and which one you recommend with the reason. When nothing supports a recommendation, say that instead of guessing.
- When running something would answer the question better than an opinion, offer to run it and say which result leads to which option.

## Example

Request: "add rate limiting to our public API", in an Express repository.

> **What I found**
> - 14 public routes under `/api/v1/`, with no limit today.
> - Redis already runs for the sessions (`src/session.ts`).
>
> **I will do this unless you object**
> - A client over the limit gets `429` with `Retry-After`, which clients already understand.
> - The counters live in Redis, so that all servers share them.
>
> **Q1. Count requests per what?** The routes accept both API keys and anonymous calls.
> - a. Per API key, and per address when there is no key: fair for each client, two kinds of counter.
> - b. Per address only: one counter, but a whole office behind one address shares a limit.
>
> I recommend a, because your documents sell a quota for each key.
>
> **Q2. How many requests are allowed?** Nothing in the repository or the documents gives a number, so I have no basis to recommend one.
>
> "ok" accepts what I will do and every recommendation. Q2 needs a number.

## After each round

Take in the answers, then ask what they opened up. Show the decisions so far as a short list. When the user changes an earlier answer, ask again only what depended on it.

Finish when everything still open is cheap to change, or when the user wants to stop. End with the list of decisions, and mark the ones that you made.
