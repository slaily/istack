# Integration tests

Load when a test needs a real database, queue, server, or filesystem.

## Scope

- Test only what a fake cannot prove.
- Prefer narrow tests: one real dependency, run locally.
- Cover each serialization boundary: queries against the real schema, migrations (up, down, up with data), wire formats, queue semantics, real configuration loading, timeouts and retries.
- Run each fake's contract test suite against the real dependency.
- Run integration tests in a separate command from the unit run.
- Avoid: repeating unit-level business rules → one test per boundary.

## Dependencies

- Match production: same engine, version, and config path.
- Use the repo's existing setup for dependencies; default to Testcontainers.
- Pin image versions, wait for readiness with a startup timeout, register cleanup right after creation, and let the library pick host ports.
- Test connection loss by stopping or pausing the dependency mid-test.
- Avoid: in-memory database instead of the production engine → same engine and version.
- Avoid: fixed sleep for readiness → wait strategy with a timeout.

## Data

- Every test owns its data: roll back a transaction, or create a unique schema, queue, or bucket and drop it.
- Seed data through the system's real APIs.
- Use synthetic data and read credentials from the container or environment.
- Avoid: production data, customer records, or committed credentials → synthetic data, environment values.

## Contracts

- Run contract tests against services you call on their release schedule; a failure means "update the double", not a broken build.
- Avoid: tests against production, a shared environment, or a real third-party API → local dependencies plus contract tests.
