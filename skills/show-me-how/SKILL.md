---
name: show-me-how
description: Explains how a piece of code works by tracing the real path through it, with file:line at each step. Use when the user asks how something works.
disable-model-invocation: true
---

**Reads:** the code the question points at, and what it calls.
**Writes:** nothing; the answer stays in chat.
**Done when:** the question asked is answered by a path the user can follow in the code, each step with `file:line`.
**Stops for the user when:** the question names nothing you can find, or fits two unrelated pieces of code.

Follow the code, then say what you found. The user wants to understand it, so give the path they could walk themselves. Write replies in the user's language.

## Steps

1. Find the entry point of what was asked: the route, command, handler, or function.
2. Read along the real path, one hop at a time, to where the question is answered. Skip branches that do not bear on it.
3. Answer in order: one sentence first with the direct answer, then the trace as numbered steps, each with `file:line` and what happens there.

## Size

Match the answer to the question. A detail question ("where is the timeout set?") gets a line or two with its `file:line`, not a tour of the module. A broad question ("how does checkout work?") gets the numbered path and, if it clarifies, a small diagram of the flow.

## Only what the code shows

Where the code does not say (deployment, infrastructure, runtime config set elsewhere, behaviour of an external service), say "the code does not show this" rather than guess. A guess in a trace reads as fact.

You may run the code to confirm a detail, such as a printed value or a branch taken. Say when you did, and leave nothing behind.

<example>
**Answer:** a login request is checked in `authenticate`, then a session is created.
1. `routes/auth.ts:18` the POST handler calls `authenticate(email, password)`.
2. `auth/service.ts:44` loads the user and compares the hash.
3. `auth/session.ts:12` writes the session and returns its id.
Where the session is stored in production is not in the code.
</example>
