---
name: swe
description: Write, test, and refactor Go and Python code to a clean-code and testing standard. Use when asked to write or change Go code, add or improve tests, write pytest or Go tests, write a table-driven test, refactor or clean up a function, make code idiomatic, make a state machine explicit, or remove mocks from tests. Not for reviewing a PR or diff (use code-review).
---

# SWE

Write Go and Python that is clean, idiomatic, and tested through behavior. Work in one mode per invocation.

## Modes

- `write`: implement a change, and add tests for the new behavior.
- `test`: add or improve tests for existing code. Do not change production code unless a test exposes a bug. Report the bug first.
- `refactor`: improve structure without changing behavior.

Infer the mode from the request. Ask only when the request fits two modes.

## Gotchas

- No mocks. Replace dependencies with stubs or fakes and assert on outcomes. Never assert on which calls were made. Read `references/testing.md` for the vocabulary before you write a test double.
- The repo may already use `gomock`, `mockery`, `testify/mock`, or `unittest.mock` with `assert_called_with`. Do not copy that pattern into new tests. Write a small hand-written fake. Leave existing mock-based tests alone unless the user asks you to migrate them.
- Check the `go` directive in `go.mod` before using version-gated features: per-iteration loop variables (1.22), `t.Context()`, `t.Chdir()`, and `b.Loop()` (1.24), and `testing/synctest` (1.25).
- Define Go interfaces in the package that consumes them, not next to the implementation. A producer-side interface with one implementation exists only to enable mocking. Delete it.
- A test you never saw fail proves nothing. In `test` mode, break the code under test once, confirm the new test goes red, then restore the code.
- Python: use `tmp_path`, not `tmpdir`. Use `monkeypatch.setenv`, not direct `os.environ` mutation, which leaks into other tests.
- Python `assert` statements vanish under `python -O`. Raise an explicit exception for invariants in production code.
- A stateful property test can pass without leaving the initial state. Prove every state was reached (see `references/state-machines.md`).
- `refactor` with no tests covering the code is a rewrite. Add characterization tests that pin current behavior first, including behavior that looks wrong.

## Workflow

- [ ] Read the repo conventions: `AGENTS.md`, `go.mod`, `.golangci.yml`, `pyproject.toml` (`[tool.pytest.ini_options]`, `[tool.ruff]`), and the nearest `conftest.py`. Where they conflict with this skill's references, follow the repo.
- [ ] Load the rules for the mode (below).
- [ ] Do the work for the current mode only.
- [ ] Validate (below). Fix and rerun until everything passes.
- [ ] Report what changed, which checks ran, and which checks could not run.

## Load rules

- Every mode: read `references/clean-code.md`.
- Go files: also read `references/go.md`.
- Any mode that writes or changes tests: also read `references/testing.md`. This includes `write` and the characterization tests in `refactor`.
- Code with a status or state field, related booleans, or transitions spread across files: also read `references/state-machines.md`.

## Mode: write

1. Find the smallest change that delivers the behavior. Follow the patterns already in the package.
2. Write the code to the loaded rules.
3. Add tests for the new behavior and for each new error path.

## Mode: test

1. Read the code under test. List the behaviors: inputs to outputs, error paths, and boundaries.
2. Write one test per behavior through the public API.
3. Break the code once per new test and confirm the test fails. Restore the code.

## Mode: refactor

1. Run the tests. If they fail before you start, stop and report.
2. If coverage is missing, add characterization tests first.
3. Change structure in small steps. Run the tests after each step.
4. Do not change public signatures, behavior, or error types unless the user asks.

## Validate

Prefer the repo's own commands from its `Makefile`, `justfile`, `Taskfile`, or CI config. Otherwise run:

- Go: `gofmt -l .` (expect no output), `go vet ./...`, `golangci-lint run` if installed, `go test -race ./...`
- Python: `ruff check`, `ruff format --check`, `pytest -q`. Prefix with `uv run` when `uv.lock` exists.

If a tool is not installed, say so in the report. Do not claim a check passed when it did not run.
