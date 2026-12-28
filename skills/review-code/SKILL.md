---
name: review-code
description: Reviews code against a standard and says what to fix first, with an interactive HTML map for a module or a whole project. Use to review or audit a diff, a feature, a module or a project.
disable-model-invocation: true
---

# Review code

Find where the code breaks its standard, has a bug or has a security hole, and tell the user what to fix first. Reply in the user's language.

When the request names neither a part nor the whole of a large project, ask which one before you read the code.

## The standard

- Use the standard the user names. Otherwise use the project's own documents and conventions, and say which.
- Report only broken rules of that standard, bugs, security holes and code that nothing needs. Do not add limits of your own, such as a maximum file length.
- Judge code that the standard marks as older only by the rules that still apply to it. Bugs and security holes count everywhere.
- When the code refers to something that is not in the repository, look at the build files and the neighbouring repositories before you call it missing.

## The review

- For C#, Go or C, first run `python3 ${CLAUDE_SKILL_DIR}/scripts/code-check <repo>`. It lists sizes, dependencies, unused code and linter warnings.
- Prove each serious finding by running the code on a copy or by reading every caller.
- Name each rule and finding by what it says, because the user does not know the ids.

For a diff or a small part, the reply is the whole review. For a module or a whole project, or when the user asks for HTML, also build the [HTML map](reference/visual-map.md), and keep the reply to the verdict, the worst findings and what you did not read.
