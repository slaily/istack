---
name: swe
description: Write, test, and refactor code to a clean-code and testing standard, with Go idioms. Use when asked to write or change Go code, add or improve tests in any language, write unit, integration, property, fuzz, or simulation tests, add fault injection or deterministic simulation, refactor or clean up code, make a state machine explicit, or remove mocks from tests. Not for reviewing a PR or diff (use code-review).
---

# SWE

Write clean code and tests that check behavior.

## Critical rules

- No mocks. Replace dependencies with stubs or fakes and assert on outcomes, never on which calls were made.
- Do not copy the repo's existing `gomock`, `mockery`, `testify/mock`, or `assert_called_with` pattern into new tests. Leave existing mock-based tests alone unless asked.
- See the test for each new behavior fail once: break the code, confirm red, restore.
- Refactoring: tests pass before you start. If no tests cover the code, add characterization tests that pin current behavior, including behavior that looks wrong. Keep public signatures, behavior, and error types unless asked.
- Tests-only request: do not change production code. Report a bug a test exposes before fixing it.
- Go: check the `go` directive in `go.mod` before using version-gated features (loop variables 1.22; `t.Context`, `t.Chdir`, `b.Loop` 1.24; `testing/synctest` 1.25).
- A check that did not run did not pass. Report skipped or missing tools as not run.

## Workflow

- [ ] Explore the project first: `AGENTS.md`, `go.mod`, linter config, test config, and the code around the change. Where the repo's conventions conflict with this skill, follow the repo.
- [ ] Load the references the task needs (below).
- [ ] Do the task.
- [ ] Validate (below). Fix and rerun until everything passes.
- [ ] Report what changed, which checks ran, and which did not.

## Load references

- Any code change: `references/clean-code.md`.
- Go files: `references/go.md`.
- Status or state fields, related booleans, or transitions spread across files: `references/state-machines.md`.
- Writing tests: `references/testing.md`, plus the file for the test kind:

| Test kind | Use when | Also read |
|---|---|---|
| `unit` (default) | The behavior runs in-process with stubs and fakes. Includes property and fuzz tests. | nothing |
| `integration` | The risk needs a real database, queue, server, or filesystem. | `references/integration.md` |
| `simulation` | The risk is ordering, concurrency, retries, or faults across components. | `references/simulation.md` |

Use the kind the user names. Otherwise use `unit`, and suggest `integration` or `simulation` when unit tests cannot reach the risk.

## Validate

Prefer the repo's own commands from its `Makefile`, `justfile`, `Taskfile`, or CI config. For Go without them:

- Always: `gofmt -l .` (expect no output), `go vet ./...`, and `golangci-lint` as `references/go.md` describes, if installed.
- Unit: `go test -race ./...`
- Integration: `go test -race -tags integration ./...`
- Simulation: `go test -race -run Sim ./...`, then a long seed run.

For other languages, use the repo's lint and test commands.
