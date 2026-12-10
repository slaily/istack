---
name: swe
description: Write, test, and refactor Go and Python code to a clean-code and testing standard. Use when asked to write or change Go code, add or improve tests, write unit, integration, property, fuzz, or simulation tests, write a table-driven or pytest test, add fault injection or deterministic simulation, refactor or clean up a function, make code idiomatic, make a state machine explicit, or remove mocks from tests. Not for reviewing a PR or diff (use code-review).
---

# SWE

Write Go and Python that is clean, idiomatic, and tested through behavior.

## Gotchas

- No mocks. Replace dependencies with stubs or fakes and assert on outcomes. Never assert on which calls were made. Read `references/testing.md` for the vocabulary before you write a test double.
- The repo may already use `gomock`, `mockery`, `testify/mock`, or `unittest.mock` with `assert_called_with`. Do not copy that pattern into new tests. Write a small hand-written fake. Leave existing mock-based tests alone unless the user asks you to migrate them.
- Check the `go` directive in `go.mod` before using version-gated features: per-iteration loop variables (1.22), `t.Context()`, `t.Chdir()`, and `b.Loop()` (1.24), and `testing/synctest` (1.25).
- Define Go interfaces in the package that consumes them, not next to the implementation. A producer-side interface with one implementation exists only to enable mocking. Delete it.
- A test you never saw fail proves nothing. Break the code under test once per new test, confirm the test goes red, then restore the code.
- Python: use `tmp_path`, not `tmpdir`. Use `monkeypatch.setenv`, not direct `os.environ` mutation, which leaks into other tests.
- A property or simulation test can pass without reaching the interesting states. Prove the states were reached (see `references/testing.md`, "Always and sometimes").
- An integration run that skipped because Docker or the database was unavailable did not pass. Report it as not run.
- A failing simulation seed that does not replay means nondeterminism leaked in. Look for Go map iteration order, Python set order under `PYTHONHASHSEED`, the wall clock, real goroutine or thread scheduling, and real network calls.

## Workflow

- [ ] Read the repo conventions: `AGENTS.md`, `go.mod`, `.golangci.yml`, `pyproject.toml` (`[tool.pytest.ini_options]`, `[tool.ruff]`), and the nearest `conftest.py`. Where they conflict with this skill's references, follow the repo.
- [ ] Load the references the task needs (below).
- [ ] Do the task. Follow the rules by task (below).
- [ ] Validate (below). Fix and rerun until everything passes.
- [ ] Report what changed, which checks ran, and which checks could not run.

## Load references

- Any code change: `references/clean-code.md`.
- Go files: `references/go.md`.
- Status or state fields, related booleans, or transitions spread across files: `references/state-machines.md`.
- Writing tests: `references/testing.md`, plus the file for the test kind:

| Test kind | Use when | Also read |
|---|---|---|
| `unit` (default) | The behavior runs in-process with stubs and fakes. Includes table-driven, property, and fuzz tests. | nothing |
| `integration` | The risk needs a real database, queue, server, or filesystem. | `references/integration.md` |
| `simulation` | The risk is ordering, concurrency, retries, or faults across components. | `references/simulation.md`, `references/clean-code.md` ("Assertions") |

Use the kind the user names. Otherwise use `unit`, and suggest `integration` or `simulation` when unit tests cannot reach the risk.

## Rules by task

- Refactoring: run the tests first and stop if they fail. If no tests cover the code, add characterization tests that pin current behavior, including behavior that looks wrong. Do not change public signatures, behavior, or error types unless the user asks.
- Tests-only request: do not change production code. If a test exposes a bug, report the bug before fixing anything.

## Validate

Prefer the repo's own commands from its `Makefile`, `justfile`, `Taskfile`, or CI config. Otherwise run:

| Scope | Go | Python |
|---|---|---|
| Always | `gofmt -l .` (expect no output), `go vet ./...`, `golangci-lint run` if installed | `ruff check`, `ruff format --check` |
| Unit tests (every change) | `go test -race ./...` | `pytest -q` |
| Integration tests added or touched | `go test -race -tags integration ./...` | `pytest -q -m integration` |
| Simulation tests added or touched | `go test -race -run Sim ./...`, then the long seed run from `references/simulation.md` | `pytest -q -k sim`, then the long seed run |

Prefix Python commands with `uv run` when `uv.lock` exists. If a tool is not installed, say so in the report. Do not claim a check passed when it did not run.
