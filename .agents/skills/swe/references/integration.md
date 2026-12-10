# Integration tests

Load when a test needs a real database, queue, server, or filesystem. Integration tests still follow `testing.md`: no mocks, one behavior per test, outcome assertions. Tool names for each language live in `go.md` and `python.md`.

Sources: Martin Fowler (*IntegrationTest*, *ContractTest*, *The Practical Test Pyramid*), *Software Engineering at Google* chapter 14, Testcontainers documentation.

## Narrow by default

- **Narrow**: exercise only the code that talks to one dependency, against a real local instance of that dependency. Fast enough for every pipeline run.
- **Broad**: needs live versions of every service. Slow and flaky.

Write narrow integration tests. Add a broad test only for a risk no narrow test can reach, and keep broad and end-to-end tests to a bare minimum.

## What belongs here

Test every boundary where the code serializes or deserializes data, and only what a unit test with a fake cannot prove:

- Queries against the real schema: constraints, indexes, transactions, isolation levels.
- Migrations: up, down, and up again on a database with data.
- Wire formats: JSON, protobuf, and headers through a real HTTP or RPC server.
- Queue semantics: ordering, redelivery, and acknowledgement.
- Configuration: the real config files and environment, loaded the way production loads them. Unit tests miss configuration bugs.
- Timeouts, retries, and connection loss against a real server.
- The shared contract test suite for each fake (see `testing.md`, "Rules for fakes").

Do not repeat unit-level business rules here. One integration test per boundary is enough when unit tests cover the logic.

## Real dependencies

- Run dependencies locally: containers, an embedded server, or CI service containers. Use what the repo already uses. If it has nothing, default to Testcontainers.
- Use the same engine and version as production. Do not swap in an in-memory database for a different engine. It accepts queries production rejects.
- Pin image versions. `latest` drifts.
- Never point automated tests at production, a shared environment, or a real third-party API.
- Wait for readiness with a wait strategy and a startup timeout, never with a fixed sleep.
- Register cleanup immediately after creating a resource, so a failing test still tears it down.
- Let the container library pick host ports. Fixed ports collide on shared CI machines.

## Contracts with other services

A double of another service can drift from the real service without any test failing.

- For a service you call: run contract tests against the real service (or its sandbox) on that service's release schedule. A failure means "update the double", not "the build is broken".
- For services owned by other teams in the same company: use consumer-driven contracts if the repo already has a tool for them, such as Pact. The consumer writes the expectations, and the provider runs them in its own pipeline.

## Isolation and data

- Keep the system under test hermetic: no traffic or data from other users or tests.
- Each test owns its data. Pick one strategy and use it everywhere:
  - Wrap each test in a transaction and roll it back. Default for SQL when the code under test accepts a transaction or connection.
  - Create a unique schema, database, table prefix, queue, or bucket per test, and drop it in cleanup.
- Seed data through the system's real APIs where possible. Writing rows directly skips the validation real data passes through.
- Generate unique IDs per test so parallel runs do not collide.
- Never depend on test order or on data another test created.

## Data and secrets

- Use synthetic data only. Never copy production rows, customer records, real emails, or real payment data into fixtures.
- Read credentials from the container's generated values or from environment variables. Never commit a password, token, or connection string with credentials.

## Faults

- Test connection loss: stop or pause the dependency mid-test, then assert the code returns the typed error or retries as specified.
- Test timeouts with a short deadline, not by waiting for the default.
- Use a fault-injecting proxy only if the repo already has one.

## Keep them apart from unit tests

Integration tests run in a separate command from the default unit run. Use the repo's existing separation if it has one. Otherwise use the language default from `go.md` or `python.md`.
