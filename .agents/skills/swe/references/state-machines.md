# State machines

Load when the code has a status or state field, related booleans, or transitions spread across files.

## Principles

- Make the state machine explicit.
- Make illegal states unrepresentable.
- Check invariants after every transition.

## Best practices

- Define one state type and put every transition in one `transition(state, event) -> (state, error)` function or table.
- Reject invalid transitions with a typed error naming the from-state and the event.
- Keep state-specific data inside the state that owns it.
- Keep the transition function pure; do side effects in the caller after it succeeds.
- Run a named invariant check after every transition in tests, and after load and before save in production.
- Test with a table (one case per allowed and per invalid transition) and a stateful property test (random event sequences, faults from fakes, invariants after every step).
- Add a `simulation` test when the machine talks to other components over an unreliable network or storage.
- Suggest the `tla` skill when the machine spans several processes or nodes.

## Anti-patterns

- `status` strings compared across handlers → one state type and one transition function.
- Booleans that together encode state (`isActive`, `isDeleted`) → one state type.
- Nullable fields valid only in some states (`cancelledAt` on an active order) → move the data into that state.
- Deleting an unreached state from the check → fix the generators or preconditions.
