---
name: design-architecture
description: Designs how a feature fits into the system, with the components it touches, how data moves, who owns it and what the contracts are. Use when a change crosses more than one service, database or client.
disable-model-invocation: true
---

# Design the architecture of one feature

Show the user what the feature touches in the system, so that they can correct the design while it is still cheap to change. A component is a part that runs or stores data on its own, such as a client, service, worker, database, queue or external service; modules and functions are out of scope.

Write in the user's language, headings included.

## Design

Write only about what the feature adds or changes. When it stays inside one component, a few sentences are enough: the contract that changes, who is affected, and the trust boundary if one is added or changed. Otherwise use the parts below.

Mark what you cannot confirm by reading, such as whether an external service supports an operation, as unverified, and say what experiment would settle it.

Prefer the simplest design the current components can support. Adding infrastructure and breaking existing callers are the user's decisions: say what needs it, and ask. When another design is about as good, name it in one sentence with the reason you did not take it.

| Part | Write |
|---|---|
| Data flow | Each request or event from where it enters to where its data ends up, and the way back. For a step that changes another component: what happens when the call fails, times out or runs twice. |
| State | For each piece of stored data the feature creates or changes, the one component that writes it. For a copy or cache: the original and how old it may be. When two writers could change one record at once, first try separate records; if that is not possible, name what keeps it correct (a unique constraint, a transaction, a version check). |
| Trust boundaries | Each point where data moves from a less trusted side to a more trusted one, including a call between your services when the receiver cannot tell who sent it, and data sent out to an external service. For each: what crosses, how the receiver knows the sender, what it checks (including whether this caller may act on this record), and whether the feature adds, changes or keeps it. |
| Contracts | For each arrow the feature adds or changes. API, message or event: who may call, input and output fields with types, every error, what a repeated call does. Stored data: fields, types, constraints, which fields are personal or secret. Whether existing callers and data keep working, and the order of changes so that old and new versions can run side by side. |

## Check the design

Follow each thing the feature must do through the diagram and the contracts: each step has a component that does it, each piece of data has an owner, each outcome can be returned, refusals included. Fix the design where it fails. Name what forces something, such as retries or separation between customers. If the request cannot be met as written, or leaves a case open, tell the user and let them decide.

## Reply

Put the whole design in the reply. Draw diagrams as text, number the arrows, and use the numbers in the data flow and the trust boundaries. Leave out a part with nothing in it. Do not list how you checked the design; name only what you could not confirm and what is still open.

### Example

```
browser ──1──▶ api ──2──▶ orders db
                └───3──▶ payment provider (external)
```

**Data flow**
1. The customer sends a coupon code for their cart; the api returns the discount.
2. The api records the redemption. A second attempt fails on the unique constraint.
3. At payment, the api sends the discounted total. A failed payment removes the redemption.

**State:** redemptions are owned by the api, stored in the orders db (new table).

**Trust boundaries**

| Arrow | Crossing | Sender known by | Receiver checks | Feature |
|---|---|---|---|---|
| 1 | code, cart id | session cookie | signed in, cart is this customer's | adds an endpoint |
| 3 | total out, result in | API key over TLS | result matches the order | changes the total |

**Contracts**

```
POST /redemptions        signed-in customer, own cart only
  in   {cart_id: uuid, code: string}
  200  {discount_cents: int}
  404  unknown code or not your cart
  409  already used
redemptions(user_id uuid, code text, redeemed_at timestamptz)  unique (user_id, code)
```

Existing callers keep working: the endpoint and the table are new.

**Forced by the request:** "a code works once per customer" needs the unique constraint, because a check in code lets two parallel requests both pass.
