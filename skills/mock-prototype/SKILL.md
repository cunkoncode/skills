---
name: mock-prototype
description: Builds a small throwaway prototype that really runs, to answer a question or to let the user try an idea such as business rules or state changes. Use when a decision depends on whether something works, how fast it is, or how it behaves when someone uses it.
disable-model-invocation: true
---

# Prototype

Build the smallest thing that really runs and meets the user's need, so that the decision rests on what happened and not on what you remember about how things behave. Write everything the user reads in their language, including your replies and the labels and messages inside the prototype.

## Settle what it is for

Before you write code, say in a sentence or two what the prototype is for. It is one of these:

- **A question that a run can answer**, such as "Does this library read our export files?" or "How long does this query take on 1 million rows?" You run the prototype and report the answer.
- **An idea the user wants to try**, such as "Do these refund rules make sense?" or "What happens when two people book the same seat?" The user uses the prototype and judges.

If the request is too large for one small prototype, such as "Should we move to microservices?", do not build a system. Name one or two things a prototype could settle and ask which one matters. To ask, read `../core-interview/SKILL.md` and follow it. If no run could settle anything, say that this is a design question.

If the only question is how screens look, say that a screen mockup answers it better than a prototype, before you build anything.

## Choose the form

A prototype has no fixed form. Take the simplest one that meets the need, and say which one you chose.

| Need | Usual form |
|---|---|
| Find out whether something works, or how fast it is | A script or a command-line program that you run |
| Try rules or state changes by hand | One HTML page that opens by double-click, with no server or build step |
| Try an idea that needs several parts, such as a server, stored data or two users at once | A small web app that starts with one command |

If the user asks for another form, use it.

## Build

- Put the prototype in `.cunk/<short-name>/` or a temporary folder, never in the project's source. Do not commit it, and do not edit the project's files, including its list of dependencies.
- Write the least code that meets the need, with no tests and no abstractions. Add only the error handling it needs to run, and never hide an error.
- Use the real language, database and libraries, in the versions the project uses. Read the version numbers from the machine. If a version differs from the project's, say so.
- When the question is about the project's own code, call that code from the prototype. A rewritten copy only shows how the copy behaves.
- When the answer depends on the size or shape of the data, use data like the project's real data, and say what you used.
- Keep state in memory, unless storing it is part of the question. In that case, use a database or file made only for the prototype.
- Install packages only inside the prototype's folder. Ask first before you install anything for the whole machine, use credentials or call a paid service. Never connect to production or shared systems, and never send real messages or payments.

When the user is choosing between approaches, build two or three that really differ and give them the same input.

## When the user will try it by hand

The person who tries it may not be a programmer.

- Show at the top what is being explored, and that this is a prototype.
- Name actions and values in the words of the business, not the names used in code.
- Show the whole relevant state after every action, and point out what changed.
- Let the user take actions in any order. When a rule refuses an action, show which rule refused it instead of hiding the button.
- Add a few ready-made scenarios, such as the normal case, an unusual case and an attempt at something that should be refused. Each scenario starts from the same state every time. Also give a way to reset.
- Keep the rules in their own part of the code, apart from the interface, so they are easy to read and change.
- If the prototype needs a rule the user has not given, choose one and mark it as an assumption, both in the prototype and in your reply.

## Run it before you hand it over

Run the prototype yourself and read the real output. For a page or web app, go through each scenario in a browser. If you have no browser, run the rules from the command line and say that the interface is untested. Code that only looks right or compiles has not been run. If you cannot run it at all, say what is missing and report no result.

## Check a performance number before you report it

A first number is often wrong. Answer each of these with evidence from a run:

1. **Did the work really happen?** Count what the timed part produced, such as rows written or responses received, and check that outputs are correct. A lazy result that nothing reads, or a request that nothing waits for, gives a fast time for work that never ran.
2. **Were there errors?** Count failures and unsuccessful responses. A rejected request is often much faster than a successful one.
3. **Does it repeat?** Run it at least 5 times and give the median and the range. When you compare options, alternate between them. A difference smaller than the variation between runs is no measurable difference.
4. **What limits it?** Find where the time goes, with a profiler or with CPU and disk readings. Do this in a separate run, because measuring slows the program. The limit may be your own load generator, or a setting that production would not have, such as a debug build, a missing index or a commit after every row. Then fix it and measure again, for every option you compare. A number faster than the hardware allows measured something else.

If the user asked only for a rough number, one run is enough. Still do checks 1 and 2, and say that it was one run. A choice between options is never a rough number.

If you cannot answer a check, report the result as inconclusive and name the check.

## Report

Reply in chat and keep it short.

For a question, use these four parts. The labels in angle brackets are placeholders:

```
<Question>: Does the parser handle our 50 MB exports?
<Answer>:   Yes. Median 3.2 s, peak memory 180 MB.
<Evidence>: `python prototype.py sample-50mb.csv` on Python 3.12.3, parser 2.4.1.
            Generated data with the same columns as our exports. 5 runs,
            2.9 to 3.5 s, all 412,000 rows read each time, no errors.
            Parsing on one CPU core takes most of the time.
<Meaning>:  Streaming is not needed at this size. Larger files were not tried.
```

For an idea the user will try, give the file to open or the command to run, the versions it ran on, what to try, the assumptions you made, and what the prototype leaves out. Then wait, and change the prototype when they ask. When they are done, list the rules and decisions they settled, because the later work starts from that list.

If a run was inconclusive or showed something unexpected, say so and say what would settle it. Do not turn it into a yes or a no.

## The code stays out of the codebase

Never copy or merge the prototype's code into the project, even when asked. It was written without tests and with little error handling. Production code is written again, with tests, using what the prototype showed.
