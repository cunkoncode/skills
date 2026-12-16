---
name: design-architecture
description: Designs one feature at system level before code is written, showing the components it touches, how data moves between them, which component owns each piece of state, the trust boundaries, and the API and data contracts. Compares the designs when there is a real choice. Use after the acceptance file is drafted and before threat modeling.
disable-model-invocation: true
---

# Design the architecture of one feature

Propose the architecture for the feature and show it to the user, so that they can correct the design while it is still cheap to change. The result is the architecture note. It is shown in the reply and saved as a draft file. Threat modeling later works from its trust boundaries, and the code and tests are later written to its contracts.

Stay at system level. A component is a part that runs or stores data on its own: a browser or mobile client, a service, a background worker, a database, a queue, a file store, an external service. The project's code layers and dependency direction are decided elsewhere, and so are the modules, function signatures and test seams of this feature. Write no code or tests, even when asked, and say that they come in a later step.

Write the reply and the note in the user's language, including headings and table labels. Keep names from the code, such as endpoints and fields, as they are.

## 1. Read before designing

Read the acceptance file (a draft under `.cunk/`), the code the feature will touch, configuration and deployment files, any architecture documents the repo keeps, and `.claude/cunk/*.md`. If there is no acceptance file, work from the user's request and say so in the reply. If a project file says how architecture notes are written, follow it instead of the format below.

How components talk to each other, where callers are authenticated, where data is stored and how the system is deployed are facts. Find them instead of asking. Use the names the project already uses for its components. If something the design depends on cannot be confirmed by reading, such as whether an external service supports an operation, mark it as unverified and say what experiment would settle it.

## 2. Decide how long the answer is

If the feature stays inside one component, answer in a few sentences: which component changes, which contract changes and who is affected by that, and which trust boundaries the feature adds or changes, or that there are none. Draw no diagram, skip steps 3 and 4, and save those sentences as the note. A long note for a small change hides the one thing the user needs to read.

Otherwise work through step 3.

## 3. Design

Prefer the simplest design that the current components and infrastructure can support. Adding infrastructure (a service, database, queue, cache, gateway, scheduler or external provider) is the user's decision. If a criterion cannot be met without it, say which criterion and why, and ask. Changing a contract in a way that breaks existing callers is also the user's decision.

**Data flow.** Follow each request or event from where it enters to where its data ends up, including the way back. Where a step changes something in another component, say what happens when the call fails, times out or runs twice.

**State.** State is data that is stored. For each piece of state the feature creates or changes, name its owner: the one component that writes it. Other components read it, or ask the owner to change it. For a copy or a cache, name the original, how the copy is updated and how old it may be. When two requests or components could write the same record at once, first check whether they can write separate records instead. If they cannot, name what keeps the record correct, such as a unique constraint, a transaction or a version check. When data moves through stages, list the stages and the allowed moves between them.

**Trust boundaries.** A trust boundary is a point where data moves from a less trusted side to a more trusted side: from a client to a server, from an external service into your system, from an uploaded file into the code that reads it, from one customer's request into data shared with other customers. A call between your own services is one too when the receiver cannot be sure who sent it. Data sent out to an external service also goes on this list, because threat modeling checks what leaves. For each boundary, state what data crosses it, how the receiver knows who sent it, what the receiver checks (including whether this caller may act on this particular record), and whether the feature adds it, changes it or leaves it as it is.

**Contracts.** For each arrow the feature adds or changes, write what one side promises the other:

- For an API call, message or event: who may call it, the input and output fields with their types, and every error. Each refusal in the acceptance file needs an outcome here. Say what a repeated call does when repeating it matters.
- For stored data: the fields, types and constraints, and which fields are personal or secret.
- For existing callers and existing data: whether they keep working. If stored data or a live contract changes, give the order of the changes so that the old and new versions can run side by side during deployment.

Use the notation the project already uses for contracts. Syntax and naming are not decisions for the user: follow the project's convention.

## 4. Compare designs when there is a real choice

There is a real choice when two or more designs meet the criteria and the user would get different results from them: different cost, behaviour on failure, delay, effect on existing callers, or difficulty of changing later. When adding the feature to the current design needs a workaround, such as a second copy of data that must be kept equal to the first, also consider the design you would choose if this feature had been planned from the start.

When there is a real choice, draw every reasonable design, compare them in one table whose rows are the points where they differ, and recommend one with the reason. Show the API contracts the designs share once, and under each design the API and data contracts that differ, in the reply itself. Then wait for the user to choose, and write the note for the chosen design. When only one design is reasonable, present that one and do not invent alternatives.

<example>
**A. The api sends the email during the request**

```
browser ──▶ api ──▶ orders db
             └────▶ email provider (external)
```

**B. The api records the email and the existing worker sends it**

```
browser ──▶ api ──▶ orders db ◀── worker ──▶ email provider (external)
```

| | A | B |
|---|---|---|
| Email provider is down | the order succeeds and the email is lost | the email is sent later |
| New state | none | a pending email record |
| Duplicate email | no | possible if the worker stops right after sending |
| Work | one call in the api | a table and a worker job |

I recommend B: the repo already runs a worker with retries (`jobs/`), so B needs only one table and one job, and no email is lost. Which do you want?
</example>

For other decisions that only the user can make, read `../core-interview/SKILL.md` and follow it, in the same reply as the comparison when they do not depend on its outcome.

## 5. Check the design against the acceptance file

Follow each acceptance criterion through the diagram and the contracts: every step has a component that does it, every piece of data it needs has an owner, and every outcome can be returned. Fix the design where this fails. Name the criteria that force something in the design, such as retries, removal of duplicates, separation between customers or an audit record, and what each one forces.

If a criterion cannot be met as written, or the design shows that one is missing (for example, nothing says what happens when another customer asks for this data), tell the user and let them decide. Never edit the acceptance file.

## 6. Reply with the note

Put the whole note in the reply, so the user does not have to open a file, and save the same content as a draft under `.cunk/`. Draw diagrams as text in a code block. Number the arrows and use those numbers in the data flow and trust boundaries. Add a sequence diagram when the order of steps matters and the arrow numbers do not make it clear. Draw only what this feature touches.

<example>
## Architecture: coupon redemption

```
browser ──1──▶ api ──2──▶ orders db
                └───3──▶ payment provider (external)
```

**Components:** api (changed), orders db (new table), payment provider (unchanged).

**Data flow**
1. The customer sends a coupon code for their cart; the api returns the discount.
2. The api records the redemption. A second attempt fails on the unique constraint.
3. At payment, the api sends the discounted total. A failed payment removes the redemption.

**State:** redemptions are owned by the api and stored in the orders db.

**Trust boundaries**

| Arrow | Data crossing | Sender known by | Receiver checks | Feature |
|---|---|---|---|---|
| 1 browser to api | code, cart id | session cookie | signed in, cart belongs to this customer, code format | adds an endpoint |
| 3 api to provider, and its reply | order total out, payment result in | API key over TLS | result matches the order | changes the total |

**Contracts**

```
POST /redemptions        signed-in customer, own cart only
  in   {cart_id: uuid, code: string}
  200  {discount_cents: int}
  404  unknown code or not your cart
  409  already used
  410  expired

redemptions(user_id uuid, code text, redeemed_at timestamptz)
  unique (user_id, code)
```

Existing callers keep working: the endpoint and the table are new.

**Forced by the criteria:** "a code works once per customer" needs the unique constraint, because a check in code lets two parallel requests both pass.
</example>

Leave out a part that has nothing in it, except trust boundaries: write "none" there, so the reader knows they were considered. If the user made a choice, record in the note which designs were not chosen and why. List problems you saw in existing code that this feature does not touch under "Seen, out of scope", one line each.

The user approves the note together with the acceptance file. Until then it stays a draft. After approval, keep it where the user says, proposing the place `.claude/cunk/storage.md` names if there is one.
