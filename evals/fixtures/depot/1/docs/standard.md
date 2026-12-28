# Code standard

Applies to all Go code in this repository. Section 8 says what does not apply to older packages.

## 1. Packages

- 1.1 `core` holds the types and rules of a pick-up point. It imports no other package of this repository.
- 1.2 `app` holds the use cases. It imports `core` only, and reaches files, mail and time through the interfaces in `app/ports.go`.
- 1.3 `infra` implements those interfaces. `api` and `worker` call `app`. Only `cmd` puts them together.

## 2. API

- 2.1 A handler reads the request, calls one use case and writes the answer. It holds no business rule, such as a price.
- 2.2 Every answer with an error has the form `{"error": "..."}`.

## 3. Style

- 3.1 Every exported name has a comment.
- 3.2 An amount of money is an integer number of cents. A float never holds money.

## 4. Security

- 4.1 Every route except `/healthz` checks the token of the caller.
- 4.2 A customer sees only their own parcels. Staff see all of them.
- 4.3 Text from a request never becomes part of a file path without a check.

## 5. Errors

- 5.1 No error is dropped. A function returns it, or logs it with the parcel code when nobody can act on it.
- 5.2 An error from another package is wrapped with what was being done.
- 5.3 A use case reports success only after its event is in the journal.

## 6. Jobs

- 6.1 A job can run twice in a row without doing harm, because the machine is switched off at night and jobs run again at start.

## 7. Tests

- 7.1 Every use case in `app` has a test.

## 8. Older packages

`internal/carrier` is older than this standard. Sections 1, 3 and 7 do not apply to it until it is replaced (DP-60). Sections 4 and 5 do.
