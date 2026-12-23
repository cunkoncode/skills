---
name: plan-split
description: Cuts work that is too large for one session into cards, each of which a separate session can finish on its own. Use when a job will take several sessions, or when several sessions will work on it at the same time.
disable-model-invocation: true
---

# Split work into cards

Cut the work into cards. The session that picks up a card has not seen this chat and cannot ask the other sessions, so the card must hold everything it needs.

## What a card holds

| Part | What to write |
|---|---|
| Result | What works when the card is done, as someone using the system would see it |
| How to check | The command, request or action that shows it works, and what comes back |
| Decided | The decisions from this chat that the card depends on, each with its reason |
| Touches | The parts of the code it changes, and which of them another card changes too |
| Waits for | The cards that must be finished first, or none |

## How to cut

- Cut by result, through every layer the result needs. "The user can add a device" is a card. "The database part" is not, because nothing works when it is done.
- Cards that run at the same time should rarely change the same files. A shared file with small additions, such as a list of routes, is fine when both cards name it. When two cards rewrite the same code, make one wait for the other.
- A card is small enough when one check shows that it is done.
- Put what several cards need, such as a shared type, in a card of its own that comes first.
- Put the card most likely to change the plan early.
- When something is not known yet, write a card that finds it out. Do not write the cards that depend on the answer; name them in one line.

## Example

"Add device backup", split into cards:

| Card | Result | Waits for |
|---|---|---|
| 1 | One device can be backed up by command, and the file can be opened | none |
| 2 | Known: how long a backup of the largest device takes | 1 |
| 3 | The user sees the list of backups and downloads one | 1 |
| 4 | Backups run every night | 1, and 2 says whether they can run one after another |

Later, after card 2: how long backups are kept.

## Where the cards go

Show the list first and let the user change it. Then put the cards where the project tracks its work. When it has no such place, write one file and suggest where. The cards are the only thing to write. Each has a status, so that a new session sees what is free.
