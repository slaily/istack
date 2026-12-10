# Go

Load for Go files. The repo's own conventions and `.golangci.yml` override these.

## Principles

- Accept interfaces, return concrete types.
- Errors are values: wrap them with context and inspect them by identity.
- Every goroutine has an owner that knows how it stops.
- Make the zero value useful.

## Best practices

- Wrap errors with `fmt.Errorf("load user %d: %w", id, err)`; use `%v` to hide an implementation detail.
- Start error context with the action, in lowercase.
- Check causes with `errors.Is` and `errors.As`.
- Use a sentinel error when callers branch on identity, a typed error when they need fields.
- Return a wrapped `ErrInvariant` for a violated invariant; panic only if the repo already does.
- Define interfaces in the consumer package with only the methods it calls.
- Use `NewX` only when the zero value cannot work; use functional options only for several optional settings.
- Use value receivers unless the method mutates or the struct is large.
- Pass `ctx context.Context` first in every function that does I/O or can block.
- Use `errgroup.Group` with `SetLimit` for a fan-out that can fail.
- Prefer synchronous APIs; let the caller add concurrency.
- Keep a mutex next to the fields it guards.
- Name packages after what they provide; put module-private code under `internal/`.
- Wire dependencies explicitly in `main`.
- Log with `log/slog` and key-value attributes.
- Size slices up front with `make([]T, 0, n)` when `n` is known.
- Copy slices and maps at API boundaries when the caller could mutate them.
- Use `time.Duration` for durations.
- Test with the stdlib `testing` package; use `testify/assert` or `require` only if the repo already does.
- Write fakes as hand-written structs that implement the consumer-side interface; a recording fake appends to a slice field.
- Run table cases with `t.Run(tc.name, ...)`; call `t.Parallel()` when cases share no state.
- Use `t.Helper()`, `t.Cleanup()`, `t.TempDir()`, `t.Setenv()`, and from Go 1.24 `t.Context()` and `t.Chdir()`.
- Compare with `cmp.Diff(want, got)` and print `(-want +got)`.
- Use `httptest.NewServer` to fake HTTP dependencies and `httptest.NewRecorder` to test handlers.
- Use golden files under `testdata/` with an `-update` flag for large, stable outputs.
- Write `FuzzXxx` tests for parsers and decoders; commit interesting corpus entries under `testdata/fuzz/`.
- Use `pgregory.net/rapid` for property and stateful tests; put the invariant check under the `""` key of `t.Repeat`.
- Prove `sometimes` targets by counting states in a map declared outside `rapid.Check`, then `t.Fatalf` after it returns if one is missing.
- Use `package foo_test` by default.
- Write benchmarks with `for b.Loop()` from Go 1.24.
- Always run tests with `-race`.
- Tag integration test files with `//go:build integration`; run them with `go test -race -tags integration ./...`.
- Use `testcontainers-go` with a wait strategy and startup timeout, and `Terminate` through `t.Cleanup` right after creation.
- Use `testing/synctest` (Go 1.25+) for virtual time; it does not make goroutine interleaving deterministic, so let the simulator deliver events one at a time.
- Seed simulations with `rand.New(rand.NewPCG(seed, seed))` from `math/rand/v2`.
- Read the simulation seed count from a `-sim.seeds` flag or `SIM_SEEDS` env var in `TestSim`.

## Anti-patterns

- Comparing `err.Error()` strings → `errors.Is` / `errors.As`.
- Error context starting with "failed to" → start with the action.
- Returning a typed nil pointer as `error` → return a literal `nil`.
- `panic` for input or I/O errors → return an error.
- Producer-side interface with one implementation → consumer-side interface, or none.
- Mixing value and pointer receivers on one type → pick one.
- Storing a context in a struct → pass it as a parameter.
- `nil` context → `context.TODO()`.
- Context values for optional parameters → explicit parameters.
- Goroutine with no way to wait or cancel → give it an owner.
- Channel used as a lock → mutex.
- Closing a channel from the receiver → close from the sender.
- Packages named `util`, `common`, `helpers`, or `models` → name by what they provide.
- Stutter (`invoice.NewInvoice`) → `invoice.New`.
- `init()` and package-level mutable state → explicit wiring in `main`.
- `log.Printf` in services → `log/slog`.
- `else` after `return` → early return.
- `interface{}` → `any`.
- Generics to look general → generics only for logic repeated across types.
- Bare `int` seconds → `time.Duration`.
- `testify/mock`, `gomock`, or `mockery` in new tests → hand-written fakes.
- `t.Setenv` or `t.Chdir` in parallel tests → keep those tests serial.
- `for i := 0; i < b.N; i++` on Go 1.24+ → `for b.Loop()`.
- Global `rand` or `time.Now` in simulated code → injected seeded generator and clock.
- Ranging over a map where order affects the simulation → sort the keys first.
