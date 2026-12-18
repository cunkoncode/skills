# App with a screen

For an app that a person uses through a screen: a mobile app, a desktop app or a web front end. Read it with a language file (Dart, TypeScript or another), and [base.md](base.md) first for how to read the tables.

## Code structure

**Kinds of code** to place in the file: screens or pages; reusable components; state and its logic; calls to servers (an API client); local storage; navigation; code shared between parts; start-up and wiring. Leave out the kinds the program does not have.

**Structures that suit this kind:**

- **Grouped by kind.** All screens together, all components together, all services together. For a small app.
- **Grouped by feature.** Each feature has a folder with its screens, state and data access, and a small shared part. For an app with many screens.
- **Presentation, data and, if needed, domain layers.** Screens and their state depend on repositories, and the repositories depend on the API client and storage. A domain layer sits between them only when rules are shared by several screens.

**State management** is a separate choice. The app uses one approach for all of its state, not two. Ask for it, with a recommendation that follows what the project already uses.

**Needs that justify more structure:**

- Grouping by feature: there are many screens, and features change separately.
- A data layer: screens would otherwise call the network or storage directly, or server data needs mapping before it is shown.
- A domain layer: two or more screens share a rule that is not about display.
- A state approach with separate state objects: a screen's logic is too large to test inside the screen.

The rule that goes with every structure:

| Decision | standard | strict | light | Ask |
|---|---|---|---|---|
| Screens and logic | A screen shows state and sends events. It does not call the network or storage, and it holds no business rule. | same | same | no |

## Language and build

| Decision | standard | strict | light | Ask |
|---|---|---|---|---|
| Targets | The file lists the platforms and the oldest version of each. CI builds each of them. | same | built for the author's platform | if unclear |
| Strings | Text that a user sees is in resource files, not in screens. | same, and the file lists the languages | allowed in screens | if unclear |

## Errors

| Decision | standard | strict | light | Ask |
|---|---|---|---|---|
| States of a screen | A screen that loads data handles four states: loading, empty, failed and loaded. Failed shows what the user can do next. | same | loading and failed | no |
| Failures the user sees | No raw error or stack trace is shown to the user. | same | same | no |
| Crashes | Unhandled errors go to one place that reports them. | same | not required | if unclear |

## Memory, resources and concurrency

| Decision | standard | strict | light | Ask |
|---|---|---|---|---|
| Work on the main thread | No work that can block a frame runs on the thread that draws the screen. | same | same | no |
| Late results | A result that arrives after the user has left the screen is dropped or cancelled, and does not change state. | same | same | no |
| Long lists | A long list draws only the items in view. | same | same | no |
| State | Each piece of state has one place that owns it. State objects are replaced, not changed in place. | same | same | no |

## Security

| Decision | standard | strict | light | Ask |
|---|---|---|---|---|
| Secrets | None in the app. Everything that is shipped to a device or browser can be read. | same | same | no |
| Tokens and personal data | In the platform's secure storage. Not in plain local storage. | same | same | no |
| Input from outside the app | A deep link, a pasted value and a server response are untrusted, and checked before use. | same | same | no |
| Web pages | HTTPS only. A content security policy that the file names. | same | HTTPS only | if unclear |

## Accessibility

| Decision | standard | strict | light | Ask |
|---|---|---|---|---|
| Controls | Every control has a label that a screen reader reads, a touch target of at least 44 by 44 points (48 by 48 on Android), and a visible focus on the web. | same, and checked with a tool in CI | labels | no |
| Text and colour | Text scales with the system setting. Contrast meets WCAG 2.2 AA. | same, and checked on each screen | same as `standard` | no |

## Logging

| Decision | standard | strict | light | Ask |
|---|---|---|---|---|
| Logs and analytics | No personal data or secrets. Events that are sent to an analytics service are listed in the file. | same | same | no |

## Required tools

| Decision | standard | strict | light | Ask |
|---|---|---|---|---|
| Language checks | Those of the language file. | same | same | no |
| Builds | CI builds each target in the Targets row. | same | one target | no |
| Accessibility check | The linter's accessibility rules are on. | An automated accessibility test per screen | not required | no |

## Sources

Read for background, nothing copied: the Flutter documentation on app architecture; the Material Design and Apple Human Interface Guidelines; the Web Content Accessibility Guidelines 2.2; the OWASP Mobile Application Security guide.
