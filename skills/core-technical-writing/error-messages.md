# Error messages

An error message answers two questions: what went wrong, and how does the reader fix it?

## What to include

- **The cause.** Name the exact problem. "Bad directory" becomes "Cannot write to `/var/app/logs`. The directory is read-only."
- **The input at fault.** Show the value the reader entered or configured. Shorten a long value to the part that matters. Never repeat a password, token or other secret, or personal data that the reader should not see.
- **The limit or requirement.** Give the actual value and the allowed one: "The attachments total 14 MB. The limit is 10 MB."
- **The fix.** Say what to do next. If there are several ways, list them.
- **An example.** If the format is not obvious, state the rule and show a valid value.
- **A code or identifier.** If the system has error codes, include the code. A stable identifier lets people search logs and documentation even after the wording changes.

Take each limit, cause and fix from the code. A guessed fix wastes the reader's time.

## Wording

- Use words the reader knows. An end user may not know "server", "checksum" or "null". A developer needs the exact names.
- Use the same term for the same thing in all messages of a product, and the same message for the same problem.
- Be brief, but not so brief that the cause or fix is lost. "Unsupported" says too little.
- Say how to get it right. "You did not enter a name" becomes "Enter a name".
- Describe the problem without blaming the reader. "You picked an offline printer" becomes "The printer is offline".
- Leave out apologies, "please" and jokes, unless the product's readers expect an apology.

## Presentation

- If the explanation takes more than a few sentences, show a short message and let the reader expand it or follow a link to documentation.
- Place the message next to the thing that failed, such as the line of code or the form field.

## When the code limits the message

A message cannot state a cause that the code discards. If you find a swallowed exception, a failure with no report, an error raised long after the problem happened or an undocumented error code, tell the user. Change the code only if the task includes it.

## Example

Before:

```
Error: invalid request
```

After, for a developer calling an API:

```
Error 400 (MISSING_PARAMETER): the request has no "collection_name" parameter.
Add it and send the request again, for example ?collection_name=orders
```
