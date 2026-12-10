# Clean code

Load for any code change.

## Principles

- Keep it small: delete before abstracting, and add nothing nobody asked for.
- Keep side effects at the edges and logic in pure functions.
- Handle expected errors; assert on bugs.

## Best practices

- Duplicate twice, abstract on the third time.
- Inject dependencies through constructors or parameters.
- Validate once, at the boundary, and fail fast there.
- Add the action and the identifier when propagating an error.
- Assert preconditions on entry, postconditions before return, and invariants after each state change.
- Assert both what must hold and what must never hold.
- Pair critical checks: before a write and after the matching read.
- Fail checks in a way the runtime cannot disable (see `go.md` for Go).
- Use one word per concept across the codebase.

## Anti-patterns

- Special-case `if` inside a function about something else → its own function, or handle it at the caller.
- Boolean flag parameter that switches behavior → two functions.
- Options, config, or extension points nobody asked for → remove them.
- 100 lines where 20 would do → simplify.
- Logging and returning the same error → do one.
- Swallowed error → handle it, or comment why ignoring it is safe.
- `check(a && b)` → `check(a); check(b)`.
- Logging a failed assertion and continuing → fail; the state is already wrong.
- Globals and singletons → inject the dependency.
