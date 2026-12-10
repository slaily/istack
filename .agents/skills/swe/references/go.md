# Go

Load for Go files. The repo's conventions and linter config override these.

## Best practices

- **Linters:** Run the repo's `golangci-lint` config. Without one, run `golangci-lint run --enable=revive,errorlint,containedctx,nilnil` (staticcheck and govet are on by default). They enforce initialisms, MixedCaps, error-string format, receiver names, `else` after `return`, `ctx` position, doc comments, `%w` use, copied mutexes, and leaked cancels. Fix their findings instead of restating those rules.
- **Design:** Accept interfaces, return concrete types.
- **Design:** Define an interface in the package that consumes it, with only the methods it calls. Name a one-method interface after the method plus `-er`.
- **Design:** Create an interface only when a second implementation or a fake needs it.
- **Design:** Make the zero value usable without a constructor.
- **Design:** Default to not creating a new package. Name a package for what it provides.
- **Design:** Wire dependencies in `main`. Only `main` exits: put the logic in `run() error` and call `os.Exit` once.
- **Design:** Assert interface compliance at compile time: `var _ http.Handler = (*Server)(nil)`.
- **Errors:** Wrap with `%w` at the end of the message: `fmt.Errorf("load config: %w", err)`. Use `%v` to hide the cause.
- **Errors:** Add only context the wrapped error lacks, such as the action and the ID.
- **Errors:** Use a sentinel (`ErrNotFound`) when callers check identity, an error type (`NotFoundError`) when they need fields.
- **Errors:** Return `(value, ok bool)` or an error instead of in-band values like `-1`, `""`, or `nil`.
- **Errors:** Remove error paths by design where possible, such as `bufio.Scanner` instead of a manual read loop.
- **Errors:** Return a wrapped `ErrInvariant` for a violated invariant; panic only if the repo already does.
- **Concurrency:** Give every goroutine an owner that stops it and waits for it: `errgroup.Group` (with `SetLimit`), `sync.WaitGroup`, or a done channel.
- **Concurrency:** Offer synchronous APIs; let the caller add concurrency.
- **Concurrency:** Keep a mutex as a named, unexported field next to the data it guards.
- **Concurrency:** Size channels at 0 or 1 unless a larger buffer has a stated reason.
- **Context:** Pass the caller's context. Use `context.Background()` only at the program's edge.
- **Context:** A function that takes a `ctx` returns an `error`, so cancellation is visible.
- **Data:** Treat a nil slice as empty; check `len(s) == 0`.
- **Data:** Copy slices and maps received or returned at API boundaries when either side keeps them.
- **Data:** Start enums at `iota + 1` unless the zero value is a meaningful default.
- **Data:** Use `time.Time` for instants and `time.Duration` for periods.
- **Data:** Tag every field of a struct that is marshaled.
- **API:** Use an options struct when most callers set options; use functional options when most callers set none.
- **API:** Replace a bare `bool` parameter with a named type or two functions.
- **Testing:** Use the stdlib `testing` package and `cmp.Diff(want, got)`. Use `testify/assert` or `require` only if the repo already does.
- **Testing:** Write failure messages as `Foo(%v) = %v, want %v`: inputs, got, want.
- **Testing:** Use `t.Error` by default; use `t.Fatal` only when later checks would be meaningless.
- **Testing:** Write fakes as structs implementing the consumer-side interface, named by behavior (`AlwaysDeclines`). A recording fake appends to a slice.
- **Testing:** Use `package foo_test` by default. Add runnable `Example` functions for new exported APIs.
- **Testing:** Use `httptest.NewServer` to fake HTTP dependencies.
- **Testing:** Use `pgregory.net/rapid` for property and stateful tests; put the invariant check under the `""` key of `t.Repeat`. Count `sometimes` states in a map declared outside `rapid.Check` and `t.Fatalf` after it returns if one is missing.
- **Testing:** Write `FuzzXxx` tests for parsers and decoders.
- **Testing:** Run with `-race`. Tag integration test files `//go:build integration`.
- **Testing:** Use `testcontainers-go` with a wait strategy and startup timeout; call `Terminate` through `t.Cleanup` right after creation.
- **Simulation:** Seed with `rand.New(rand.NewPCG(seed, seed))`; read the seed count from a `-sim.seeds` flag or `SIM_SEEDS`.
- **Simulation:** Use `testing/synctest` for virtual time. It does not make goroutine interleaving deterministic, so the simulator delivers events one at a time.

## Anti-patterns

- `GetOwner()` → `Owner()`.
- `invoice.NewInvoice`, `invoice.InvoiceService` → `invoice.New`, `invoice.Service`.
- `usersMap`, `userSlice` → `users`.
- Packages named `util`, `common`, `helpers`, `models` → name by what they provide.
- Producer-side interface with one implementation, made for mocking → none, or a consumer-side one.
- Returning an interface from a constructor → return the concrete type.
- Pointer to an interface, map, or channel → pass the value.
- Exported struct embedding another type → named field plus delegating methods.
- Embedded `sync.Mutex` → named unexported field.
- `init()` doing I/O, starting goroutines, or setting mutable globals → explicit setup in `main`.
- `log.Fatal` or `os.Exit` outside `main` → return an error.
- `panic` for input or I/O errors → return an error.
- "failed to load config: %w" → "load config: %w".
- Comparing `err.Error()` strings → `errors.Is` / `errors.As`.
- Logging and returning the same error → do one.
- `v := i.(T)` on an unchecked interface → `v, ok := i.(T)`.
- Fire-and-forget `go f()` → owned goroutine that is waited for.
- Storing a context in a struct → pass it as the first parameter.
- `ctx, cancel := ...` inside a block that shadows the outer `ctx` → assign with `=` or rename.
- `[]T{}` to return "empty" → `nil`, unless the encoding needs `[]`.
- Bare `int` for durations (`timeout int`) → `time.Duration`.
- Enum whose zero value is a real variant by accident → start at `iota + 1`.
- `reflect.DeepEqual` or field-by-field checks in tests → `cmp.Diff`.
- Custom assertion helpers → plain `if got != want { t.Errorf(...) }`.
- `t.Fatal` from a goroutine the test started → send the error back and fail in the test goroutine.
- `tt := tt` before `t.Parallel()` on Go 1.22+ → remove it.
- `t.Setenv` or `t.Chdir` in a parallel test → keep the test serial.
- `for i := 0; i < b.N; i++` on Go 1.24+ → `for b.Loop()`.
- `testify/mock`, `gomock`, or `mockery` in new tests → hand-written fakes.
- Global `rand` or `time.Now` in simulated code → injected seeded generator and clock.
- Ranging over a map where order matters → sort the keys first.
