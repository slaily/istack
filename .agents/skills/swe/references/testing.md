# Testing

Language-agnostic rules for every test kind. Tool names for each language live in `go.md` and `python.md`.

**Test outcomes, not interactions. Replace dependencies with stubs and fakes. Do not use mocks.**

Sources: Kent Beck's Test Desiderata, *Software Engineering at Google* (chapters 11–13), John Hughes's *How to Specify It!*, Antithesis.

## The quality bar

Judge every test against Kent Beck's Test Desiderata. A good test is:

| Property | Meaning |
|---|---|
| Isolated | Same result in any run order |
| Composable | Dimensions of variation are tested separately and combine |
| Deterministic | Same result when nothing changes |
| Fast | Runs in milliseconds |
| Writable | Cheap to write relative to the code under test |
| Readable | The reason for the test is obvious |
| Behavioral | Fails when behavior changes |
| Structure-insensitive | Passes when only structure changes |
| Automated | Runs without a human |
| Specific | A failure points at the cause |
| Predictive | Passing means the code can ship |
| Inspiring | Passing builds confidence |

The properties trade off: more predictive tests are usually slower. Choose the trade-off on purpose, per test kind.

## Size and scope

Size and scope are separate choices (Google):

- **Size** is what the test may use. Small: one process, no sleep, no I/O, no network. Medium: localhost only. Large: several machines.
- **Scope** is how much code the test covers. Unit: one behavior of one unit. Integration: a few components. End-to-end: the whole system.

Aim for roughly 80% unit, 15% integration, 5% end-to-end by count. Push each test to the smallest size and scope that can catch the bug. When a large test catches a bug no small test covers, add the small test.

## Test doubles

Use these terms exactly:

- **Stub**: returns canned answers. Holds no logic.
- **Fake**: a small working implementation: an in-memory repository, a local HTTP server, a temp directory.
- **Mock**: an object that verifies expected calls. **Do not use mocks.**

A mock couples the test to the implementation. It breaks on every refactor and passes when the real dependency would fail.

Choose in this order:

1. The real implementation, when it is fast, deterministic, and has simple dependencies.
2. A fake, for stateful dependencies: databases, queues, caches, HTTP services.
3. A stub, when the test only needs the dependency to return a value or an error.

Rules for fakes:

- A fake must honor the real contract: same errors, same ordering, same limits. An unfaithful fake hides bugs.
- Test the fake and the real implementation with one shared contract test suite. Run it against the real implementation as an integration test.
- Inject doubles through a seam: a constructor parameter or a function argument. Do not patch globals when a seam can be added.

### When the call is the outcome

Some behaviors exist only as a call: an email is sent, an event is published. Use a recording fake. The fake stores what it received, and the test asserts on that stored list, like any other state:

```
mailer = FakeMailer()            # send(email) appends to mailer.sent
signup(user, mailer)
expect mailer.sent == [Email(to=user.email, template="welcome")]
```

Do not assert on call counts or argument lists through a mocking library.

## Writing a test

- Test behavior through the public API. Do not test private functions.
- Write one test per behavior, not one per method. Name the test after the behavior: "transfer rejects insufficient funds".
- Structure each test as given, when, then. Use one "when" per test.
- Put no logic in tests: no loops, no conditionals, no computed expected values. Write expected values as literals.
- Prefer DAMP over DRY. A reader must understand a test without jumping to helpers. Extract a helper only for setup noise, never for the assertion.
- Use table-driven or parametrized cases for input-output variations. Name every case.
- Make failure messages show the expected value, the actual value, and the inputs.
- Assert on error identity or type. Do not assert on message text unless the message is the contract.
- Test the boundary where valid input becomes invalid: the last valid value and the first invalid one.
- Make every test own its data. No test depends on another test's side effects or on run order.
- Inject the clock, seed randomness, and never call the real network in a small test.
- See every new test fail once before you trust it.
- Write tests that stay unchanged. Only a behavior change should require editing an existing test. A refactor that breaks tests means the tests check structure.

## Property-based tests

Use properties for parsers, encoders, data structures, and pure functions with large input spaces. Choose properties from these five kinds (Hughes):

| Kind | Checks | Example |
|---|---|---|
| Invariant | The output stays valid | A sorted list is ordered |
| Postcondition | The result relates to the input | Looking up a key right after inserting it returns the inserted value |
| Metamorphic | Related inputs give related outputs | Adding a filter never returns more rows |
| Inductive | Small cases build up to all cases | Holds for empty, and still holds after one insert |
| Model-based | The result matches a simple reference model | A cache returns what a plain map returns |

Prefer model-based and metamorphic properties. Invariant properties alone miss many bugs. Let the tool shrink a failing input to the smallest case, and keep that case as a fixed regression test.

## Always and sometimes

Terms from Antithesis, used by property, stateful, and simulation tests:

- **always**: a property that must hold every time it is checked. One failure fails the test.
- **sometimes**: a state or event that must happen at least once across the run.

A randomized test with `always` checks and no `sometimes` checks can pass while exercising only trivial inputs. For each randomized test, list the interesting states, count them during the run, and fail after the run if a state was never reached. The language files show the tool support.

## Flaky tests

- A flaky test destroys trust in the whole suite. Near 1% flakiness, a suite loses most of its value.
- Fix the cause: shared state, real time, unseeded randomness, unbounded waits, order dependence.
- Do not add retries to hide flakiness. A retry trades CPU time for engineering time and keeps the bug.
- Quarantine a flaky test only with an owner and a ticket.

## Coverage

Coverage shows untested code. It does not show tested behavior. Do not write tests to raise a percentage. A test that passes when the code under test is deleted adds coverage and no value.

## Anti-patterns

| Anti-pattern | Do instead |
|---|---|
| Mock with call expectations | Stub or fake, and assert on the result or recorded state |
| Fake never checked against the real implementation | Run a shared contract test suite against both |
| Test that reaches into private fields or functions | Test through the public API |
| Logic, loops, or computed expected values in a test | Literal expected values, one case per row |
| Assert on log output to prove behavior | Assert on the return value or state change |
| Giant snapshot nobody reads | Assert on the fields that matter |
| Shared mutable fixture across tests | Fresh data per test |
| Sleeping to wait for work | Inject a clock, or wait on an event with a timeout |
| Test with no assertion, written for coverage | Delete it, or assert on behavior |
| Catching every error in a test, or skipping on error | Let the test fail |
| Retrying a flaky test | Fix the nondeterminism |
| Interface or wrapper added only to make mocking possible | Use a fake of the real boundary |
