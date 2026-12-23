---
name: design-threat-modeling
description: Finds how a design could be attacked and ranks the threats, so that the user can decide what to do about each one. Use when a feature is designed or described but not built yet.
disable-model-invocation: true
---

# Find the threats in a design

Find how the feature could be abused while changing the design is still cheap, and let the user decide about each threat. Work from what exists: a design, a description in the chat, or the code the feature attaches to. Write in the user's language.

Judge only what the feature adds or changes. A weakness that is already in the code gets one line at the end.

## Find the threats

1. **Find the trust boundaries.** These are the places where data or a request moves from a less trusted side to a more trusted one, such as from a browser to a service.
2. **Go through STRIDE** at each boundary and for each new part: spoofing, tampering, repudiation, information disclosure, denial of service, elevation of privilege. It is a list of ideas and not a form, so write nothing for a category that does not apply.
3. **State each threat as a story:** who does what, through which way in, and what they get.
4. **Drop what this design does not cause,** such as a threat that fits every system or one that needs a mistake in later code.

## Rank them

Rank each threat high, medium or low, and give the reason: how easily someone gets there, and what it costs when they do. Then recommend one decision: fix, accept or later.

When a threat comes from the request itself, tell the user and do not change the request on your own.

## Reply

1. A small diagram of what the feature adds or changes, with the trust boundaries and the number of each threat where it sits.
2. The table of threats, the worst first.
3. What the user has to decide. This includes a value that a fix needs and nobody has chosen, such as a limit.
4. One line on what you left out and why, and on what you could not judge.

When there are no threats, say so with the reason.

After the user decides, show the table again with the decisions. "As recommended" is a decision for every threat.

## Example

A customer types a coupon code for their cart.

```
browser ──T1, T2──║──▶ api ────▶ orders db
              trust boundary
```

| No. | What could happen | Rank and reason | Fix | Recommended |
|---|---|---|---|---|
| T1 | A customer sends the same code from two devices at once and gets the discount twice | High. It takes two browser tabs, and each time costs one discount | The database refuses a second use by the same customer | fix |
| T2 | Someone tries thousands of codes to find valid ones | Medium. Easy to script, but codes are worth little | A limit on attempts for each customer | fix |
| T3 | Someone with a stolen session uses the victim's codes | Low. The session gives them far more than this | The session already expires | accept |

To decide: the limit for T2. I recommend 10 attempts an hour, because a customer rarely types more than a few codes.

Left out: attacks on the payment provider, which this feature does not change.
