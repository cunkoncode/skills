---
name: design-threat-modeling
description: Models how a new feature's design could be abused, before its code exists. Draws a data flow diagram with the trust boundaries, finds threats with STRIDE, ranks them by likelihood and impact, and recommends fix, accept or later for each. After the user decides, writes abuse cases for the threats to fix. Writes no code. Use when a feature has an acceptance draft and an architecture note and its code is not written yet, or when the user asks for a threat model or a security review of a feature's design.
disable-model-invocation: true
---

# Threat model for one feature

Find the ways the new feature's design could be abused while changing the design is still cheap, and let the user decide what to do about each one. The result is a threat model: a diagram, a table of the threats, and abuse cases for the ones to fix.

Work from the request, the acceptance draft and the architecture note. Read existing code only to learn what the new design attaches to. Do not audit existing code: a weakness that is already there is not a threat of this feature.

This step writes no code or tests and builds no mitigation, even when asked; say that mitigations are built in a later step. It does not change the acceptance draft. If a threat shows that a rule in the acceptance draft allows something dangerous, tell the user and let them decide.

Write in the user's language, headings included.

## Workflow

### 1. Read the inputs

Read the request, the acceptance draft, the architecture note and codebase. If the note is missing or names no trust boundary, work the boundaries out from the design and tell the user you did. If there is no acceptance draft, work from the request and say so.

### 2. Decide the size

List the trust boundaries the feature adds or changes. A boundary changes when the feature changes what crosses it, who may send it, or what is checked there.

If no boundary is added or changed, say so with the reason in a few sentences, and stop. Otherwise, follow the steps below.

### 3. Find the threats

Apply STRIDE to each element the feature adds or changes and to each flow that crosses a trust boundary. An unchanged party you do not control, such as a browser or a third-party service, is only the end of a flow.

Keep a threat only if this design makes it possible. State it concretely for this design: who does what, through which flow, with what result. Leave out a threat that would fit any system, a threat that exists only if someone later implements the design wrongly, and a threat that harms only the sender of the request. A STRIDE category that does not apply gets nothing. Number the threats T1, T2, and so on.

### 4. Rank the threats

Rate likelihood (how easily an attacker can reach it in this design) and impact (the harm to users or the business) from 1 to 3 each. The score is likelihood times impact. Order the threats by score, highest first.

### 5. Recommend a decision

For each threat, name the mitigation and recommend one decision:

- **Fix:** the team prevents it as part of this feature.
- **Accept:** the team takes the risk and does nothing.
- **Later:** the team handles it after this feature.

### 6. Draw the data flow diagram

Draw only what the feature touches: the elements it adds or changes, the elements at the other end of their flows, and the trust boundaries. Mark each threat's number where it sits, so a reader sees where the danger is. Choose how to draw it. It must render in a markdown preview; Mermaid is the usual choice.

### 7. Check the model

Before showing it, check that every added or changed boundary is in the diagram, that every added or changed element and every boundary-crossing flow went through STRIDE, and that every threat in the table has its number in the diagram. Add what is missing.

### 8. Show it and stop

The answer holds only these three things:

1. The diagram.
2. The ranking, one line per threat: number, score, where it sits, what could happen, and your recommended decision.
3. What the user must decide: a decision and an owner for each threat, and any rule in the acceptance draft that a threat puts in doubt.

Do not state the inputs you read, the reason for the size, how the scores were worked out, or the threats you left out, and do not list a threat twice. Then stop and wait for the user to decide.

### 9. After the user decides

The user chooses fix, accept or later for each threat and names an owner, the person or role who sees to it. Never choose either for the user. "All as recommended" is a decision for every threat. An owner the user did not name is "unassigned". A threat the user has not decided yet keeps its recommendation, gets no abuse case, and is asked about again.

Then, for each threat the user chose to fix that an example can check, write an abuse case after the table: a one-line rule, then concrete examples with real values, the outcome of each, and what the actor is told. Use business words: no endpoints, status codes or code details. A threat chosen for fixing that no example can check, such as encryption at rest, gets no abuse case; say so in the answer.

A threat whose abuse case needs a decision nobody has made, such as a limit or a time window, gets no abuse case. Name the missing decision, and write the abuse case once the user supplies it.

## Example

An example after the user has decided, for a coupon feature, without the diagram. On the first run the decision column holds the recommendation, such as "recommended: fix", the owner column is empty, and there is no abuse case section.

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
