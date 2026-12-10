# Go

Opinionated defaults. Sources: Go Code Review Comments, the Google Go Style Guide, and the Uber Go Style Guide. The repo's own conventions and `.golangci.yml` override these.

## Errors

- Wrap with `fmt.Errorf("load user %d: %w", id, err)`. Use `%w` when callers may inspect the cause. Use `%v` to hide an implementation detail.
- Start the context with the action and keep it lowercase. Do not start with "failed to" or "error".
- Check causes with `errors.Is` and `errors.As`. Never compare `err.Error()` strings.
- Use a sentinel (`var ErrNotFound = errors.New("not found")`) when callers only branch on identity. Use a typed error when callers need fields.
- Return `error` as the last result. Do not return a typed nil pointer as an `error`, because the interface will be non-nil.
- Use `panic` only for programmer errors that cannot happen, never for input or I/O.

## Interfaces and types

- Accept interfaces, return concrete types.
- Define an interface in the consumer package, with only the methods that consumer calls. One to three methods is typical.
- Do not create an interface before a second implementation or a test double needs it.
- Make the zero value useful. `sync.Mutex` and `bytes.Buffer` need no constructor, and your types should follow the same pattern where possible.
- Use a constructor `NewX` only when the zero value cannot work. Use functional options only when there are several optional settings.
- Use value receivers unless the method mutates the receiver or the struct is large. Do not mix value and pointer receivers on one type.

## Context

- Pass `ctx context.Context` as the first parameter of every function that does I/O or can block.
- Never store a context in a struct.
- Do not pass `nil` as a context. Use `context.TODO()` when the caller has no context yet.
- Use context values only for request-scoped data such as trace IDs. Never use them for optional parameters.

## Concurrency

- Every goroutine has an owner that knows how it stops. Do not start a goroutine without a way to wait for it or cancel it.
- Use `errgroup.Group` (`golang.org/x/sync/errgroup`) for a fan-out that can fail. Use `SetLimit` to bound it.
- Prefer synchronous APIs. Let the caller add concurrency.
- Protect shared state with a mutex next to the fields it guards. Use channels for handoff, not as locks.
- Close a channel only from the sending side.

## Packages

- Name packages after what they provide: `invoice`, not `util`, `common`, `helpers`, or `models`.
- Do not stutter: `invoice.New`, not `invoice.NewInvoice`. Use `invoice.Service`, not `invoice.InvoiceService`.
- Put code that must not be imported outside the module under `internal/`.
- Avoid `init()` and package-level mutable state. Wire dependencies explicitly in `main`.

## Style

- Use `log/slog` for structured logging, with key-value attributes. Do not use `log.Printf` in services.
- Keep the happy path left-aligned. Do not write `else` after a `return`.
- Size a slice up front with `make([]T, 0, n)` when you know `n`.
- Copy slices and maps at API boundaries when the caller could mutate them later.
- Use `any`, not `interface{}`. Use generics only when the same logic repeats across types, not to look general.
- Use `time.Duration` for durations, never a bare `int` of seconds.

## Assertions

- Return a wrapped `ErrInvariant` that names the violated property. Panic only if the repo already uses panics for invariants.

## Testing tools

Rules live in `testing.md`, `integration.md`, and `simulation.md`. This section maps them to Go.

### Unit

- Use the stdlib `testing` package. Use `testify/assert` or `require` only if the repo already does. Never add `testify/mock` or `gomock`.
- Write test doubles as hand-written structs that implement the consumer-side interface. A recording fake appends to a slice field.
- Write table tests as a slice of named cases, and run each case with `t.Run(tc.name, ...)`. Call `t.Parallel()` when cases share no state.
- Mark helpers with `t.Helper()`. Register teardown with `t.Cleanup()`.
- Use `t.TempDir()` and `t.Setenv()`. From Go 1.24, use `t.Context()` and `t.Chdir()`. `t.Setenv` and `t.Chdir` cannot be used in parallel tests.
- Compare values with `cmp.Diff(want, got)` from `github.com/google/go-cmp/cmp`. Print `(-want +got)`.
- Use `httptest.NewServer` as a fake for HTTP dependencies, and `httptest.NewRecorder` to test handlers.
- Use golden files under `testdata/` with an `-update` flag for large, stable outputs.
- Write `FuzzXxx` tests for parsers and decoders. Commit interesting corpus entries under `testdata/fuzz/`.
- Use `pgregory.net/rapid` for property and stateful tests. In `t.Repeat(map[string]func(*rapid.T){...})`, put the invariant check under the `""` key so it runs after every action.
- Prove `sometimes` targets: count states in a map declared outside `rapid.Check`, then `t.Fatalf` after `rapid.Check` returns if a state is missing.
- Use `package foo_test` (black-box) by default. Use `package foo` only when no public API can reach the behavior.
- From Go 1.24, write benchmarks with `for b.Loop() { ... }`.
- Always run with `-race`.

### Integration

- Put `//go:build integration` on the first line of each integration test file. Run with `go test -race -tags integration ./...`.
- Use `testcontainers-go` when the repo has no other setup. Set a wait strategy with a startup timeout, and call `Terminate` through `t.Cleanup` right after creating the container.
- Use `httptest.NewServer` with the real handler and router to test the HTTP boundary end to end.

### Simulation

- From Go 1.25, use `testing/synctest` for virtual time. `synctest` does not make goroutine interleaving deterministic. For exact replay, have the simulator deliver events one at a time from its seeded queue.
- Seed with `rand.New(rand.NewPCG(seed, seed))` from `math/rand/v2`. Never read the global `rand` or `time.Now` in simulated code.
- Never iterate over a map where the order affects the simulation. Sort the keys first.
- Read the seed count from a `-sim.seeds` flag or a `SIM_SEEDS` env var in `TestSim`. Run with `go test -race -run Sim ./...`.
