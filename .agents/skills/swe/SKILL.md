---
name: swe
description: Write, test, and refactor code to a clean-code and testing standard. Use when asked to write or change code, add or improve tests in any language, write unit, integration, property, fuzz, or simulation tests, add fault injection or deterministic simulation, refactor or clean up code, make a state machine explicit, or remove mocks from tests. Not for reviewing a PR or diff.
---

# SWE

Write clean code and tests that check behavior.

## Workflow

- [ ] Explore the project first: its conventions, config, and the code around the change. Where the repo's conventions conflict with this skill, follow the repo.
- [ ] Load the references the task needs (below).
- [ ] Do the task.
- [ ] Run the repo's lint and test commands. Fix and rerun until they pass.
- [ ] Report what changed, which checks ran, and which did not.

## Load references

- Any code change: `references/clean-code.md`.
- Go files: `references/go.md`.
- Code that handles untrusted input, auth, secrets, files, shell, outbound HTTP, dependencies, CI workflows, or LLM calls: `references/security.md`. Suggest the `security` skill when the user wants a security audit.
- Status or state fields, related booleans, or transitions spread across files: `references/state-machines.md`.
- Writing tests: `references/testing.md`, plus the file for the test kind:

| Test kind | Use when | Also read |
|---|---|---|
| `unit` (default) | The behavior runs in-process with stubs and fakes. Includes property and fuzz tests. | nothing |
| `integration` | The risk needs a real database, queue, server, or filesystem. | `references/integration.md` |
| `simulation` | The risk is ordering, concurrency, retries, or faults across components. | `references/simulation.md` |

Use the kind the user names. Otherwise use `unit`, and suggest `integration` or `simulation` when unit tests cannot reach the risk.
