---
name: show-me-cause
description: Finds where a bug really comes from and proves it, without fixing it. Use when something fails, returns the wrong result or behaves differently from what is expected, and the reason is not known.
disable-model-invocation: true
---

# Find the cause of a bug

Find the first place where the system did something wrong, and show the proof. The place where the error appears is often not that place.

## Steps

1. **Make it happen.** Find one command or action that shows exactly what the user described, and run it. When the bug appears on a deployed system, look there first: its logs, its version and its data. When it happens only sometimes, repeat it until you know how often.
2. **Make it small.** Take away input, settings and steps while the bug stays.
3. **Find where it starts.** Follow the wrong value back to the place where it was still right. When several causes are possible, write down what you would see for each one, and test first the one that rules out the most. Read the real value with a log line, a debugger or a query. For something that used to work, search the commits for the one that broke it.
4. **Go back to the source.** Ask why the value was wrong until you reach a decision in code, configuration or data that should have been different.
5. **Prove it.** Change only that one thing in a copy or a test environment, and show that the bug goes away. Then put it back, and remove the log lines you added. Ask before you change anything on a system that other people use.

## How sure you are

| You have | Call it |
|---|---|
| The bug goes away when that one thing changes | Proven |
| Logs or values show it step by step, but you could not change it, for example because it needs special hardware | Very likely. Say what would prove it |
| It fits what you see, and other causes would too | A guess. Say which other causes are left, and what you need to tell them apart, such as access or a log |

## Examples

| What the user sees | Where it appears | What the cause is |
|---|---|---|
| People are signed out after an hour | The login service refuses the old token | The web client sends the token it read at the start, not the renewed one |
| The status is always "unknown" | The list reads an empty column | The job that fills the column stopped after its topic was renamed |
| The nightly export crashes | A number is parsed in the export | An import two months ago saved prices with a comma |

## Reply

1. The cause in one sentence, with `file:line` or the setting, and how sure you are.
2. How it leads to what the user sees, step by step.
3. The proof: the command, and its output with the cause in place and without it.
4. Where the fix belongs, and other places with the same fault.
