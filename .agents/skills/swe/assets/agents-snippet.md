## Code and tests

- Load the `swe` skill before writing Go code, writing tests, or refactoring.
- No mocks: use stubs and fakes, and assert on outcomes, never on calls made.
- See each new test fail once before trusting it.
- Refactor only under passing tests; add characterization tests first if none exist.
- Run `go test -race ./...` (or the repo's test command) before reporting done; report checks that did not run.
