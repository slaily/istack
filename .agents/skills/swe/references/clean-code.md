# Clean code

Load for any code change.

## Scope of change

- Change only what the task needs.
- Delete dead code instead of keeping it.
- When a change is hard, refactor first in its own commit, then make the change.
- Avoid: reformatting, renames, or refactors outside the task → a separate change.
- Avoid: commented-out code, unused parameters, or compatibility shims nobody needs → delete them.

## Structure

- Keep side effects at the edges and logic in pure functions.
- Duplicate twice, abstract on the third time.
- Inject dependencies through constructors or parameters.
- Use one word per concept across the codebase.
- Keep code that changes together in one place.
- Avoid: special-case `if` inside a function about something else → its own function, or handle it at the caller.
- Avoid: boolean flag parameter that switches behavior → two functions.
- Avoid: options, config, or extension points nobody asked for → remove them.
- Avoid: 100 lines where 20 would do → simplify.
- Avoid: globals and singletons → inject the dependency.
- Avoid: inheritance to reuse code → composition.
- Avoid: subtype that rejects or weakens what its parent promises → a separate type.
- Avoid: values that always travel together, or 4+ parameters → a parameter object.
- Avoid: function that mostly reads another type's fields → move it to that type.
- Avoid: wrapper or layer that only forwards calls → call the target directly.
- Avoid: reaching through a chain of objects (`a.b().c().d()`) → ask the nearest one.
- Avoid: the same switch on a type code in several places → one table or polymorphism.
- Avoid: calls that must happen in an order nothing enforces → pass each result to the next call.

## Naming

- Name by domain role, not by type.
- Avoid: `data`, `info`, `manager`, `helper`, `utils`, `tmp` → a domain name.

## Functions

- Use guard clauses and early returns instead of nesting.
- Keep one level of abstraction per function.
- Name a complex condition with a function or variable.
- Avoid: negated conditions (`if !notReady`) → state the positive.
- Avoid: function that changes state and returns a computed answer → separate the command from the query.

## Types and data

- Use domain types for IDs, money, and units.
- Parse input into a typed value at the boundary, so inner code does not check it again.
- Avoid: mutating an argument the caller still holds → return a new value.
- Avoid: magic numbers and strings → named constants.

## Errors

- Handle expected errors; assert on bugs.
- Validate once, at the boundary, and fail fast there.
- Add the action and the identifier when propagating an error.
- Avoid: logging and returning the same error → do one.
- Avoid: swallowed error → handle it, or comment why ignoring it is safe.
- Avoid: try/catch around code that cannot fail, or null checks for impossible cases → let it fail, or assert.
- Avoid: fallback default that hides a failure → return the error.
- Avoid: catching every exception → catch the specific ones you handle.
- Avoid: returning null for "none" → empty collection, optional, or error.

## Comments

- Comment why, not what.
- Avoid: comment that restates the code → delete it.
- Avoid: comment that narrates the edit ("changed X to Y", "now uses Z") → put it in the commit message.

## Assertions

- Assert preconditions on entry, postconditions before return, and invariants after each state change.
- Assert both what must hold and what must never hold.
- Pair critical checks: before a write and after the matching read.
- Fail checks in a way the runtime cannot disable.
- Avoid: `check(a && b)` → `check(a); check(b)`.
- Avoid: logging a failed assertion and continuing → fail; the state is already wrong.
