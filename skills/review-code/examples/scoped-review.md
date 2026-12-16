# Example: reviewing one module

A shape, not a template. Names are placeholders.

Request: "Review the payment-event consumer against how `reference-service` does it."

```markdown
# Review: payment-event consumer (`orders-service`)

- **Scope:** `Messaging/PaymentConsumer.cs`, `Clients/PaymentClient.cs`, `Protos/payment.proto`, config key `payment_grpc`.
- **Standard:** how `reference-service` calls Payment, and Payment's own `.proto`.
- **Coverage:** out of scope: order persistence, authorization, deployment. Not covered: none. Unverified: whether Payment accepts calls without a user header.
- **Method:** static. The two `.proto` files were compared by reading.

## Verdict
The sync is very likely broken today, so payments are never attached to orders. There are four independent causes.

## Against the standard
| Point | reference-service | orders-service |
|---|---|---|
| Proto | identical to Payment's | field numbers differ from field 3 on |
| Caller identity | sends the system-user header | sends none |
| Address | its own config key | `payment_grpc` points at the Identity port |
| Upstream error | throws, becomes 503 | returns `null` |

## Findings
**H1. Proto field numbers drift.** From field 3 on, `amount` is read as `currency` and `status` cannot be parsed, so the "paid" condition never holds. `Protos/payment.proto:48` and Payment's `payment.proto`. Fix: copy Payment's file unchanged.

**H2 (inferred). No caller identity header.** Payment enforces a view permission, so it probably rejects the call. `PaymentClient.cs:67`, reference `PaymentSource:119`. A running Payment would confirm it.

**H3. Wrong address.** `appsettings.json` points `payment_grpc` at port 5501, which is the Identity service. Fix: use Payment's key and port.

**H4. Errors are swallowed and the offset committed.** The client returns `null`. The consumer logs "skipping" and commits, so the message is lost. `PaymentClient.cs:67-100`, `PaymentConsumer.cs:317`. Fix: throw, and commit only after success.

- M1: blocking calls `GetAwaiter().GetResult()` and `Thread.Sleep` in the consumer loop, `PaymentConsumer.cs:119,140`.
- L1: topic name hard-coded, whole payload logged at Info.

## Fix order
1. Proto, address and header (H1 to H3).
2. Error handling (H4).
3. Blocking calls (M1).
```
