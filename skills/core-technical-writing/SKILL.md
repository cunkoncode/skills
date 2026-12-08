---
name: core-technical-writing
description: Writes, rewrites and reviews technical text for a defined reader, such as READMEs, tutorials, how-to guides, references, design documents, error messages, code samples, merge request descriptions and commit messages. Use when the user asks to write, edit or review documentation or other technical text.
disable-model-invocation: true
---

# Technical writing

Write so that the reader understands the text on the first read. Give them what they need for their task and do not already know.

## Workflow

Copy this checklist and check off each step. For a short text, such as a commit message, do every step but do not show the checklist.

```
- [ ] 1. Read core-unslop-writing, then define the reader and their goal
- [ ] 2. Collect the facts
- [ ] 3. Choose the type and outline
- [ ] 4. Draft
- [ ] 5. Apply core-unslop-writing to the draft
- [ ] 6. Check
- [ ] 7. Deliver
```

### 1. Read core-unslop-writing, then define the reader and their goal

Read `../core-unslop-writing/SKILL.md`, in the folder beside this skill's folder, before you draft anything. You apply it in step 5.

Answer these questions before you write:

- Who reads the text, and how close are they to this subject? A new team member and the author of the code have the same role but different knowledge.
- Why are they reading it?
- What do they already know?
- What must they know or be able to do after reading it?

If you cannot tell, and the answer would change the text, ask the user. Write in the reader's language.

You have read the code and heard the conversation, and the reader has not. Explain the terms, steps and reasons that they cannot be expected to know.

### 2. Collect the facts

- Take every fact, name, command, number and reason from the code or another source. Never invent one. If you cannot find it, ask the user or report it as missing.
- If the code disagrees with the intended behavior, tell the user. Do not document a bug as a feature.
- Read the project's style guide, glossary, templates and neighboring documents, if it has them. Their terms and conventions override the rules below.
- If the text states a count or shows a file tree, check it against the current code and give the command that produces it.

### 3. Choose the type and outline

Give a document one type. If you need two, split the document and link the parts.

- **Tutorial.** The reader learns by doing. Say what they will build. Every step has a visible result, and you say what they should see. Keep explanation to a sentence and a link.
- **How-to guide.** The reader wants to reach a goal. Assume they are competent. Give the actions and the choices they must make. Name the guide after the task.
- **Reference.** The reader looks up facts. Only describe. Be complete, and follow the structure of the thing you describe.
- **Explanation.** The reader wants to understand why. Cover design decisions, constraints, history and alternatives. Opinions and recommendations belong here. A design document is an explanation.

Some texts have their own shape:

- **README.** Say what the project does and who it is for, give the shortest way to a first working result, and link to the rest.
- **Merge request description.** Say what changed, why, how you checked it and where the reviewer should look closely. Keep it short, and link logs and large tables instead of pasting them.
- **Commit message.** Write a short subject in the imperative, then a body that says why. The project's commit convention comes first.

Then list your points in the order the reader needs them.

Read a reference file when it applies:

- If the text needs several sections or pages, or you are reorganizing a document, read [long-documents.md](long-documents.md).
- If you write or review an error message, read [error-messages.md](error-messages.md).
- If the text contains sample code, read [code-samples.md](code-samples.md).
- If the text has a diagram, screenshot or other image, uses color or position to carry meaning, or is about disability or accessibility, read [images-and-accessibility.md](images-and-accessibility.md).

### 4. Draft

Follow the [writing rules](#writing-rules).

### 5. Apply core-unslop-writing to the draft

Apply core-unslop-writing, which you read in step 1, to your draft. Do this for every text, however short. Its instructions about what to return do not apply here, so continue with step 6.

### 6. Check

Reread the text as the reader from step 1, who has nothing but the text. Fix problems of content and order before problems in sentences.

- Can the reader reach their goal with this text alone?
- Does the opening tell them what they most need to know?
- Does every fact still match its source after your edits?
- Do the links and paths exist?
- Do the commands work? Run the ones you can. Do not run a command that deletes data or changes a shared or production system unless the user approves it.

Apply step 5 again to any passage you rewrite here.

### 7. Deliver

Put the text where the user asked, or return it in chat. If you save a draft to a file that the user did not ask for, put it under `.cunk/`. Do not commit, push, post or comment on an outside system without the user's approval.

Name the commands you did not run, the facts you could not confirm and the assumptions you made about the reader. Keep these notes outside the text.

## Reviewing a text

When the user asks for a review, do steps 1 to 3 and then report findings without editing the text. Check it against the writing rules, any reference file that applies and `../core-unslop-writing/SKILL.md`. Check its facts and commands as in step 6, and apply core-unslop-writing to the replacements you propose.

List problems of content and order first. For each finding, quote the text, say what the reader would misunderstand or be unable to do, and give a replacement.

When the user asks for a rewrite, keep the meaning and every fact. Tell the user about any claim that you removed or that looks wrong.

## Writing rules

When a rule makes a sentence worse, fix the sentence another way or leave it as it is.

### Content

- Start with the answer, decision or result. Some readers stop after the first paragraph.
- Open a document by saying what it covers, who it is for and what the reader needs first. Say what it does not cover only if the reader would expect it to.
- Cut what does not help the reader reach their goal, even if it is true.
- Explain a new thing by comparing it with something the reader already knows.
- Be specific. Replace "schema changes can cause issues" with "renaming a column fails the build". Replace "much faster" with the measured number from a source.
- When you tell the reader something, also say why it matters to them and what to do with it.

### Words

- Use common words. Many readers read in their second language.
- Cut every word that does no work.
- Write the real symbol, file, flag or command name, not a synonym or a description of it.
- Define an unfamiliar term where you first use it, or link to a definition. If there are many, add a glossary. Do not invent jargon.
- Call each thing by one name everywhere, and give each word one meaning. A reader takes a second name to mean a second thing.
- Spell out an acronym at first use and put the short form in parentheses. Introduce an acronym only if you use it many times.
- Make every "it", "they" and "this" point at one obvious noun. If another noun comes in between, repeat the noun, as in "this token".
- Avoid idioms, slang and cultural references. Readers and translation tools take them literally.

### Sentences

- Address the reader as "you", in the present tense.
- Say who does what. Use the passive only when the actor is unknown or does not matter.
- Use a specific verb. Replace "An error occurs when you divide by zero" with "Dividing by zero raises an error".
- Put one idea in a sentence, and one instruction in a step. Mix short and longer sentences.
- Turn a long series of steps or choices inside a sentence into a list.
- Write instructions as commands. Put the condition before the instruction, as in "If the port is busy, pass `--port`." Put the common case first.
- Put a warning before the step it applies to.
- Keep "only" and "not" next to the word they change.
- State things positively. Avoid double negatives and exceptions to exceptions.
- Do not write "please", "simply", "easy" or "quickly" in a procedure.
- Do not announce what you are about to say.

### Paragraphs

- Make the first sentence state the point of the paragraph.
- Keep one topic in a paragraph. Move or delete sentences about anything else.
- Split a paragraph that has become a block of text. Join a run of one-sentence paragraphs or turn it into a list.

### Lists and tables

- Use a numbered list when the order matters, and bullets otherwise.
- Introduce each list and table with a complete sentence that says what it contains.
- Make list items parallel in grammar, kind, capitalization and punctuation.
- Start each numbered step with a verb in the imperative.
- Use a table to compare several items on the same points. Label every column, keep one kind of data in a column and keep cells short.

### Headings, links and formatting

- Make a heading name the reader's task or the point of the section, in sentence case. "Create the site" is better than "The `init` command" for a reader who does not know the command.
- Use one top-level heading and do not skip levels.
- Write link text that says where the link goes, not "here" or "learn more".
- Put code, paths and commands in code font, and names of buttons and menus in bold.

### English text only

- Keep "a", "the" and "that" where they show how the sentence is built.
- Use "that" for a clause the sentence needs. Use ", which" for extra information.
- Break up strings of nouns.
- Start with the real subject instead of "There is" or "There are".
- Use the serial comma. Say which words "and" or "or" joins if it can be read two ways.
- Write "for example", "that is" and the rest of the list instead of "e.g.", "i.e." and "etc.". Do not write "(s)" or join words with a slash.
- Prefer a plain verb to an "-ing" form.
