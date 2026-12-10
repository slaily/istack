# Python

Load when the task touches Python files. Rules live in `clean-code.md`, `testing.md`, `integration.md`, and `simulation.md`. This file maps them to Python tools. The repo's own `pyproject.toml` settings override these.

## Assertions

- Raise an explicit exception for invariant checks in production code. `assert` statements vanish under `python -O`.

## Unit

- Use pytest for all new tests. Do not write new `unittest.TestCase` classes.
- Use fixtures for setup, with the narrowest scope that works. Default to function scope. Put shared fixtures in `conftest.py`.
- Use `@pytest.mark.parametrize` with `ids=` or `pytest.param(..., id=...)` so failures name the case.
- Use `pytest.raises(ErrorType, match=...)`, and `pytest.approx` for floats.
- Use `tmp_path`, not `tmpdir`. Use `monkeypatch.setenv`, not direct `os.environ` mutation, which leaks into other tests. Use `caplog` only when the log line is the contract.
- Write stubs and fakes as plain functions or small classes. Inject them by parameter. Use `monkeypatch.setattr` only when no seam exists. Do not use `Mock` or `MagicMock`, and never call `assert_called*`. A recording fake appends to a list attribute.
- Control time with an injected clock, or with `time-machine` if the repo uses it.
- Use `pytest-asyncio` in strict mode, and mark async tests with `@pytest.mark.asyncio`.
- Use `hypothesis` for property tests. Use `hypothesis.stateful.RuleBasedStateMachine` with `@rule`, `@precondition`, and `@invariant` for stateful tests, and expose it with `TestX = XMachine.TestCase`.
- Prove `sometimes` targets: call `hypothesis.event(...)` and run with `--hypothesis-show-statistics`, or count in a variable and assert after the run.
- Run with `--strict-markers`, and register every custom marker in `pyproject.toml`.

## Integration

- Mark tests with `@pytest.mark.integration`. Register the marker and add `-m "not integration"` to `addopts` so the default run skips them. Run with `pytest -m integration`.
- Use `testcontainers-python` when the repo has no other setup. Start containers in `conftest.py` fixtures with `scope="session"`, and create per-test data in function-scoped fixtures.
- For async code, use the same event loop policy the application uses.

## Simulation

- Run the simulated system on one event loop with a virtual clock. Do not start threads in simulated code.
- Use `random.Random(seed)`, never the module-level `random`.
- Do not let set iteration order drive the simulation. String hashing changes with `PYTHONHASHSEED`. Sort first.
- Read the seed count from a `--sim-seeds` option in `conftest.py`, or use Hypothesis `@settings(max_examples=...)` when Hypothesis drives the workload. Run with `pytest -q -k sim`.
