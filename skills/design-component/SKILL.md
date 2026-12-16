---
name: design-component
description: Fixes the module names, function signatures, errors, and test seams for one approved feature in a short module note, so that the tests and the code can be written separately at the same time. Use after gate 1, before the tests and the code are written.
disable-model-invocation: true
---

# Design the modules for one feature

Write the module note for one approved feature. A test writer and a code writer work from it at the same time, and neither sees the other's work. The test writer never opens production code, so every name a test needs from that code must be in the note. The code writer decides how the code works inside.

Write the note and your replies in the user's language, headings and labels included. Names and signatures follow the project's own programming language and style.

Terms used below:

- **Module**: a function, class, file or package that has an interface and code behind it.
- **Interface**: everything a caller must know to use a module, such as its import path, signatures, return values, errors and any required order of calls.
- **Test seam**: a place where a test calls the system and observes the result.
- **Dependency**: something a module is given and calls. A **fake** is a replacement for a dependency that a test controls.

## Read first

- The approved acceptance file, and the architecture note if there is one. Look under `.cunk/` or where the user kept them. With no acceptance file, work from the user's description of the feature.
- `.claude/cunk/standards.md`. Follow its code structure, such as layers and dependency direction, and do not propose a different one. If the file is missing, infer the conventions from the repo.
- `.claude/cunk/test.md`, or the existing tests if it is missing, to learn which kinds of test the project writes and what they can run for real.
- The code the feature will touch, and the callers of every function you plan to change. Where things live, how they are named and how errors are passed to callers are facts to find, not questions for the user.

## Shape the modules

If the change fits in existing functions, add no module. Go to the test seams and write a short note. That note holds only the signatures, the errors and the test seam. It has no processing steps and no copied acceptance examples.

Otherwise, compare two different shapes before you choose one. Choose the shape in which callers need to know the least, each piece of data has one owner, and there is one way to do each task. Write only the chosen shape in the note.

- Prefer a few modules that each do a lot of work behind a small interface. Look for functions you can remove, parameters you can simplify, and work a caller does that the module could do.
- Pass dependencies in. A module that creates its own client or connection cannot be given a fake.
- Prefer returning a result to changing an object the caller passed in.
- Give a dependency one method for each operation instead of one general method, so that a fake needs no branching.
- If the design needs the same workaround in several places, change the shape instead.

## Remove what is not needed

Apply these to every new module and every fake. Where `standards.md` requires a layer or an interface, keep it.

- Imagine deleting the module. If its callers could call what is underneath just as easily, it only passes calls along, so remove it. If several callers would have to repeat its logic, keep it.
- Define an interface for a dependency only when it will have at least two implementations, usually the real one and a fake.
- Fake only what a test cannot or should not run for real, such as a third-party service, another service over the network, time or randomness. For a database or file system, use what the project's tests already run. Call the project's own in-process modules for real.
- Pass a value when a value is enough. A `now` argument needs no fake clock.
- Do not add a public function or parameter only so that a test can look inside a module.

## Choose the test seams

Use the smallest seam that still shows the behaviour: a module's interface for a component test, the running system for an end-to-end test. Use as few seams as will cover the feature. A test observes through the seam, by what is returned, what is raised and what a fake received.

Give every rule and abuse case in the acceptance file a seam. If none can test one, say so in the note. Never edit the acceptance file.

## Write the note

Save it under `.cunk/` and never commit it. Include:

- Each new or changed module: its path, public signatures, the fields of the types they take and return, and its errors.
- Each module the feature removes, and what its callers use instead.
- Each dependency: its methods, and what each returns or raises in every case the module relies on. The fake and the real implementation must behave the same.
- Unchanged production code that a test has to use, such as an existing type it must construct.
- Each test seam and its fakes. For the running system, give the route, command or screen element a test uses, and how to set up the starting data if the existing tests do not show it. Copy the parts of the architecture note that a test needs, because the test writer may not see that note.
- Which seam tests each rule and abuse case, described in domain words without IDs.

Leave out how the code works inside: steps of logic, private functions, algorithms, retry or timing formulas, internal data layout and wiring. Do not repeat behaviour that the acceptance file already states.

<example>
A feature:

## Module note: coupon redemption
Conventions: from `standards.md`.

`shop/redemptions.py` (new)
- `redeem(user_id: str, code: str, now: datetime, coupons: CouponStore) -> Discount`
- `Discount(percent: int)`
- Raises `UnknownCode`, `ExpiredCode`, `AlreadyUsed`, defined here.
- `CouponStore`, defined here:
  - `find(code: str) -> Coupon | None`
  - `claim(code: str, user_id: str) -> bool`: true the first time for this code and user, false after that.
- `Coupon(code: str, percent: int, expires_at: datetime)`

`shop/orders.py` (changed)
- `place_order(cart: Cart, discount: Discount | None = None) -> Order`. `discount` is new, and existing callers still work.
- Existing types here: `Cart(lines: list[Line])`, `Line(price_cents: int, qty: int)`, `Order(total_cents: int)`.

Test seams
1. `redeem`, with a fake `CouponStore`.
2. `place_order`, no fakes.
3. The running system: `POST /redemptions {"code": str}` as a signed-in user. Answers 200 `{"percent": int}`, 404 unknown code, 409 already used, 410 expired. Starting data: a row in `coupons(code, percent, expires_at)`.

Rules
- A coupon takes its percentage off the order: 1, 2, 3.
- A user can use a code once: 1.
- A code is refused from its expiry time on: 1.
</example>

<example>
A small change:

## Module note: free shipping from 50
Conventions inferred from the repo.

`shipping_fee(subtotal_cents: int) -> int` in `shop/shipping.py` changes behaviour. Its signature stays the same and it raises no errors.

Test seam: call `shipping_fee`, no fakes.
</example>

## Check the note

1. For each example in the acceptance file, work out the test's setup, call and expected result using only the note, the acceptance file and the existing tests. Add whatever is missing.
2. For each line of the note, name the test or the caller that needs it. Remove the lines that none needs.

## When to ask

Ask the user in two cases only:

- `standards.md` conflicts with the approved architecture note.
- A change to an interface breaks existing callers. Name the callers.

To ask, read `../core-interview/SKILL.md` and follow it. Decide everything else yourself.

## Report

Do not ask the user to approve the signatures or test seams, and do not wait. The next step is writing the tests and the code. Reply with:

- The path of the note.
- The new and changed signatures, and the test seams.
- Choices the user may care about, and anything you assumed, such as inferred conventions.
- Rules that no seam can test, and gaps you found in the acceptance file.

Write no code or tests, even when asked. Say that they come in the next steps.
