# Clean code

Load for any code change. The repo's own conventions override these.

## Principles

- Optimize for the next reader.
- Keep it small: delete before abstracting.
- Keep side effects at the edges, logic in the middle.
- Separate bugs from expected errors: handle expected errors, assert on bugs.

## Best practices

- Name things for what they mean to the caller: `activeUsers`, not `filteredList`.
- Scale name length with scope: `i` in a loop, a full name at package level.
- Name booleans as questions: `isExpired`, `hasAccess`.
- Use one word per concept across the codebase.
- Keep one level of abstraction per function.
- Handle edge cases with guard clauses and early returns; keep the happy path unindented.
- Group three or more parameters that travel together into one struct.
- Return values instead of mutating arguments.
- Duplicate twice, abstract on the third time.
- Inject dependencies through constructors or parameters.
- Pass I/O, time, and randomness results into pure functions.
- Write each validation once, at the boundary, and fail fast there.
- Add context when propagating an error: the action and the identifier.
- Handle an error once: log it or return it.
- Assert preconditions on entry, postconditions before return, and invariants after each state change.
- Assert both what must hold and what must never hold.
- Pair critical checks: before a write and after the matching read.
- Assert one condition per check.
- Fail checks in a production-safe way the runtime cannot disable (see `go.md` for Go).
- Comment why, not what. Document public APIs with a comment that starts with the name.

## Anti-patterns

- Special-case `if` inside a function about something else → give it its own function or handle it at the caller.
- Boolean flag parameter that switches behavior → two functions.
- Encoding the type in the name (`userList`) → `users`.
- Mixing `fetch`, `get`, and `load` for one operation → pick one.
- Premature abstraction → wait for the third duplicate.
- Dead code, unused parameters, commented-out blocks → delete them.
- Globals and singletons → inject the dependency.
- The same check copy-pasted across files → one function.
- Swallowed error or empty catch → handle it, or comment why it is safe to ignore.
- Logging and returning the same error → do one.
- Re-validating deep inside → validate once at the boundary.
- `check(a && b)` → `check(a); check(b)`.
- Logging a failed assertion and continuing → fail; the state is already wrong.
- Comments that restate the code → delete them.
- Bare `TODO` → ticket reference, or delete it.
- 100 lines where 20 would do → simplify.
- Options and extension points nobody asked for → remove them.
