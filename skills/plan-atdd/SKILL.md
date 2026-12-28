---
name: plan-atdd
description: Settles what "done" means for a feature or a change, as rules with real examples that can be tested. Use when the goal is known and has to be exact before it is designed, built or tested.
disable-model-invocation: true
---

# Write the rules with examples

Write the rules that must hold when the work is done, each with examples that use real values: who does what, with which data, and what they get. The user checks the rules first. Then someone who has not seen this chat writes the tests from them.

- **Keep the user's decisions apart from yours.** A rule is what the user said or what follows from it. Everything else that has to be settled, such as a number, an exception or who is exempt, is a question to the user with your recommendation. A guess written as a rule gets built without anyone having decided it.
- **Ask what a word means when it cannot be tested,** such as "fast", and do not make up a number for it.
- **Take one job at a time.** When the request holds several features that can be delivered separately, say how you would split it and ask only which comes first. The other questions and the rules come after that, for that one job.
