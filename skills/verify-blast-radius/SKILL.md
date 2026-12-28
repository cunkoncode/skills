---
name: verify-blast-radius
description: Finds what a code change breaks or changes beyond the edited lines, and proves it by running the code before and after. Use before a risky change, or before merging one.
disable-model-invocation: true
---

# Blast radius

Find what this change breaks, or makes behave differently, outside the lines it edits. Tell the user whether it is safe to go ahead.

First search for everything that reads the changed part. When nothing in the project does, there is nothing to run: say so in two or three sentences and stop.

When something breaks, follow its result to everything that uses it, until nothing more changes. Code that the change does not touch can still give a wrong answer.

Prove the verdict. Run the project's own code before and after the change on the same data, including data that was saved before the change, and compare the results. Do this on a copy outside the project, and replace what reaches another system, such as mail. If the change is not written yet, make it in that copy.

## Reply

Answer in the user's language. Start with the verdict and its reason in one sentence. Then give what goes wrong, the worst first, with how you know it, and what to do about it. Say what you could not check. Leave out what you checked and found unchanged.
