---
name: mock-prototype
description: Builds a small throwaway program that really runs, to answer a question before a decision, such as whether something works, how fast it is or how it behaves. Use when the user needs to try something for real before deciding.
disable-model-invocation: true
---

# Prototype

Answer a question by running code, before the user decides something. The answer must come from the run, not from what you already know. Write only the code that you need to get that answer.

If no run can answer the question, say so and ask the user what they are unsure about.

## Examples

| Question | What you run | What you answer |
|---|---|---|
| Can this library read our export files? | A script that reads a full-size export file | Yes, or the row and the error where it fails |
| How long does this query take on 1 million rows? | The query, several times, on a scratch database with 1 million rows | The median time and the range |
| What if two people book the same seat? | Two requests at the same time against a real database engine | Who gets the seat, and what the other person receives |

## How to run it

- To check the project's own code, call it. If you rewrite it, you only test your copy.
- Trust a time only when the code really processed the data without errors, and a second run gives about the same time.

## Reply

Reply with the answer, the command you ran, its output and what you did not try.
