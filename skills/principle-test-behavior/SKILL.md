---
name: principle-test-behavior
description: Keeps tests tied to what the caller sees and not to how the code does it. Use when writing, changing or judging a test, or when a test breaks although nothing the user sees has changed.
---

# Test behaviour, not the implementation

Check each test that you write, change or judge with two imagined edits to the code:

1. **Break the behaviour**, for example with a wrong value or a skipped effect. The test must fail.
2. **Change only the internals**, for example by keeping the same data in another structure. The test must still pass.

Write to the user in their language.
