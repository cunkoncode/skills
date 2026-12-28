---
name: design-coding-standard
description: Writes a project's coding standard, where each rule names the tool or the review that checks it. Use when a project starts or when its standard changes.
disable-model-invocation: true
---

# Coding standard

Write the rules that code in this project has to follow, in one file that the team and the agents work from and that a review is measured against.

- **Start from what goes wrong here:** what a defect costs in this project, and where it would come from. Those rules come first.
- **Keep only rules whose breaking you would stop a change for.** Leave out what every developer in this language does anyway, and what does not change how the code works, such as a limit on the length of a function. Leave out a limit on what the program may do in the future too, because the user decides that with each request.
- **Say in the file that the rules hold for the code that a change adds.** A change does not rewrite older code to meet them. It names in its summary what the older code breaks, and that is repaired in a change of its own. When the change would do damage without a repair, it makes that one repair and no more.
- **Let a tool check a rule when it can do so without stopping correct code.** Name the tool and its setting next to the rule, and say which ones are not on yet. Mark the rest as checked in review.
- **Leave to the user** what the project does not answer and what changes the code a lot. Write your proposal into the file and list those choices in the reply.

Suggest a line for `CLAUDE.md` that points to the file, if there is none. The line also says that the rules hold for the code that a change adds, and that older code is reported and not rewritten.

When the standard exists already, change only the rules that the user names, and the tool settings that enforce them. The other rules keep their numbers.
