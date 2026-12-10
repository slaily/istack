# Simulation tests

Load when a test targets ordering, concurrency, retries, or faults across components.

## Principles

- One seed drives every choice, so every failure replays exactly.
- Run the real code against simulated time, randomness, network, and storage.
- Check safety after every step and liveness after faults stop.

## Best practices

- Put time, randomness, network, storage, and scheduling behind seams the test owns.
- Run the simulated system on one thread; the simulator delivers one event at a time.
- Print the seed before the run; read it from a flag or environment variable.
- Safety phase: random operations mixed with seeded faults; check `always` invariants after every step; stop at the first violation with seed and step.
- Liveness phase: pick a core (such as a quorum), restart and reconnect it, keep faults outside the core permanent, stop new faults, and check within a timeout that the core makes progress.
- Check `sometimes` targets at the end.
- Compare the system against a simple model of the expected state when one exists.
- Check invariants at every layer, including cross-replica agreement and state checksums. Run expensive global checks only in simulation.
- Faults: network drop, delay, duplicate, reorder, partition; crash and restart; slow process; failed, torn, or lost writes; clock jumps; late timers.
- Swizzle-clog: clog a random subset of nodes one by one, then unclog them in random order.
- Swarm testing: each seed turns off a random subset of fault types and operations.
- Run a short seed batch with the unit run and a long, time-boxed batch in CI.
- Shrink a failure by cutting steps and disabling fault types; keep the fixed seed as a regression case.
- Run the same seed twice and compare traces before trusting results.
- Use Antithesis SDK assertions only if the repo already depends on it.

## Anti-patterns

- Simulation for pure functions → property test.
- Real clock, global randomness, real threads, or real network in simulated code → simulator-controlled seams.
- Healing every fault before the liveness check → keep faults outside the core.
- Only black-box checks at the public API → invariants at every layer.
- A seed that does not replay, ignored → find the nondeterminism leak first: unordered iteration, wall clock, global randomness, real scheduling.
