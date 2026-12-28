---
name: show-me-cause
description: Finds where a bug really comes from and proves it, without fixing it. Use when something fails, returns the wrong result or behaves differently from what is expected, and the reason is not known.
disable-model-invocation: true
---

# Find the cause of a bug

Find why it happens and prove it by running the system. Leave the fix to the user, and write to them in their language.

- Make the bug happen the way the user described it, through the same door they use, such as the real request and not the function behind it. When it happens on a deployed system, look there first, without changing anything on it. Start your own copy on a free port with its own data, because other programs run on this machine.
- The cause must explain every detail of the report. When it happens in one place and not in another, list everything that can differ between the two, with every field of what each one sends, and try each. A fault in the code that leaves a detail unexplained is another bug: report it apart, and keep looking.
- Change only the cause in a copy, and show that the bug goes away.
- When you cannot make it happen or cannot reach the system, say that first. Then say what you need to find out, and how the user gets it.
