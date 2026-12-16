# Review areas

Pick the areas that match the lens, in the order listed. Answer each bullet from the code. Do not paste the list into the report.

## Security

- Who can reach this code over the network, ports or gateway? Is that intended?
- Is identity verified, or trusted from a header or parameter? What stops a direct caller from forging it?
- Is authorization checked per action and per resource, not only "has the permission somewhere"?
- When the authorization dependency fails, does the code deny or allow?
- Does input reach queries, shell, file paths, templates, exports or logs?
- Are there secrets in the repo, config defaults or manifests? Permissive CORS? Verbose error messages?

## Correctness and contracts

- Do proto, schema and DTO field numbers, names and types match the owner's current definition? Open the owner's file if you can.
- Do config keys, addresses and ports point where the code claims?
- Do return values hide failure, such as `null`, `true` or an empty list on error?
- Check upsert against insert, idempotency, ordering assumptions, time zones and rounding.

## Reliability

- Are errors swallowed, retried or surfaced? Does a failure reach the retry or dead-letter path?
- Is the offset or ack committed only after success?
- Check locks, leader election, shared state and blocking on async code.
- What happens to background work on restart, with duplicate runners or during a dependency outage?
- Does a write report success before it is durable, as with buffers or async inserts?

## Data

- Is every read and write of tenant or scoped data filtered by the caller's scope?
- Are migrations consistent and safe on an existing database? Do they run automatically?
- Is the schema created in more than one place? Check retention and indexes on queried columns.

## Config and deployment

- Is there one key per setting? Does a default hide a missing value?
- Check published ports and volumes, probes, resources, image tags and running as root.
- Can a health check on an optional system take the service down?

## Readability and dirty code

- **Size.** Very long files and methods, and deep nesting. Use the standard's limits if it has them.
- **Duplication.** The same method in sibling classes, the same loop in several workers, two code paths for one job, two sources for one value.
- **Dead code.** Unused public methods, unreferenced types, registrations without callers.
- **Structure and naming.** Layers pointing the wrong way, grab-bag helpers, folder and namespace mismatch, constants mixed with literals.

## Tests and observability

- Is there a test project? Which high-risk pure functions are cheapest to cover first?
- Check log level and volume per event, whole payloads in logs, and trace context.

## Traps

- Before you claim "missing await" or "never called", open the callee and search for usages.
- Before you claim dead code, check DI registration, reflection, serialization attributes, extension methods, generated code and callers outside the scope.
- Different is not wrong. Report a difference only if it carries risk or cost, or breaks a written rule of the standard.
