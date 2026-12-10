# State machines

Load when the code has a status or state field, several related booleans, or transitions spread across files. Approach adapted from TigerBeetle (assertions everywhere, deterministic simulation) and Antithesis (`always` and `sometimes` properties).

## Spot an implicit state machine

- A `status` string or enum that several functions compare and assign.
- Two or more booleans that change together: `isActive`, `isDeleted`, `isVerified`.
- A field that is only valid in some states: `cancelledAt` set while `status == "active"`.
- The same `if status == ...` guard copied into several handlers.

## Make it explicit

- Define one type for the states. Go: a named type with constants. Python: an `Enum`.
- Replace related booleans with that one state type when their combinations encode the state.
- Put every transition in one place: a `transition(state, event) -> (state, error)` function or a table of allowed `(from, event) -> to` entries.
- Reject an invalid transition with a typed error (`ErrInvalidTransition` / `InvalidTransition`) that names the from-state and the event.
- Make illegal states unrepresentable. Keep state-specific data in the state that owns it, not in nullable fields on the parent.
- Keep the transition function pure. Do side effects (persist, publish, notify) in the caller after the transition succeeds.

## Check invariants

- Write each invariant as a named function: `checkInvariants(order) error` or `check_invariants(order) -> None`.
- Assert the positive and the negative space: what must hold, and what must never hold. Example: a shipped order has a tracking number, and a pending order has none.
- Call the invariant check after every transition in tests, and at trust boundaries in production code: after a load, before a save.
- Pair critical checks. Check the same property before a write and after the matching read.
- Follow `clean-code.md` ("Assertions") for how to fail an invariant check in Go and Python.

## Test the machine

1. **Transition table test.** One table-driven or parametrized case per allowed transition, plus cases for invalid transitions that expect the typed error. This test proves every transition is reachable.
2. **Stateful property test.** Generate random sequences of events, apply them, and check the invariants after every step.
   - Python: `hypothesis.stateful.RuleBasedStateMachine` with `@rule`, `@precondition`, and `@invariant`. Expose it with `TestX = XMachine.TestCase`.
   - Go: `pgregory.net/rapid` with `t.Repeat(map[string]func(*rapid.T){...})`. Put the invariant check under the `""` key so it runs after every action.
   - Compare against a simple model when one exists: an in-memory map or list that holds the expected state.
3. **Inject faults through fakes.** Let the fake store or fake network fail, time out, or return duplicates as one of the generated actions. Check that the invariants still hold.
4. **Prove the run reached the interesting states.** A property test that never leaves the initial state passes without testing anything.
   - Python: call `hypothesis.event(f"state={s}")` in each rule and run with `--hypothesis-show-statistics`. Every state must appear.
   - Go: count visited states in a map declared outside `rapid.Check`. After `rapid.Check` returns, `t.Fatalf` if a known state was never reached.
   - If a state never appears, fix the generators or preconditions. Do not delete the state from the check.
5. **Keep runs reproducible.** Inject the clock and seed randomness. Use `testing/synctest` (Go 1.25+) for timers and goroutines. Rerun a failure with the seed or failure file the tool prints.

## When to go further

If the machine talks to other components over a network or storage that can fail, test it in `simulation` mode.

If the state machine spans several processes or nodes, with retries, leader election, or exactly-once delivery, the design itself can be wrong. Suggest the `tla` skill to model-check the design before more code is written.
