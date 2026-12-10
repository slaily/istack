# State machines

Load when the code has a status or state field, related booleans, or transitions spread across files.

## Principles

- Make the state machine explicit.
- Make illegal states unrepresentable.
- Check invariants after every transition.
- A randomized test proves nothing until it reaches every state.

## Best practices

- Spot an implicit machine: a `status` field compared in many places, booleans that change together, fields valid only in some states, the same guard copied into several handlers.
- Define one type for the states: an enum or a named type with constants.
- Replace related booleans with that one state type.
- Put every transition in one place: a `transition(state, event) -> (state, error)` function or a table of allowed moves.
- Reject an invalid transition with a typed error that names the from-state and the event.
- Keep state-specific data inside the state that owns it.
- Keep the transition function pure; do side effects in the caller after it succeeds.
- Write each invariant as a named check covering what must hold and what must never hold.
- Run the invariant check after every transition in tests, and after load and before save in production.
- Write a table test with one case per allowed transition and one per invalid transition.
- Write a stateful property test: random event sequences, invariants checked after every step, compared against a simple model when one exists.
- Let fakes fail, time out, or duplicate as generated actions.
- Count visited states during the run; fail after the run if a known state was never reached.
- Seed every run and print the seed.
- Add a `simulation` test when the machine talks to other components over a network or storage that can fail.
- Suggest the `tla` skill when the machine spans several processes or nodes.

## Anti-patterns

- `status` strings compared across handlers → one state type and one transition function.
- Booleans like `isActive` + `isDeleted` that encode state → one state type.
- Nullable fields valid only in some states (`cancelledAt` on an active order) → move the data into that state.
- Side effects inside the transition function → do them in the caller.
- Property test that never leaves the initial state → count states and fail on unreached ones.
- Deleting an unreached state from the check → fix the generators or preconditions.
