# Testing

Load when writing any test. Go tools live in `go.md`.

## Principles

- Test outcomes through the public API, not implementation details.
- Push each test to the smallest size and scope that catches the bug.
- Only a behavior change should require editing an existing test.

## Best practices

- Choose doubles in order: the real dependency if fast and deterministic, else a fake (small working implementation), else a stub (canned answers).
- Make fakes honor the real contract: same errors, ordering, and limits. Run one contract test suite against both the fake and the real implementation.
- When the call is the outcome (email sent, event published), use a recording fake and assert on what it stored.
- Write one test per behavior, named after the behavior.
- Write expected values as literals.
- Test the last valid value and the first invalid one.
- Give every test its own data. Inject the clock and seed randomness.
- When a large test catches a bug, add the small test that would have caught it.
- Use property tests for parsers, encoders, data structures, and pure functions. Prefer model-based (matches a simple reference) and metamorphic (related inputs give related outputs) properties. Keep the shrunk failing input as a regression test.
- In randomized tests, check `always` properties at every step and `sometimes` targets per run: count interesting states and fail if one was never reached.
- Fix flaky tests at the cause: shared state, real time, unseeded randomness, unbounded waits, order dependence. Quarantine only with an owner and a ticket.

## Anti-patterns

- Interface or wrapper added only to enable mocking → fake the real boundary.
- Patching globals → add a seam.
- Loops, conditionals, or computed expected values in a test → literal values, one case per row.
- Helper that hides the assertion → keep the assertion in the test.
- Asserting on error message text or log output → assert on error type, return value, or state.
- Giant snapshot → assert on the fields that matter.
- Sleeping to wait → inject a clock or wait on an event with a timeout.
- Retrying a flaky test → fix the nondeterminism.
- Test that passes when the code under test is deleted, or exists only for coverage → rewrite or delete it.
