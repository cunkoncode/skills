# Backend service

For a program that answers requests from other programs over a network, such as an HTTP or gRPC service or a message consumer. Read it with a language file (C#, Java, Go or another), and [base.md](base.md) first for how to read the tables.

## Code structure

**Kinds of code** to place in the file: entry points (request handlers, message consumers, scheduled jobs); input validation; business rules; data access; calls to outside systems; code shared between parts; start-up and wiring. Leave out the kinds the program does not have.

**Structures that suit this kind:**

- **A few plain modules, or the structure the framework proposes.** Often the best choice for a small service.
- **Grouped by feature.** Each feature has a folder with its handlers, rules and data access. Shared code is small and depends on no feature.
- **Layers.** Each layer depends on the one below it: for example API, application, domain, infrastructure.
- **Business logic that depends on nothing** (hexagonal, also called ports and adapters). The logic uses databases and outside systems through interfaces that it owns.
- **Separate read and write models** (CQRS), on top of one of the above.

How each language lays this out: in C# and Java, the framework's folders and the build modules are the parts. In Go, a package is a part, `cmd/` holds the entry points and `internal/` holds code that no other module imports. A Go program is not grouped as "all models, all controllers"; it is grouped by what the code is about.

**Needs that justify more structure:**

- Grouping by feature: there are many features, and they change separately.
- Interfaces between business logic and outside systems: there is real logic to test without a database or network, or an interface has two or more implementations now or in an agreed plan.
- Layers: more than one entry point (HTTP and a queue, for example) shares the same business rules.
- CQRS: reads need a different data model from writes, or have a very different load.

## Interfaces

| Decision | standard | strict | light | Ask |
|---|---|---|---|---|
| Interface contract | The contract of the API is a file in the repo (an OpenAPI or protocol buffers file), and a change to it is reviewed. Breaking changes need a new version. | CI fails when the code and the file differ | A file or the framework's generated description | if unclear |
| Shape of an error response | One shape for every error of the API, and the file names it. | same | same | if unclear |

## Errors

| Decision | standard | strict | light | Ask |
|---|---|---|---|---|
| Where an error is handled | One place at the edge turns errors into responses and logs them once. Code below it passes errors up. | same | same | no |
| Outside calls | Every call to another system has a timeout. A retry is made only for a call that is safe to repeat, with a limit and a growing delay. | same, and a circuit breaker where the file names one | A timeout | no |
| Messages and writes | A consumer can receive the same message twice without a wrong result (it is idempotent). The offset or acknowledgement is committed only after success. | same | same | no |

## Memory, resources and concurrency

| Decision | standard | strict | light | Ask |
|---|---|---|---|---|
| Shutdown | On `SIGTERM` the service stops taking new work and finishes what is running within a time limit. | same | not required | no |
| Request scope | Data of one request is not kept in shared state. | same | same | no |

## Security

| Decision | standard | strict | light | Ask |
|---|---|---|---|---|
| Identity | Taken from a verified token or a verified caller. Never from a header or field that the caller can write. | same | same | no |
| Permission | Checked for each action and for each resource, and the default is to deny. If the check cannot run, the request is denied. | same | same | no |
| Data of one customer | Every query that reads or writes scoped data is filtered by the caller's scope. | same, and a test proves it for each query | same as `standard` | no |
| Input | Validated once, at the edge, into a typed value. The business rules and the database constraints check again what they depend on. | same | validated at the edge | no |
| Queries | Parameters only. No query built from strings. | same | same | no |
| Public endpoints | A rate limit, an explicit list of allowed origins, and error messages that show no internal detail. | same | same | if unclear |
| Reference | OWASP ASVS (the level the file names) and the OWASP API Security Top 10 are the checklist for a review. | ASVS level 2 or higher | the Top 10 only | if unclear |

## Configuration

| Decision | standard | strict | light | Ask |
|---|---|---|---|---|
| Sources and secrets | Settings come from environment variables or a configuration service, secrets from a secret store. Neither is in the repo. | same | same | no |
| Missing values | A setting has one key. A missing required setting stops start-up with a clear message. A default never hides a missing value. | same | same | no |
| Database changes | Migrations are versioned files in the repo. The file says whether the service runs them at start-up or a separate step does. | same | same | always |

## Logging

| Decision | standard | strict | light | Ask |
|---|---|---|---|---|
| Format | Structured, one record per event, with a level and a request or correlation identifier. | same | Plain text with a level | no |
| Content | No secrets, tokens or personal data. An error is logged once, where it is handled. | same | same | no |
| Health | A liveness check and a readiness check. A system that the service can run without does not make it unready. | same | one health check | no |
| Metrics and traces | Request count, error count and latency per route. Traces across calls to other systems. | same | not required | if unclear |

## Required tools

| Decision | standard | strict | light | Ask |
|---|---|---|---|---|
| Language checks | Those of the language file. | same | same | no |
| Dependencies and images | The dependency scan of the language file, and a scan of the container image when the service ships as one. | same | same as `standard` | no |
| Secrets in the repo | A secret scanner runs in CI. | same | not required | no |

## Sources

Read for background, nothing copied: the OWASP Application Security Verification Standard and API Security Top 10; the twelve-factor app; Google's SRE book chapters on monitoring and on handling overload; the Microsoft REST API Guidelines; Domain-Driven Design and hexagonal architecture (Alistair Cockburn).
