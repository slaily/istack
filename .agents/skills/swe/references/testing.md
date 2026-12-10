# Testing

Load when writing any test. Go tool names live in `go.md`.

## Principles

- Test outcomes, not interactions.
- Replace dependencies with stubs and fakes. Never use mocks.
- A test is isolated, deterministic, fast, readable, behavioral, structure-insensitive, specific, and predictive. Trade speed for predictiveness on purpose.
- Push each test to the smallest size and scope that catches the bug.
- Only a behavior change should require editing an existing test.

## Best practices

- Aim for about 80% unit, 15% integration, 5% end-to-end tests.
- Small tests use one process: no sleep, no I/O, no network.
- When a large test catches a bug, add the small test that would have caught it.
- Use the real dependency when it is fast and deterministic; else a fake; else a stub.
- A stub returns canned answers. A fake is a small working implementation. A mock verifies calls.
- Make fakes honor the real contract: same errors, ordering, and limits.
- Run one contract test suite against both the fake and the real implementation.
- Inject doubles through a constructor or function parameter.
- When the call is the outcome (email sent, event published), use a recording fake and assert on what it stored.
- Test through the public API.
- Write one test per behavior and name it after the behavior.
- Structure each test as given, when, then, with one "when".
- Write expected values as literals.
- Use named table or parametrized cases for input-output variations.
- Show expected value, actual value, and inputs in failure messages.
- Assert on error identity or type.
- Test the last valid value and the first invalid one.
- Give every test its own data.
- Inject the clock and seed randomness.
- See every new test fail once before trusting it.
- Use property tests for parsers, encoders, data structures, and pure functions with large input spaces.
- Prefer model-based (matches a simple reference) and metamorphic (related inputs give related outputs) properties; add postconditions, invariants, and inductive properties where they fit.
- Keep the shrunk failing input as a regression test.
- In randomized tests, check `always` properties at every step and `sometimes` targets once per run: count interesting states and fail if one was never reached.
- Fix flaky tests at the cause: shared state, real time, unseeded randomness, unbounded waits, order dependence.
- Quarantine a flaky test only with an owner and a ticket.

## Anti-patterns

- Mock with call expectations → stub or fake, assert on the result or recorded state.
- Fake never checked against the real implementation → shared contract test suite.
- Interface added only to enable mocking → fake the real boundary.
- Patching globals → add a seam.
- Testing private functions or fields → test through the public API.
- One test per method → one test per behavior.
- Loops, conditionals, or computed expected values in a test → literal values, one case per row.
- Helpers that hide the assertion → keep the assertion in the test.
- Asserting on error message text → assert on error type or identity.
- Asserting on logs to prove behavior → assert on the return value or state.
- Giant snapshot nobody reads → assert on the fields that matter.
- Shared mutable fixture → fresh data per test.
- Sleeping to wait → inject a clock or wait on an event with a timeout.
- Randomized test with only `always` checks → add `sometimes` targets.
- Retrying a flaky test → fix the nondeterminism.
- Catching every error or skipping on error → let the test fail.
- Test written for coverage, with no real assertion → delete it or assert on behavior.
- Test that passes when the code under test is deleted → rewrite it.
- Tests that break on refactor → they check structure; test behavior.
