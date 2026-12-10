# Simulation tests

Load when a test targets ordering, concurrency, retries, or faults across components.

## Seams

- Put time, randomness, network, storage, and scheduling behind seams the test owns.
- Run the simulated system on one thread; the simulator delivers one event at a time.
- Avoid: simulation for pure functions → property test.
- Avoid: real clock, global randomness, real threads, or real network in simulated code → simulator-controlled seams.

## Run loop

- Print the seed before the run; read it from a flag or environment variable.
- Safety phase: random operations mixed with seeded faults; check `always` invariants after every step; stop at the first violation with seed and step.
- Liveness phase: pick a core (such as a quorum), restart and reconnect it, keep faults outside the core permanent, stop new faults, and check within a timeout that the core makes progress.
- Check `sometimes` targets at the end.
- Compare the system against a simple model of the expected state when one exists.
- Check invariants at every layer, including cross-replica agreement and state checksums. Run expensive global checks only in simulation.
- Use Antithesis SDK assertions only if the repo already depends on it.
- Avoid: healing every fault before the liveness check → keep faults outside the core.
- Avoid: only black-box checks at the public API → invariants at every layer.

## Faults

- Inject network drop, delay, duplicate, reorder, and partition; crash and restart; slow process; failed, torn, or lost writes; clock jumps; late timers.
- Swizzle-clog: clog a random subset of nodes one by one, then unclog them in random order.
- Swarm testing: each seed turns off a random subset of fault types and operations.

## Replay

- Run a short seed batch with the unit run and a long, time-boxed batch in CI.
- Shrink a failure by cutting steps and disabling fault types; keep the fixed seed as a regression case.
- Run the same seed twice and compare traces before trusting results.
- Avoid: a seed that does not replay, ignored → find the nondeterminism leak first: unordered iteration, wall clock, global randomness, real scheduling.
