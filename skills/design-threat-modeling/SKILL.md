---
name: design-threat-modeling
description: Finds how a design could be attacked and ranks the threats, so that the user can decide what to do about each one. Use when a feature is designed or described but not built yet.
disable-model-invocation: true
---

# Find the threats in a design

Find how this feature could be abused, and help the user decide what to do about each threat before it is built.

- **Judge what the feature adds.** A weakness that was there before counts only when the feature lets more people reach it. When the feature adds no threat, say so and stop.
- **Tell each threat as something that happens, in a few sentences:** who does what, what it costs the user, and the change that stops it. How to build that change comes later.
- **Keep the threats that need a decision,** worst first. Leave out what fits every system.
- **Draw where they enter,** when there is more than one way in.
- **Keep what the user asked for.** When the request itself is the threat, offer the smallest change that removes it, and let the user decide.
- **Propose the values** that a fix needs, such as a limit or an expiry.
