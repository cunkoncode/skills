---
name: show-me-proof
description: Runs the real system to show whether something works, with the commands and their output. Use after a feature or a fix, or whenever a claim needs proof and not an explanation.
disable-model-invocation: true
---

# Prove it by running

Run the real system the way a user would, once for each thing that should work, and show what it printed. Write to the user in their language.

- Do not change the code. When something fails, that is the answer: say it first, and leave the fix to the user.
- Start your own copy on a free port with its own data, because other programs run on this machine. Ask before you change anything on a system that other people use.
- When something stood in for the real thing, say what that leaves unproven.
