# Go

Load for Go files. The repo's conventions and linter config override these.

## Linters

- Run the repo's `golangci-lint` config. Without one, run `golangci-lint run --enable=revive,errorlint,containedctx,nilnil` (staticcheck and govet are on by default).
- The linters enforce initialisms, MixedCaps, error-string format, receiver names, `else` after `return`, `ctx` position, doc comments, `%w` use, copied mutexes, and leaked cancels. Fix their findings instead of restating those rules.

## Naming

- Name a package for what it provides.
- Avoid: `GetOwner()` → `Owner()`.
- Avoid: `invoice.NewInvoice`, `invoice.InvoiceService` → `invoice.New`, `invoice.Service`.
- Avoid: `usersMap`, `userSlice` → `users`.
- Avoid: packages named `util`, `common`, `helpers`, `models` → name by what they provide.

## Design

- Accept interfaces, return concrete types.
- Define an interface in the package that consumes it, with only the methods it calls. Name a one-method interface after the method plus `-er`.
- Create an interface only when a second implementation or a fake needs it.
- Make the zero value usable without a constructor.
- Default to not creating a new package.
- Wire dependencies in `main`. Only `main` exits: put the logic in `run() error` and call `os.Exit` once.
- Assert interface compliance at compile time: `var _ http.Handler = (*Server)(nil)`.
- Avoid: producer-side interface with one implementation, made for mocking → none, or a consumer-side one.
- Avoid: returning an interface from a constructor → return the concrete type.
- Avoid: pointer to an interface, map, or channel → pass the value.
- Avoid: exported struct embedding another type → named field plus delegating methods.
- Avoid: `init()` doing I/O, starting goroutines, or setting mutable globals → explicit setup in `main`.
- Avoid: `log.Fatal` or `os.Exit` outside `main` → return an error.

## Errors

- Wrap with `%w` at the end of the message: `fmt.Errorf("load config: %w", err)`. Use `%v` to hide the cause.
- Add only context the wrapped error lacks, such as the action and the ID.
- Use a sentinel (`ErrNotFound`) when callers check identity, an error type (`NotFoundError`) when they need fields.
- Return `(value, ok bool)` or an error instead of in-band values like `-1`, `""`, or `nil`.
- Remove error paths by design where possible, such as `bufio.Scanner` instead of a manual read loop.
- Return a wrapped `ErrInvariant` for a violated invariant; panic only if the repo already does.
- Avoid: "failed to load config: %w" → "load config: %w".
- Avoid: comparing `err.Error()` strings → `errors.Is` / `errors.As`.
- Avoid: logging and returning the same error → do one.
- Avoid: `panic` for input or I/O errors → return an error.
- Avoid: `v := i.(T)` on an unchecked interface → `v, ok := i.(T)`.

## Concurrency

- Give every goroutine an owner that stops it and waits for it: `errgroup.Group` (with `SetLimit`), `sync.WaitGroup`, or a done channel.
- Offer synchronous APIs; let the caller add concurrency.
- Keep a mutex as a named, unexported field next to the data it guards.
- Size channels at 0 or 1 unless a larger buffer has a stated reason.
- Avoid: fire-and-forget `go f()` → owned goroutine that is waited for.
- Avoid: embedded `sync.Mutex` → named unexported field.

## Context

- Pass the caller's context. Use `context.Background()` only at the program's edge.
- A function that takes a `ctx` returns an `error`, so cancellation is visible.
- Avoid: storing a context in a struct → pass it as the first parameter.
- Avoid: `ctx, cancel := ...` in a block that shadows the outer `ctx` → assign with `=` or rename.

## Data

- Treat a nil slice as empty; check `len(s) == 0`.
- Copy slices and maps received or returned at API boundaries when either side keeps them.
- Use `time.Time` for instants and `time.Duration` for periods.
- Tag every field of a struct that is marshaled.
- Avoid: `[]T{}` to return "empty" → `nil`, unless the encoding needs `[]`.
- Avoid: bare `int` for durations (`timeout int`) → `time.Duration`.
- Avoid: enum whose zero value is a real variant by accident → start at `iota + 1`.

## API

- Use an options struct when most callers set options; use functional options when most callers set none.
- Avoid: bare `bool` parameter that switches behavior → named type or two functions.

## Testing

- Use the stdlib `testing` package and `cmp.Diff(want, got)`. Use `testify/assert` or `require` only if the repo already does.
- Write failure messages as `Foo(%v) = %v, want %v`: inputs, got, want.
- Use `t.Error` by default; use `t.Fatal` only when later checks would be meaningless.
- Write fakes as structs implementing the consumer-side interface, named by behavior (`AlwaysDeclines`). A recording fake appends to a slice.
- Use `package foo_test` by default. Add runnable `Example` functions for new exported APIs.
- Use `httptest.NewServer` to fake HTTP dependencies.
- Use `pgregory.net/rapid` for property and stateful tests; put the invariant check under the `""` key of `t.Repeat`. Count `sometimes` states in a map declared outside `rapid.Check` and `t.Fatalf` after it returns if one is missing.
- Write `FuzzXxx` tests for parsers and decoders.
- Run with `-race`. Tag integration test files `//go:build integration`.
- Use `testcontainers-go` with a wait strategy and startup timeout; call `Terminate` through `t.Cleanup` right after creation.
- Avoid: `testify/mock`, `gomock`, or `mockery` in new tests → hand-written fakes.
- Avoid: `reflect.DeepEqual` or field-by-field checks → `cmp.Diff`.
- Avoid: custom assertion helpers → plain `if got != want { t.Errorf(...) }`.
- Avoid: `t.Fatal` from a goroutine the test started → send the error back and fail in the test goroutine.
- Avoid: `tt := tt` before `t.Parallel()` on Go 1.22+ → remove it.
- Avoid: `t.Setenv` or `t.Chdir` in a parallel test → keep the test serial.
- Avoid: `for i := 0; i < b.N; i++` on Go 1.24+ → `for b.Loop()`.

## Simulation

- Seed with `rand.New(rand.NewPCG(seed, seed))`; read the seed count from a `-sim.seeds` flag or `SIM_SEEDS`.
- Use `testing/synctest` for virtual time. It does not make goroutine interleaving deterministic, so the simulator delivers events one at a time.
- Avoid: global `rand` or `time.Now` in simulated code → injected seeded generator and clock.
- Avoid: ranging over a map where order matters → sort the keys first.
