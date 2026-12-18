---
name: design-threat-modeling
description: Finds how a feature could be attacked and what to do about each threat. Use when the feature is designed but not built.
disable-model-invocation: true
---

# Threat model for one feature

Find how the new feature's design could be abused while changing the design is still cheap, and let the user decide what to do about each threat. Read existing code only to learn what the design attaches to. Do not audit it: a weakness already there is not a threat of this feature.

If a threat shows that an acceptance rule allows something dangerous, tell the user and let them decide. Write in the user's language, headings included.

## Workflow

### 1. Check the inputs

If the design names no trust boundary or there is no acceptance draft, work from what exists and say so.

### 2. Decide the size

List the trust boundaries the feature adds or changes: it changes what crosses one, who may send it, or what is checked there. If there are none, say so with the reason, and still apply step 3 to the elements the feature adds or changes.

### 3. Find the threats

Apply STRIDE to each element the feature adds or changes and to each flow that crosses a trust boundary. An unchanged party you do not control, such as a browser or a third-party service, is only the end of a flow.

Keep a threat only if this design makes it possible, and state it concretely: who does what, through which flow, with what result. Leave out a threat that would fit any system, a threat that exists only if someone later implements the design wrongly, and a threat that harms only the sender of the request. A STRIDE category that does not apply gets nothing.

### 4. Rank the threats

Rate likelihood (how easily an attacker reaches it in this design) and impact from 1 to 3. The score is their product. Order highest first.

### 5. Recommend a decision

For each threat, name the mitigation and recommend fix, accept or later.

### 6. Draw the data flow diagram

Draw only what the feature adds or changes, the elements at the other end of its flows, and the trust boundaries. Mark each threat's number where it sits. Use a format that renders in a markdown preview, such as Mermaid.

### 7. Check the model

Check that every added or changed boundary is in the diagram, every element and boundary-crossing flow went through STRIDE, and every threat in the table is marked in the diagram.

### 8. Show it and stop

The answer holds only these three things:

1. The diagram.
2. The ranking, one line per threat: number, score, where it sits, what could happen, and your recommended decision.
3. What the user must decide: a decision and an owner for each threat, and any acceptance rule a threat puts in doubt.

Do not state the inputs you read, the reason for the size, how the scores were worked out, or the threats you left out. Then wait for the user.

### 9. After the user decides

Do not choose a decision or an owner unless the user tells you to. "All as recommended" is a decision for every threat. An owner not named is "unassigned". An undecided threat keeps its recommendation, gets no abuse case, and is asked about again.

For each threat chosen to fix that an example can check, write an abuse case after the table: a one-line rule, then concrete examples with real values, the outcome of each, and what the actor is told. Use business words: no endpoints, status codes or code details. A threat no example can check, such as encryption at rest, gets no abuse case; say so.

If an abuse case needs a decision nobody has made, such as a limit, name the missing decision and write the abuse case once the user supplies it.

## Example

A coupon feature after the user has decided, without the diagram. On the first run the decision column holds the recommendation ("recommended: fix"), the owner column is empty, and there are no abuse cases.

```markdown
# Threat modeling

<diagram>Mermaid or Ascii</diagram>

## Threat summary

| No. | Where | STRIDE | Threat | Mitigation | Score | Decision | Owner |
|---|---|---|---|---|---|---|---|
| T1 | api | Tampering | Two requests with the same code arrive together and both get the discount | The database refuses a second redemption of a code by the same customer | 2 x 3 = 6 | fix | backend lead |
| T2 | redeem request | Information disclosure | One client tries thousands of codes a minute to learn which codes are valid | Limit attempts per customer. Missing decision: the limit | 3 x 2 = 6 | fix | unassigned |
| T3 | redeem request | Spoofing | The feature lets someone with a stolen session redeem the victim's coupon codes | The existing session expiry | 1 x 1 = 1 | accept: one discount is the most it costs | product owner |

## Abuse cases

### T1 A coupon code works once per customer, even when two requests arrive together

Ana redeems SAVE10 from her phone and her laptop at the same moment.

| ID | Request | Outcome |
|---|---|---|
| T1.1 | the first to arrive | 10 % off her cart |
| T1.2 | the second to arrive | refused; she is told the coupon has already been used |
```
