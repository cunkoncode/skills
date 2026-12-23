---
name: flow-document
description: Writes a document and then removes what makes it read as AI-written. Use for a README, a guide, a design document or a merge request description that other people will read.
disable-model-invocation: true
---

# Write a document people will read

Run the two steps in order. Each step names a skill. Read `${CLAUDE_SKILL_DIR}/../<name>/SKILL.md` and follow it for that step.

1. **Write the text** with write-document. When the user already has a text, start at step 2.
2. **Clean the text** with write-unslop.

Then compare the text before and after step 2. Every fact, number, name and command must still be there and mean the same.

Deliver only the final text, in the place the user asked for. Write the text in its readers' language, and your own words to the user in theirs.
