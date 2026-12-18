---
name: design-component
description: Names the modules and functions of one feature, so that the tests and the code can be written separately. Use after the acceptance rules are approved.
disable-model-invocation: true
---

# Design the modules for one feature

Write a short module note that fixes the shape of the code for one approved feature. A test writer and a code writer work from it at the same time and never see each other's work. The test writer does not open production code, so every name a test needs from that code must be in the note. The code writer decides how the code works inside.

Write the note and your replies in the user's language, headings included. Names and signatures follow the project's own style.

## Terms

- **Test seam**: a place where a test plugs in, calls the system and observes the result.
- **Fake**: a replacement for a dependency, controlled by a test.

## Before you design

Read the code the feature will touch, including the callers of every function you plan to change. Where things live, how they are named and how errors reach callers are facts to find in the repo, not questions for the user.

## Shape the modules

If the change fits in existing functions, add no module; the note holds only the signatures, errors and test seam. Otherwise compare two different shapes and write only the one you choose: the one in which callers need to know the least, each piece of data has one owner, and there is one way to do each task.

- Prefer a few modules that each do a lot behind a small interface.
- Pass dependencies in, with one method for each operation, so that a fake needs no branching.

## Remove what is not needed

Apply this to every new module and fake. Keep what the project's coding standard requires.

| Remove | When |
|---|---|
| A module | Its callers could call what is underneath just as easily, so it only passes calls along. Keep it when several callers would otherwise repeat its logic. |
| An interface for a dependency | It will not have two implementations, usually the real one and a fake. |
| A fake | A test can run the thing for real: the project's own in-process modules, and a database or file system the project's tests already run. Fake only a third-party service, another service over the network, time or randomness. |
| A fake clock or similar | A value is enough, such as a `now` argument. |
| A public function or parameter | It exists only so that a test can look inside a module. |

## Choose the test seams

Use the smallest seam that still shows the behaviour: a module's interface for a component test, the running system for an end-to-end test. A test observes only what is returned, what is raised and what a fake received. Give every rule and abuse case in the acceptance file a seam; if none can test one, say so in the note.

## Write the note

Save it under `.cunk/`, not in the codebase. Include:

- Each new or changed module: its path, public signatures, the fields of the types they take and return, and its errors.
- Each module the feature removes, and what its callers use instead.
- Each dependency: its methods, and what each returns or raises in every case the module relies on. A fake and the real implementation behave the same.
- Unchanged production code that a test has to use, such as an existing type it must construct.
- Each test seam and its fakes. For the running system, give the route, command or screen element, and how to set up the starting data.
- Which seam tests each rule and abuse case, in domain words without IDs.

Leave out how the code works inside, and behaviour the acceptance file already states.

## Examples

A feature:

> ## Module note: coupon redemption
>
> `shop/redemptions.py` (new)
> - `redeem(user_id: str, code: str, now: datetime, coupons: CouponStore) -> Discount`
> - `Discount(percent: int)`
> - Raises `UnknownCode`, `ExpiredCode`, `AlreadyUsed`, defined here.
> - `CouponStore`, defined here:
>   - `find(code: str) -> Coupon | None`
>   - `claim(code: str, user_id: str) -> bool`: true the first time for this code and user, false after that.
> - `Coupon(code: str, percent: int, expires_at: datetime)`
>
> `shop/orders.py` (changed)
> - `place_order(cart: Cart, discount: Discount | None = None) -> Order`. `discount` is new, and existing callers still work.
> - Existing types here: `Cart(lines: list[Line])`, `Line(price_cents: int, qty: int)`, `Order(total_cents: int)`.
>
> Test seams
> 1. `redeem`, with a fake `CouponStore`.
> 2. `place_order`, no fakes.
> 3. The running system: `POST /redemptions {"code": str}` as a signed-in user. Answers 200 `{"percent": int}`, 404 unknown code, 409 already used, 410 expired. Starting data: a row in `coupons(code, percent, expires_at)`.
>
> Rules
> - A coupon takes its percentage off the order: seams 1, 2, 3.
> - A user can use a code once: seam 1.

A small change:

> ## Module note: free shipping from 50
>
> `shipping_fee(subtotal_cents: int) -> int` in `shop/shipping.py` changes behaviour. Its signature stays the same and it raises no errors.
>
> Test seam: call `shipping_fee`, no fakes.

## Check the note

1. For each example in the acceptance file, work out the test's setup, call and expected result from only the note, the acceptance file and the existing tests. Add whatever is missing.
2. Remove each line of the note that no test or caller needs.

## Report

Do not wait for approval; the tests and the code start from the note. Ask the user only when the coding standard conflicts with the architecture note, or when an interface change breaks existing callers; name the callers, and read `../core-interview/SKILL.md` to ask.

Reply with the path of the note, the new and changed signatures and test seams, choices the user may care about and what you assumed, and the rules no seam can test and gaps in the acceptance file.
