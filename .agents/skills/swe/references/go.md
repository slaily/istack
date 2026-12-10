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
