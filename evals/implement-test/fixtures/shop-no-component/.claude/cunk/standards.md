# Coding standards

- Type hints on public functions. Dataclasses for results.
- No module-level state; dependencies (stores, clock) are passed in.
- Time comes from an injected clock with `now() -> float` (seconds); never call `time.time()` in logic.
