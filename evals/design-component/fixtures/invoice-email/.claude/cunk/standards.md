# Coding standards

- CommonJS modules. Routes stay thin: parse input, call a service in `src/services/`, map the result to HTTP.
- Business logic lives in `src/services/<area>.js` and takes its dependencies as arguments (no `require` of db or network clients inside a service).
- Tests use `node:test` and hand-written fakes; no mocking libraries.
- Time comes from an injected `clock` with `now()`, never `Date.now()` in services.
