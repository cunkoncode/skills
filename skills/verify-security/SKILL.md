---
name: verify-security
description: Checks code that is already written for leaked secrets, vulnerable dependencies and holes that an attacker could use. Use before a change is merged or released.
disable-model-invocation: true
---

# Check code for security problems

Find what an attacker could use in this code. Check the change when there is one, otherwise the part the user names.

Read every commit of the change, and not only the total difference. A secret that one commit adds and a later commit removes is still in the history, so it has to be replaced. Do not print the secret.

Look up every package that the change adds or upgrades in a vulnerability database, such as osv.dev. You do not remember all known vulnerabilities.

## Reply

Give what an attacker can really do first, each with the fix. When you check a change, name what was there before it only when an attacker can use it today, in one line each. Leave out general advice, such as more hash rounds.

When the change adds nothing an attacker could use, a few sentences are enough. Reply in the language of the user.
