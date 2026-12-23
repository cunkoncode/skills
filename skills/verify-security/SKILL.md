---
name: verify-security
description: Checks code that is already written for leaked secrets, vulnerable dependencies and holes an attacker could use. Use before a change is merged or released.
disable-model-invocation: true
---

# Check code for security problems

Find what an attacker could use in this code, and show how sure you are of each finding. Check the change when there is one, otherwise the part the user names.

## What to check

| Where | What to look for |
|---|---|
| Secrets | Keys, passwords and tokens in the code, the configuration, the logs and the commits of this change |
| Dependencies | Known vulnerabilities in what the change adds or upgrades, including what those packages bring with them |
| Input from outside | Input that reaches a query, a command, a file path, a template or a web address without being checked |
| Permissions | Each new way in: who may call it, and whether it checks that this caller may use this record |
| Configuration | Open ports, containers that run as root, encryption or certificate checks turned off, default passwords |

Use the scanners the project already has, then the ones that come with its language or package manager. When a check has no tool here, read the code for it and say that no tool ran. Suggest a missing tool and let the user decide whether to install it.

## Sort each finding

Follow the code from the input to the dangerous place, and put the finding in one of three groups:

| Group | When |
|---|---|
| Confirmed | You can say step by step how an attacker gets there |
| Suspected | It looks reachable, but something here cannot settle it. Say what would |
| Dropped | An attacker cannot get there. Give the reason in one line, so that the user can disagree |

Do not print a secret that you found. Name the file, the line and its kind. A secret that was committed has to be replaced, because deleting the line leaves it in the history.

## Examples

| What you find | What you report |
|---|---|
| `GET /backups/{id}` returns any backup | Confirmed, high. Any signed-in user can download the backup of another customer. Check the owner in `backups.py:48` |
| The upload path comes from a header that a proxy may overwrite | Suspected. The proxy configuration is not in this repository |
| The scanner marks a YAML package | Dropped. It only reads the project's own files |
| A token in `deploy/values.yaml:12` | Confirmed, high. Replace the token first, then read it from the secret store |

## Reply

Give the confirmed findings, the worst first, each with what an attacker can do and the fix. Then the suspected ones, then the dropped ones. Separate what this change adds from what was there before. End with the tools that ran and what was not checked.
