# Testing

**Test outcomes, not interactions. Replace dependencies with stubs and fakes. Do not use mocks.**

## Test doubles

Use these terms exactly:

- **Stub**: returns canned answers. Holds no logic. Example: a clock that always returns `2026-01-01T00:00:00Z`.
- **Fake**: a small working implementation. Examples: an in-memory repository, an `httptest` server, a temp directory.
- **Mock**: an object that verifies expected calls, such as `gomock` expectations, `testify/mock`, or `Mock.assert_called_with`. **Do not use mocks.**

A mock couples the test to the implementation. The test breaks on every refactor, and it passes when the real dependency would fail.

Choose in this order:

1. The real thing, when it is fast and deterministic: pure functions, in-memory structs, `tmp_path`, `t.TempDir()`.
2. A fake, for stateful dependencies: databases, queues, caches, HTTP services.
3. A stub, when you only need the dependency to return a value or an error.

### When the call is the outcome

Some behaviors exist only as a call: an email is sent, or an event is published. For these, use a recording fake. The fake stores what it received, and the test asserts on that stored state.

```go
type fakeMailer struct{ sent []Email }

func (f *fakeMailer) Send(_ context.Context, e Email) error {
	f.sent = append(f.sent, e)
	return nil
}

// assert: the user got exactly one welcome email
if diff := cmp.Diff([]Email{{To: "a@b.c", Template: "welcome"}}, mailer.sent); diff != "" {
	t.Errorf("sent emails mismatch (-want +got):\n%s", diff)
}
```

```python
class FakeMailer:
    def __init__(self):
        self.sent: list[Email] = []

    def send(self, email: Email) -> None:
        self.sent.append(email)

assert mailer.sent == [Email(to="a@b.c", template="welcome")]
```

Do not assert on call counts or argument lists through a mocking library.

## Practices

- Test behavior through the public API. Do not test private functions directly.
- Test one behavior per test. Name the test after the behavior: `TestTransfer_InsufficientFunds_ReturnsErrInsufficientFunds`, `test_transfer_rejects_insufficient_funds`.
- Structure each test as arrange, act, assert. Keep the act to one line.
- Prefer DAMP over DRY. A reader must understand a test without jumping to five helpers. Extract a helper only for setup noise, never for the assertion.
- Use table-driven or parametrized tests for input-output variations. Give every case a name.
- Make tests deterministic. Inject the clock, seed randomness, and never call the real network.
- Make every test own its data. No test depends on another test's side effects or on run order.
- See every new test fail once before you trust it.
- Keep unit tests fast, under ~100 ms each. Tests that need a real database, queue, or server belong in the `integration` kind.
- Use property tests or fuzz tests for parsers, encoders, and pure functions with large input spaces.
- Assert on error identity or type. Do not assert on error message text unless the message is the contract.
- Test the boundary where valid input becomes invalid: the last valid value and the first invalid one. Clearly valid and clearly invalid cases miss off-by-one bugs.

## Always and sometimes

Terms from Antithesis, used by property, stateful, and simulation tests:

- **always**: a property that must hold every time it is checked. One failure fails the test.
- **sometimes**: a state or event that must happen at least once across the run. Use it to prove the generated inputs reached the cases that matter.

A randomized test with `always` checks and no `sometimes` checks can pass while exercising only trivial inputs. For each randomized test, list the interesting states and confirm each one was reached:

- Python: call `hypothesis.event(...)` and run with `--hypothesis-show-statistics`, or count in a variable and assert after the run.
- Go: count in a map declared outside `rapid.Check`, then `t.Fatalf` after the run if a state is missing.

## Anti-patterns

| Anti-pattern | Do instead |
|---|---|
| Mock with call expectations | Stub or fake, and assert on the result or recorded state |
| Test that reaches into private fields or unexported functions | Test through the public API |
| Assert on log output to prove behavior | Assert on the return value or state change |
| Giant snapshot or golden file nobody reads | Assert on the fields that matter |
| Shared mutable fixture across tests | Fresh data per test |
| `time.Sleep` or `asyncio.sleep` to wait for work | Inject a clock, or sync on a channel or event |
| Test with no assertion, written only for coverage | Delete it, or assert on behavior |
| Catch-all `try/except` or `t.Skip` on error | Let the test fail |
| Test that still passes when the code under test is deleted | Rewrite it until it fails |
| Interface or wrapper added only to make mocking possible | Use a fake of the real boundary |

## Go

- Use the stdlib `testing` package. Use `testify/assert` or `require` only if the repo already does. Never add `testify/mock` or `gomock`.
- Write test doubles as hand-written structs that implement the consumer-side interface.
- Write table tests as a slice of named cases, and run each case with `t.Run(tc.name, ...)`. Call `t.Parallel()` when cases share no state.
- Mark helpers with `t.Helper()`. Register teardown with `t.Cleanup()`.
- Use `t.TempDir()` and `t.Setenv()`. From Go 1.24, use `t.Context()` and `t.Chdir()`. `t.Setenv` and `t.Chdir` cannot be used in parallel tests.
- Compare structs with `cmp.Diff(want, got)` from `github.com/google/go-cmp/cmp`. Print `(-want +got)`.
- Use `httptest.NewServer` as a fake for HTTP dependencies, and `httptest.NewRecorder` to test handlers.
- Use golden files under `testdata/` with an `-update` flag for large, stable outputs.
- Always run with `-race`.
- From Go 1.25, use `testing/synctest` for code that depends on time or goroutine scheduling.
- Write `FuzzXxx` tests for parsers and decoders. Commit interesting corpus entries under `testdata/fuzz/`.
- From Go 1.24, write benchmarks with `for b.Loop() { ... }` instead of `for i := 0; i < b.N; i++`.
- Use `package foo_test` (black-box) by default. Use `package foo` only when no public API can reach the behavior.

## Python

- Use pytest for all new tests. Do not write new `unittest.TestCase` classes.
- Use fixtures for setup, with the narrowest scope that works. Default to function scope. Put shared fixtures in `conftest.py`.
- Use `@pytest.mark.parametrize` with `ids=` or `pytest.param(..., id=...)` so failures name the case.
- Use `pytest.raises(ErrorType, match=...)` and `pytest.approx` for floats.
- Use `tmp_path`, `monkeypatch`, and `caplog`. Do not use `tmpdir`.
- Write stubs as plain functions or small classes. Inject them by parameter or with `monkeypatch.setattr`. Do not use `Mock` or `MagicMock`, and never call `assert_called*`.
- Control time with an injected clock, or with `time-machine` if the repo uses it.
- Use `pytest-asyncio` in strict mode, and mark async tests with `@pytest.mark.asyncio`.
- Use `hypothesis` for property tests on pure functions.
- Run with `--strict-markers`, and register every custom marker in `pyproject.toml`.
