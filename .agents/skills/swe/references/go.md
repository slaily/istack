# Go

Load for Go files. The repo's conventions and `.golangci.yml` override these.

## Principles

- Accept interfaces, return concrete types; define interfaces where they are consumed.
- Every goroutine has an owner that knows how it stops.
- Test with the stdlib and hand-written fakes.

## Best practices

- Wrap with `%w` when callers may inspect the cause, `%v` to hide it.
- Use a sentinel error when callers branch on identity, a typed error when they need fields.
- Return a wrapped `ErrInvariant` for a violated invariant; panic only if the repo already does.
- Use `errgroup.Group` with `SetLimit` for a fan-out that can fail.
- Prefer synchronous APIs; let the caller add concurrency.
- Wire dependencies explicitly in `main`.
- Write fakes as structs implementing the consumer-side interface; a recording fake appends to a slice.
- Compare with `cmp.Diff(want, got)`, printed as `(-want +got)`.
- Use `httptest.NewServer` to fake HTTP dependencies.
- Use `package foo_test` by default.
- Use `pgregory.net/rapid` for property and stateful tests; put the invariant check under the `""` key of `t.Repeat`.
- Count `sometimes` states in a map declared outside `rapid.Check`; `t.Fatalf` after it returns if one is missing.
- Write `FuzzXxx` tests for parsers and decoders.
- Tag integration test files `//go:build integration`.
- Use `testcontainers-go` with a wait strategy and startup timeout; call `Terminate` through `t.Cleanup` right after creation.
- Seed simulations with `rand.New(rand.NewPCG(seed, seed))` and read the seed count from a `-sim.seeds` flag or `SIM_SEEDS`.
- Use `testing/synctest` for virtual time; it does not make goroutine interleaving deterministic, so the simulator delivers events one at a time.

## Anti-patterns

- Comparing `err.Error()` strings → `errors.Is` / `errors.As`.
- Error context starting with "failed to" → start with the action: `load user 42: ...`.
- Returning a typed nil pointer as `error` → return literal `nil`.
- Producer-side interface with one implementation → none, or a consumer-side one.
- Context stored in a struct → pass it as the first parameter.
- Goroutine with no way to wait or cancel → give it an owner.
- Packages named `util`, `common`, `helpers`, or `models` → name by what they provide.
- `init()` and package-level mutable state → explicit wiring.
- `testify/mock`, `gomock`, or `mockery` in new tests → hand-written fakes.
- `t.Setenv` or `t.Chdir` in a parallel test → keep the test serial.
- `for i := 0; i < b.N; i++` on Go 1.24+ → `for b.Loop()`.
- Global `rand` or `time.Now` in simulated code → injected seeded generator and clock.
- Ranging over a map where order matters → sort the keys first.
