---
name: swe
description: Write, test, and refactor Go and Python code to a clean-code and testing standard. Use when asked to write or change Go code, add or improve tests, write unit, integration, property, fuzz, or simulation tests, write a table-driven or pytest test, add fault injection or deterministic simulation, refactor or clean up a function, make code idiomatic, make a state machine explicit, or remove mocks from tests. Not for reviewing a PR or diff (use code-review).
---

# SWE

Write Go and Python that is clean, idiomatic, and tested through behavior. Work in one mode per invocation.

## Modes

- `write`: implement a change, and add unit tests for the new behavior.
- `refactor`: improve structure without changing behavior.
- `unit`: add or improve fast, in-process tests. Includes table-driven, parametrized, property, and fuzz tests. **Default when the user asks for tests without naming a kind.**
- `integration`: test against real dependencies: database, queue, HTTP server, filesystem.
- `simulation`: deterministic simulation with fault injection, for concurrent, distributed, or retrying code.

Infer the mode from the request. Ask only when the request fits two modes. In the three test modes, do not change production code unless a test exposes a bug. Report the bug first.

## Gotchas

- No mocks. Replace dependencies with stubs or fakes and assert on outcomes. Never assert on which calls were made. Read `references/testing.md` for the vocabulary before you write a test double.
- The repo may already use `gomock`, `mockery`, `testify/mock`, or `unittest.mock` with `assert_called_with`. Do not copy that pattern into new tests. Write a small hand-written fake. Leave existing mock-based tests alone unless the user asks you to migrate them.
- Check the `go` directive in `go.mod` before using version-gated features: per-iteration loop variables (1.22), `t.Context()`, `t.Chdir()`, and `b.Loop()` (1.24), and `testing/synctest` (1.25).
- Define Go interfaces in the package that consumes them, not next to the implementation. A producer-side interface with one implementation exists only to enable mocking. Delete it.
- A test you never saw fail proves nothing. Break the code under test once per new test, confirm the test goes red, then restore the code.
- Python: use `tmp_path`, not `tmpdir`. Use `monkeypatch.setenv`, not direct `os.environ` mutation, which leaks into other tests.
- A property or simulation test can pass without reaching the interesting states. Prove the states were reached (see `references/testing.md`, "always and sometimes").
- An integration run that skipped because Docker or the database was unavailable did not pass. Report it as not run.
- A failing simulation seed that does not replay means nondeterminism leaked in. Look for Go map iteration order, Python set order under `PYTHONHASHSEED`, the wall clock, real goroutine or thread scheduling, and real network calls.
- `refactor` with no tests covering the code is a rewrite. Add characterization tests that pin current behavior first, including behavior that looks wrong.

## Workflow

- [ ] Read the repo conventions: `AGENTS.md`, `go.mod`, `.golangci.yml`, `pyproject.toml` (`[tool.pytest.ini_options]`, `[tool.ruff]`), and the nearest `conftest.py`. Where they conflict with this skill's references, follow the repo.
- [ ] Load the rules for the mode (below).
- [ ] Do the work for the current mode only.
- [ ] Validate (below). Fix and rerun until everything passes.
- [ ] Report what changed, which checks ran, and which checks could not run.

## Load rules

| Mode | Read |
|---|---|
| `write`, `refactor` | `references/clean-code.md`, plus `references/testing.md` when adding tests |
| `unit` | `references/testing.md` |
| `integration` | `references/testing.md`, `references/integration.md` |
| `simulation` | `references/testing.md`, `references/simulation.md`, `references/clean-code.md` ("Assertions") |

In every mode:

- Go files: also read `references/go.md`.
- Code with a status or state field, related booleans, or transitions spread across files: also read `references/state-machines.md`.

## Mode: write

1. Find the smallest change that delivers the behavior. Follow the patterns already in the package.
2. Write the code to the loaded rules.
3. Add unit tests for the new behavior and for each new error path. Suggest `integration` or `simulation` when unit tests cannot reach the risk.

## Mode: refactor

1. Run the tests. If they fail before you start, stop and report.
2. If coverage is missing, add characterization tests first.
3. Change structure in small steps. Run the tests after each step.
4. Do not change public signatures, behavior, or error types unless the user asks.

## Mode: unit

1. Read the code under test. List the behaviors: inputs to outputs, error paths, and the boundary where valid input becomes invalid.
2. Write one test per behavior through the public API.
3. Add a property or fuzz test for parsers, encoders, and pure functions with large input spaces.
4. Break the code once per new test and confirm the test fails. Restore the code.

## Mode: integration

1. List what unit tests cannot cover: queries against the real schema, wire formats, migrations, timeouts and retries against a real server.
2. Write one test per risk, isolated from every other test.
3. Keep integration tests out of the default unit run.

## Mode: simulation

1. Find every source of nondeterminism and put it behind a seam the test controls.
2. Build the simulator loop with fault-injecting fakes.
3. Write `always` invariants and `sometimes` targets. Check both.
4. Run many seeds. Replay one failing seed until the bug is fixed.

## Validate

Prefer the repo's own commands from its `Makefile`, `justfile`, `Taskfile`, or CI config. Otherwise run:

| Mode | Go | Python |
|---|---|---|
| all | `gofmt -l .` (expect no output), `go vet ./...`, `golangci-lint run` if installed | `ruff check`, `ruff format --check` |
| `write`, `refactor`, `unit` | `go test -race ./...` | `pytest -q` |
| `integration` | `go test -race -tags integration ./...` | `pytest -q -m integration` |
| `simulation` | `go test -race -run Sim ./...`, then the long seed run from `references/simulation.md` | `pytest -q -k sim`, then the long seed run |

Prefix Python commands with `uv run` when `uv.lock` exists. If a tool is not installed, say so in the report. Do not claim a check passed when it did not run.
