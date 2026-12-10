# Clean code

Load for any code change.

## Structure

- Keep side effects at the edges and logic in pure functions.
- Duplicate twice, abstract on the third time.
- Inject dependencies through constructors or parameters.
- Use one word per concept across the codebase.
- Avoid: special-case `if` inside a function about something else → its own function, or handle it at the caller.
- Avoid: boolean flag parameter that switches behavior → two functions.
- Avoid: options, config, or extension points nobody asked for → remove them.
- Avoid: 100 lines where 20 would do → simplify.
- Avoid: globals and singletons → inject the dependency.

## Errors

- Handle expected errors; assert on bugs.
- Validate once, at the boundary, and fail fast there.
- Add the action and the identifier when propagating an error.
- Avoid: logging and returning the same error → do one.
- Avoid: swallowed error → handle it, or comment why ignoring it is safe.

## Assertions

- Assert preconditions on entry, postconditions before return, and invariants after each state change.
- Assert both what must hold and what must never hold.
- Pair critical checks: before a write and after the matching read.
- Fail checks in a way the runtime cannot disable (see `go.md` for Go).
- Avoid: `check(a && b)` → `check(a); check(b)`.
- Avoid: logging a failed assertion and continuing → fail; the state is already wrong.
