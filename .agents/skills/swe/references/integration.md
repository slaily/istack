# Integration tests

Load when a test needs a real database, queue, server, or filesystem. Follow `testing.md` too. Go tool names live in `go.md`.

## Principles

- Test only what a fake cannot prove.
- Prefer narrow tests: one dependency, real and local.
- Match production: same engine, same version, same config path.
- Every test is hermetic and owns its data.

## Best practices

- Test every boundary where data is serialized or deserialized.
- Cover queries against the real schema, migrations (up, down, up with data), wire formats, queue semantics, real configuration loading, and timeouts and retries.
- Run each fake's contract test suite against the real dependency here.
- Write one integration test per boundary when unit tests cover the logic.
- Keep broad and end-to-end tests to a bare minimum.
- Run dependencies locally with the repo's existing setup; default to Testcontainers.
- Pin image versions.
- Wait for readiness with a wait strategy and a startup timeout.
- Register cleanup immediately after creating a resource.
- Let the container library pick host ports.
- Isolate data per test: roll back a transaction, or create a unique schema, queue, or bucket and drop it in cleanup.
- Seed data through the system's real APIs.
- Generate unique IDs per test.
- Use synthetic data only.
- Read credentials from the container or environment variables.
- Test connection loss by stopping or pausing the dependency mid-test.
- Test timeouts with a short deadline.
- Run contract tests against services you call on their release schedule; a failure means "update the double".
- Use consumer-driven contracts (such as Pact) only if the repo already has a tool for them.
- Run integration tests in a separate command from the default unit run.

## Anti-patterns

- Repeating unit-level business rules → one test per boundary.
- Broad test for a narrow risk → narrow test against one dependency.
- In-memory database instead of the production engine → same engine and version.
- `latest` image tag → pinned version.
- Fixed sleep for readiness → wait strategy with a timeout.
- Fixed host ports → library-assigned ports.
- Tests that depend on order or on another test's data → per-test data.
- Writing rows directly to seed state → seed through the real APIs.
- Production data, customer records, or real emails in fixtures → synthetic data.
- Committed passwords, tokens, or connection strings → environment or container values.
- Pointing tests at production, a shared environment, or a real third-party API → local dependencies and contract tests.
- Contract test failure breaking the build → open a task to resync the double.
- Fault-injecting proxy added for one test → use one only if the repo already has it.
- Integration run skipped because Docker is missing, reported as passed → report it as not run.
