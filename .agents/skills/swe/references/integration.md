# Integration tests

Load when a test needs a real database, queue, server, or filesystem. Integration tests run code against real dependencies. They still follow `testing.md`: no mocks, one behavior per test, outcome assertions.

## What belongs here

Test only what a unit test with a fake cannot prove:

- SQL against the real schema: constraints, indexes, transactions, isolation levels.
- Migrations: up, down, and up again on a database with data.
- Wire formats: JSON, protobuf, and headers through a real HTTP or gRPC server.
- Queue semantics: ordering, redelivery, and acknowledgement.
- Timeouts, retries, and connection loss against a real server.

Do not repeat unit-level business rules here. One integration test per boundary is enough when unit tests cover the logic.

## Keep them apart from unit tests

- Go: put `//go:build integration` on the first line of each integration test file. Run with `go test -tags integration ./...`.
- Python: mark tests with `@pytest.mark.integration`. Register the marker in `pyproject.toml` and add `-m "not integration"` to `addopts` so the default run skips them. Run with `pytest -m integration`.
- Follow the repo if it already separates them another way: a directory, `testing.Short()`, or a CI job.

## Real dependencies

- Use what the repo already uses: testcontainers, docker compose, or CI service containers.
- If the repo has nothing, default to testcontainers (`testcontainers-go`, `testcontainers-python`).
- Pin the image version the production system runs. `postgres:latest` drifts.
- Start one container per package or session. Isolate data per test, not per container.
- Wait for readiness with the library's wait strategy, never with a sleep.

## Isolation

- Each test owns its data. Pick one strategy and use it everywhere:
  - Wrap each test in a transaction and roll it back. Default for SQL when the code under test accepts a transaction or connection.
  - Create a unique schema, database, table prefix, queue, or bucket per test, and drop it in cleanup.
- Never depend on test order or on data another test created.
- Generate unique IDs per test so parallel runs do not collide.

## Data and secrets

- Use synthetic data only. Never copy production rows, customer records, real emails, or real payment data into fixtures.
- Read credentials from the container's generated values or from environment variables. Never commit a password, token, or connection string with credentials.
- Do not point an integration test at a shared or production environment.

## Faults

- Test connection loss: stop or pause the container mid-test, then assert the code returns the typed error or retries as specified.
- Test timeouts with a short context deadline or client timeout, not by waiting for the default.
- Use a toxiproxy-style proxy only if the repo already has one.

## Go

- Use `t.Cleanup` to drop per-test resources.
- Use `httptest.NewServer` with the real handler and router to test the HTTP boundary end to end.
- Run with `-race`. Integration tests find data races that unit tests miss.

## Python

- Put container fixtures in `conftest.py` with `scope="session"` and per-test data fixtures with function scope.
- For async code, use the same event loop policy the application uses.
