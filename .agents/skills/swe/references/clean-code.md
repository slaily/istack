# Clean code

Rules for every language. The repo's own conventions override these.

## Names

- Name for what a thing means to the caller, not how it works: `activeUsers`, not `filteredList`.
- Scale name length with scope. A loop index is `i`. A package-level value gets a full name.
- Name booleans as questions: `isExpired`, `hasAccess`.
- Use one word per concept across the codebase. Do not mix `fetch`, `get`, and `load` for the same operation.
- Do not encode the type in the name: `users`, not `userList` or `usersMap`.

## Functions

- Keep one level of abstraction per function. Do not mix orchestration with string parsing in the same body.
- Handle edge cases with guard clauses and early returns. Keep the happy path at the lowest indentation.
- Do not add a special-case `if` to a function that is about something else. Give the special case its own function, or handle it at the caller.
- Prefer fewer parameters. When three or more travel together, group them in a struct or dataclass.
- Do not use boolean flag parameters that switch behavior. Split into two functions.
- Return values instead of mutating arguments.

## Structure

- Duplicate twice, abstract on the third time. A wrong abstraction costs more than duplication.
- Delete code before abstracting it. Remove dead code, unused parameters, and commented-out blocks. Git keeps history.
- Keep side effects (I/O, time, randomness, network) at the edges. Pass their results into pure functions.
- Inject dependencies through constructors or parameters. Do not reach for globals or singletons.
- Write the same check once. Do not copy-paste a validation into several files.

## Errors

- Add context when you propagate an error: what the code was trying to do, and with which identifier.
- Handle an error once. Either log it or return it, never both.
- Do not swallow errors. An empty `except` or an ignored `err` needs a comment that says why.
- Fail fast on invalid input at the boundary. Do not re-validate deep inside.

## Assertions

Separate bugs from expected errors. Handle expected errors: bad input, a network failure, a missing record. Assert on bugs: states the code must never reach. (TigerBeetle's TigerStyle.)

- Assert preconditions on entry, postconditions before return, and invariants after each state change.
- Assert the positive and the negative space: what must hold, and what must never hold.
- Pair critical checks: check the same property before a write and after the matching read.
- Assert one condition per check. `check(a); check(b)` names the failure. `check(a && b)` hides it.
- Never log a failed assertion and continue. The state is already wrong.
- Go: return a wrapped `ErrInvariant` that names the violated property. Panic only if the repo already uses panics for invariants.
- Python: raise an explicit exception. `assert` statements vanish under `python -O`, so never use `assert` for checks in production code.

## Comments

- Comment why, not what. Delete comments that restate the code.
- Document exported or public APIs with a doc comment that starts with the name.
- Turn a `TODO` into a ticket reference or delete it.

## Size

- If you add 100 lines where 20 would do, stop and simplify.
- Do not add configuration, options, or extension points nobody asked for.
