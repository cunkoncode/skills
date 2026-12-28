---
name: design-architecture
description: Designs how a feature fits into the system, with the parts it touches, how data moves, who owns it and what the contracts are. Use when a change crosses more than one service, database or client.
disable-model-invocation: true
---

# Design the architecture of one feature

Design how this feature fits into the system, so that the user can correct it while that is still cheap.

- **Take the simplest design that meets the request.** Each new table, worker, queue, retry or endpoint needs a reason that comes from the request or from the system as it is. Leave out what might be useful later.
- **Check what an outside service really allows** in its documentation, because the design rests on it. Mark what you could not check.
- **Write out the contract** wherever another team or program depends on it, exactly enough that they can start without asking.
