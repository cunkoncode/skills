# Conventions

Every rule applies to all code under `src/`.

| Id | Rule |
|---|---|
| R01 | The folder decides the layer: `Api`, `Application`, `Domain`, `Infrastructure`. |
| R02 | `Domain` uses no other layer. `Application` uses only `Domain`. `Infrastructure` implements interfaces of `Application`. |
| R03 | Routes are only in `Api`, and an endpoint only translates between HTTP and a handler. |
| R04 | Every route except `/health` calls `RequireMember()` or `RequireDesk()`. |
| R05 | SQL takes values only through parameters. |
| R06 | Every asynchronous method takes a `CancellationToken` and passes it on. |
| R07 | Do not block on a task with `.Result` or `.Wait()`. |
| R08 | Money is `decimal`. |
| R09 | Times are UTC and come from `IClock`. |
| R10 | A handler returns `Outcome`. It does not throw for a case the member can cause. |
| R11 | A call to another service has a time limit. |
