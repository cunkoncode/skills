# Example: reviewing a whole project

A shape, not a template. Names and numbers are placeholders. `[…]` marks shortened parts.

Request: "Review `orders-service` against `reference-service` and its ADRs. Include readability and dirty code."

```markdown
# Review `orders-service` against `reference-service`

- **Standard:** `reference-service` code, ADRs 1-21, coding guide. Skipped: ADRs about alerting, which this service does not have.
- **Scope:** the whole repository, read statically. Not built or run. No tests exist.
- **Coverage:** read end to end: authorization, the Payment client and consumer, persistence writers, deploy files. Not covered: the reporting module and the CSV exporters. Unverified: anything that needs a running Identity or Payment.
- **Out of scope (agreed):** shared libraries that the build copies from the reference repo.

## Verdict
Partial review. The core order flow is well built, with idempotent writes, parameterised SQL and a dead-letter queue. **It should not go to a multi-tenant environment yet:**
1. Authorization fails open when Identity is down, and nothing filters data by tenant.
2. The admin gRPC port and the datastore are reachable from outside the cluster.
3. The payment sync disagrees with Payment's contract, so it most likely does nothing.

The code has several 200-line methods, copy-pasted batch writers, about 2,000 lines of unused wrappers and no tests. The reporting module was not read.

## Findings
### Critical
| # | Problem | Where | Reference does |
|---|---|---|---|
| C1 | **Fail-open authorization.** When the Identity call throws, every `:view` permission is allowed and the permitted-domain list becomes "all". | `Infrastructure/AuthClient.cs:58-62, 104-107` | throws an upstream-unavailable error, which becomes 503 |
| C2 | **Forgeable identity.** The service trusts a user-id header, allows CORS from any origin and exposes a NodePort, so any web page can call it as the admin id. | `Program.cs:46`, `deploy/service.yaml` | CORS only at the gateway, service not exposed |
[… C3 unauthenticated gRPC admin port]
### High
[… contract drift in the payment client, writes reported durable too early, upsert on create]
### Medium
[… cache outlives revocation, leader election without fencing, health checks that take the API down, secrets in manifests]
### Low
[…]

## Readability and dirty code
- 43 methods above 60 lines, counted with a line-range scan, migrations excluded. Worst: `DbContext.OnModelCreating` at 331 lines, and two `UpsertBatch` methods of about 250 and 190 lines with the same skeleton.
- Duplication: the same leader loop in three workers. Two code paths create a customer, with different validation.
- Dead code: about 50 public wrapper methods of the external client are never called, searched by name across the repo. Only 12 are unreferenced even inside their class.
- Structure: the application layer references an infrastructure class, against ADR 1.

## Worth keeping
Token-based Redis lock with Lua release, parameterised SQL, dead-letter queue with diagnostic headers.

## Fix order
1. Close the exposure and fail closed (C1 to C3).
2. Tenant model and filters.
3. Payment client contract.
4. Durable writes.
5. Remove dead wrappers and duplicate loops.
6. Tests for the pure functions.
```
