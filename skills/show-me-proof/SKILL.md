---
name: show-me-proof
description: Runs the real system to show whether something works, with the commands and their output. Use after a feature or a fix, or whenever a claim needs proof and not an explanation.
disable-model-invocation: true
---

# Prove it by running

Run the real, built system for each thing that should work, show what it really printed, and say whether it works. Reading the code or passing unit tests does not prove that the system works.

## What to do

1. **List what has to be proven.** Take it from the request, the rules or the bug, in the user's words, and list all of it before you run anything. Start with what would hurt most if it were broken. Do not leave out the ones that are hard to run.
2. **Run the system the way a user would,** and run each one on its own. When other sessions share this machine, use a free port and your own test data.
3. **Copy the command and its output** from the run, trimmed to the lines that matter.
4. **Give a verdict for each one.**

| Verdict | When |
|---|---|
| Works | The output shows the result that was asked for |
| Fails | It shows anything else. Something that works only in part fails, and you say which part |
| Not run | A service, a credential or hardware is missing, or you only read the code. Say what is needed to run it |

## Examples

| What has to be proven | What you run | What you answer |
|---|---|---|
| An expired token gets `401` | `curl` on `/me` with an expired token | Fails: `200` came back. Show the command and the output |
| The import skips duplicate rows | The real import command on a file with duplicates | Works: 3 rows in the file, 2 in the list afterwards |
| The alarm reaches the phone | Nothing, there is no test phone | Not run: needs a registered phone. The message does leave the server, which is not the same |

## Reply

Start with the failures. Say what you ran it on: the version, and whether it was this machine, a test system or the deployed one, and what differs there from the real one. Then give each verdict with its command and output. End with what was not run.
