---
name: mock-ui
description: Builds a quick, clickable, throwaway mock of a feature that shows what the user does, what happens in the system and what comes back. Use to see how a feature will work before coding it, whether it has screens, an API, a command line or something else.
disable-model-invocation: true
---

# Mock a feature

A mock is a throwaway page where the user tries a feature before it is coded. Make it quickly and keep it small. Answer the user in their language.

Show three things:

- **What the user does**, such as using a screen, sending an API request or running a command.
- **What happens**, such as a database change, a Kafka message or a new node. Draw it, so that the user sees it change.
- **The result**, such as a new screen, a response or an error.

## Examples

**An API that adds a device**

- The user sends `POST /devices` with a button.
- A row appears in the device table, and a message goes to Kafka.
- The response is `201` with the new device. A serial number that already exists gives `409`, and the table stays the same.

**A command that adds a Kubernetes node**

- The user runs `k8s-add-node worker-3` with a button.
- `worker-3` appears in the cluster, joins and becomes ready.
- The command prints its output. If the node cannot be reached, it prints an error, and the cluster stays the same.

**A button that exports orders**

- The user clicks "Export" on the orders screen.
- A job enters the queue and builds the file.
- A download link appears, or an error if there are too many rows.

## Guidelines

- Make a page that opens by double-click, with no server.
- Use the project's theme and names. If it has no theme, pick any.
- Use fake data that looks real. Nothing is really saved or sent.
- Keep the drawing apart from the screens, so that it does not look like part of the design.
- Where the requirements say nothing, choose what is reasonable instead of asking.
- You can save the mock in `.cunk/tmp/<short-name>/`.

Try the mock yourself. Then tell the user what to open and what to try, and change the mock from their feedback.
