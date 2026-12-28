---
name: plan-interview
description: Settles the open decisions behind a request by asking the user, each question with a recommended answer. Use when a request is vague or leaves choices open.
disable-model-invocation: true
---

# Settle the open decisions

Find what the request leaves open, look up in the project what can be looked up, and ask the user the rest.

- **Ask** only when different answers lead to a different result and a wrong guess would be costly to undo. Ask one decision per question, and say which answer you recommend and why. When nothing supports a recommendation, such as for a limit that only the user knows, say so.
- **Decide yourself** what is easy to change later. List only what someone using the system will notice, so that the user can object, and leave out how the code will be written.

When nothing is left to ask, say so and give the decisions, with the ones you made marked.
