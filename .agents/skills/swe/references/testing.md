# Testing

Load when writing any test. Go tools live in `go.md`.

## Scope

- Test outcomes through the public API, not implementation details.
- Push each test to the smallest size and scope that catches the bug.
- When a large test catches a bug, add the small test that would have caught it.
- Only a behavior change should require editing an existing test.
- Avoid: test that passes when the code under test is deleted, or exists only for coverage → rewrite or delete it.

## Doubles

- Choose doubles in order: the real dependency if fast and deterministic, else a fake (small working implementation), else a stub (canned answers).
- Make fakes honor the real contract: same errors, ordering, and limits. Run one contract test suite against both the fake and the real implementation.
- When the call is the outcome (email sent, event published), use a recording fake and assert on what it stored.
- Avoid: mocks, or asserting on which calls were made → stub or fake, and assert on outcomes.
- Avoid: interface or wrapper added only to enable mocking → fake the real boundary.
- Avoid: patching globals → add a seam.

## Writing tests

- Write one test per behavior, named after the behavior.
- Write expected values as literals.
- Test the last valid value and the first invalid one.
- Give every test its own data.
- Avoid: loops, conditionals, or computed expected values in a test → literal values, one case per row.
- Avoid: helper that hides the assertion → keep the assertion in the test.
- Avoid: asserting on error message text or log output → assert on error type, return value, or state.
- Avoid: giant snapshot → assert on the fields that matter.

## Property tests

- Use property tests for parsers, encoders, data structures, and pure functions.
- Prefer model-based (matches a simple reference) and metamorphic (related inputs give related outputs) properties.
- Keep the shrunk failing input as a regression test.
- In randomized tests, check `always` properties at every step and `sometimes` targets per run: count interesting states and fail if one was never reached.

## Flaky tests

- Inject the clock and seed randomness.
- Fix flaky tests at the cause: shared state, real time, unseeded randomness, unbounded waits, order dependence.
- Quarantine a flaky test only with an owner and a ticket.
- Avoid: sleeping to wait → inject a clock or wait on an event with a timeout.
- Avoid: retrying a flaky test → fix the nondeterminism.
