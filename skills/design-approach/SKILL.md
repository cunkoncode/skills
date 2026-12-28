---
name: design-approach
description: Shows the reasonable ways to build something, how much each one changes and what it costs, so that the user can choose before any code is written. Use when it is clear what is wanted but not how it should be done.
disable-model-invocation: true
---

# Choose how to build it

Tell the user which ways there are to do this and which one you would take, then wait for their choice before you write code.

- **Say how far each way spreads.** Follow the callers of what it changes. Give the number of files, tests included, and what makes it that many, because the user often chooses by the size of the change.
- **Offer only ways you would accept yourself.** When one way is clearly right, say so and leave out the others.
