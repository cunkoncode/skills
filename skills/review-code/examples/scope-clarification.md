# Example: asking for the scope

Request: "Review the code of this service for me." The repo is large, and the request names no scope or standard.

1. Glance at the top-level layout only: `Api/ Application/ Core/ Infrastructure/ deploy/ docs/`, plus a sibling `reference-service/`.
2. Ask once, with real options and the recommendation first:

```
AskUserQuestion
 1. "Which part should I review?"
    - Whole service (Recommended): all layers plus deploy files
    - One module: pick a folder, for example Infrastructure/Messaging
    - A change: a branch, a PR or the uncommitted diff
 2. "What should I compare it against?"
    - ../reference-service and docs/ (Recommended): found next to this repo
    - This repo's own conventions
    - General best practice only
 3. "Which concerns matter most?"
    - All, in risk order (Recommended)
    - Security and authorization only
    - Readability and dirty code only
```

3. Restate the agreed scope in one line and start: "Reviewing the whole service against reference-service, all concerns, static only."

When nobody can answer, the same questions open the report:

```
Open questions (no one to ask, my assumption in brackets)
- Which part? [whole service, reporting module not covered]
- Against what? [../reference-service and docs/, found next to the repo]
```
