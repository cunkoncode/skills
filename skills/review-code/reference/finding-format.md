# Finding format

## Parts of a finding

| Part | Content |
|---|---|
| id | severity letter and number, such as `C1`, `H2`, `M3`, `L4`, `S5`. Use the user's scale if they have one |
| title | the problem in one plain line |
| what | what the code does wrong and the consequence, in two or three sentences |
| evidence | one or more `path:line`, a few words each |
| standard | what the reference or guide does, with its `path:line` or doc id. Skip for general practice |
| fix | a concrete change, not "improve error handling" |
| confidence | *inferred* when the claim needs a running system, nothing when confirmed |

These are contents, not headings. Detail depends on severity:

- **Critical and high:** every part.
- **Medium:** a short paragraph.
- **Low and smell:** one line with evidence and fix.

Listing code worth keeping is optional.

## Severity rubric

| Level | Use when |
|---|---|
| critical | exploitable security hole, or data loss or corruption in normal operation |
| high | a feature is broken or can fail silently, contract drift, or a dangerous path that needs a precondition |
| medium | wrong under load or edge cases, or maintainability debt with a concrete cost |
| low | minor deviation, tooling gap |
| smell | readability, duplication or dead code with no cost you can name. With a concrete cost it is medium |

Rate the impact in production, not the effort to fix. State the precondition. A precondition that an attacker can cause or wait for, such as an outage or an open port, counts as met.

### Hard cases

- **Access across tenants or domains,** from a missing filter or from failing open when authorization is down. Critical if tenants are a security boundary. High if they are only organisational or the data is not sensitive. Say which you assumed.
- **Wrong log or audit message,** such as "added" logged before a call that can fail. Low. Medium if it is an audit trail the standard requires.
- **Secrets in the repo.** Judge by where the file goes, not how the value looks. Deployed manifests or shipped config are high. Local-only dev files are low.

## Evidence rules

- Cite only lines you opened.
- For something missing, such as tests or a package, cite the file that would contain it, such as the project file.
- For "the reference does X", cite the reference file and the reviewed code.
- For several occurrences, cite the worst one and give the count.

## Weak and strong

Weak: "Error handling is poor in the consumer."

Strong: "**H1: the client swallows every error and returns null.** The consumer treats null as 'skip' and commits the offset. Retry and the dead-letter queue never run, so the message is lost. `OrderClient.cs:67-100`, `OrderConsumer.cs:317`. The reference service throws an upstream-unavailable error that becomes a 503. Fix: throw instead of returning null, and commit only after success."
