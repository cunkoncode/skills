---
name: mock-ui
description: Builds a throwaway, clickable mock of a feature's screens in several design variants, with every state the acceptance file makes visible, so the user can check states, wording and flow and choose a design before any real code exists. Use when a feature has a user interface, usually after the acceptance file is drafted.
disable-model-invocation: true
---

# Mock a feature's screens

A mock is a set of throwaway screens that the user opens and clicks through before any real code exists. The user uses it to find mistakes in the states, the wording and the flow, and to choose how the feature should look. Keep the mock simple: build only what the user needs to try the feature and compare the designs. Do not ask them to decide anything before they can try it. Answer the user in their language.

If the feature has no user interface (an API only, a background job), say in one line that no mock is needed because there is no interface, and stop.

A mock only imitates behaviour. If the user's question is whether something works, how fast it is, or whether some logic gives correct results, say that answering it needs a small program that really runs, and stop this skill.

## Read first

- The acceptance file, usually a draft under `.cunk/`, and the architecture note if there is one. If there is no acceptance file, work from the user's description.
- The app's existing screens, styles and wording. Do not ask the user what the app looks like. Read it from the repo.
- Anything in `.claude/cunk/` about screens or mocks. Follow it where it differs from this skill.

Then list the screens and their states. A state is anything that makes a screen look or respond differently, such as the person's role, no data yet, work in progress, success, an error or a limit reached. List every state the acceptance file makes visible, or, without an acceptance file, every state the description implies.

## Design the variants

Make three variants unless the user asks for a different number. Variants differ in structure: the layout, the order of information, or the main action. For example, one edits rows directly in a table, one shows a list with a detail panel, and one leads the person through a form step by step. A change of colour or wording alone does not make a new variant. If two variants turn out to have the same structure, replace one of them.

- Keep the app's frame, which is its header, navigation, colours, fonts and controls, the same in every variant. The variants change the part that the feature adds. If there is no app yet, the variants may also differ in navigation.
- When the feature goes onto an existing screen, show that screen's existing content around the new part. A part shown alone on an empty page can look good and still not fit. If the new part is small, the variants differ in where it goes and how the person acts on it.
- Design each variant around what the person using the feature is trying to get done, and add only controls that serve it.
- All variants use the same data, wording and states, so that the user compares only the structure.
- Design for a narrow screen first if the app or the request is mobile-first.

## Build

Put the mock in `.cunk/mock-ui/`, written in HTML, CSS and a little script.

- Double-clicking `index.html` must open it, with no server and no build step. A browser blocks `fetch` of local files and module scripts on a page opened from disk, so put the data and script in ordinary `<script>` tags. Load nothing from the network.
- Nothing is saved or sent. An action changes only what is on the screen.
- Link the screens so that the user can click through the whole flow, and give each action a visible response.
- Write fake data into the mock that looks like real content. Use the names and values from the acceptance file's examples first.
- The code is thrown away, so write no tests and no abstractions.

### Wording and behaviour

Take message text from the acceptance file's own wording, so that a mismatch shows up here. Take labels from the app's existing wording. The text on the mock's screens is in the app's language.

Where the acceptance file does not say how something behaves or what it says, such as what an empty list shows, choose what is most reasonable and make it work. Do not put a placeholder on the screen.

### Switcher

The user needs controls to change the variant and the state, such as "Role: admin / member" or "Data: empty / error / limit reached". Place them to suit the screens, so that they:

- never cover or shrink the screens being judged;
- are clearly not part of the design;
- are easy to use.

Give each variant a letter and a short name that says how it differs, such as "B: list with detail panel". Changing the variant keeps the same screen and state, so that the user can compare them directly. Write the labels of these controls in the user's language. The mock opens on the variant you think is best.

## Check before handing over

Go through your list of states in every variant and confirm that each one can be reached. If you have a browser tool, open the mock, click through it and look for script errors. Fix what fails and check again. If you could not open it in a browser, say so.

## Hand over

Reply briefly with the path of `index.html`, one line for each variant, and an invitation to try the mock and say what is wrong. Then wait.

## After the user answers

- When the user wants parts of several variants, add that combination as a new variant, so that they can compare it with the others.
- Changes to how the feature looks go into the mock. When their feedback changes what the feature does, or a message that the acceptance file states, update the acceptance file too and tell them.
- Once the user chooses a variant, remove the other variants and the control that switches between them, and keep the state controls. If they accept the mock without naming a variant, their choice is the one it opens on. Later steps take screens and wording from the mock, and they must not take them from a rejected design.

## Production code

Never change production templates or code, even when asked. Say that this belongs to the implement step, and that the mock's code is not reused there.
