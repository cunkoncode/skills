---
name: mock-ui
description: Builds a quick, clickable, throwaway mock of a feature that shows what the user does, what happens in the system and what comes back. Use to see how a feature will work before coding it, whether it has screens, an API, a command line or something else.
disable-model-invocation: true
---

# Mock a feature

Build a throwaway page where the user can try a feature before anyone codes it. The user wants to see it soon, so make one page that opens by double-click, with only what they need to try the feature.

## What to show

The mock shows three things:

1. **What the user does.** They use a screen, send an API request or run a command. When there is no screen, give them a button for each request or command.
2. **What happens in the system.** A database row appears, a Kafka message is sent, a node joins. Draw this and change the drawing on each click, because it is what the user cannot otherwise see.
3. **What comes back.** A new screen, a response, command output or an error.

## Examples

| The user clicks | What happens | What comes back |
|---|---|---|
| "Send `POST /devices`" | A row appears in the device table, and a message goes to Kafka. | `201` with the new device, or `409` for a serial number that is already used |
| "Run `k8s-add-node worker-3`" | `worker-3` joins the cluster and becomes ready. | The command output, or an error when the node cannot be reached |
| "Export" on the orders screen | A job enters the queue and builds the file. | A download link, or an error when there are too many rows |

## How to build it

- Use the project's theme, or any theme if it has none.
- When you do not know how something behaves, choose what is reasonable instead of asking.

## Hand over

Hand the mock over as soon as it is built, because trying it is the user's part. Tell them what you chose for them.
