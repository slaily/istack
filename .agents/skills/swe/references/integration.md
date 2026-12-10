# Integration tests

Load when a test needs a real database, queue, server, or filesystem.

## Principles

- Test only what a fake cannot prove.
- Prefer narrow tests: one real dependency, run locally.
- Match production: same engine, version, and config path.
- Every test owns its data.

## Best practices

- Cover each serialization boundary: queries against the real schema, migrations (up, down, up with data), wire formats, queue semantics, real configuration loading, timeouts and retries.
- Run each fake's contract test suite against the real dependency.
- Use the repo's existing setup for dependencies; default to Testcontainers.
- Pin image versions, wait for readiness with a startup timeout, register cleanup right after creation, and let the library pick host ports.
- Isolate data per test: roll back a transaction, or create a unique schema, queue, or bucket and drop it.
- Seed data through the system's real APIs.
- Use synthetic data and read credentials from the container or environment.
- Test connection loss by stopping or pausing the dependency mid-test.
- Run contract tests against services you call on their release schedule; a failure means "update the double", not a broken build.
- Run integration tests in a separate command from the unit run.

## Anti-patterns

- Repeating unit-level business rules → one test per boundary.
- In-memory database instead of the production engine → same engine and version.
- Fixed sleep for readiness → wait strategy with a timeout.
- Production data, customer records, or committed credentials → synthetic data, environment values.
- Tests against production, a shared environment, or a real third-party API → local dependencies plus contract tests.
