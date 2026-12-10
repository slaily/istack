# Simulation tests

Load when a test targets ordering, concurrency, retries, or faults across components. Follow `testing.md` too. Go tool names live in `go.md`.

## Principles

- One seed drives every choice, so every failure replays exactly.
- Run the real code against simulated time, randomness, network, and storage.
- Check safety after every step and liveness after faults stop.
- A simulation proves nothing about states it never reached.

## Best practices

- Use simulation for concurrency, retries, timeouts, and I/O across components, and for rare production failures nobody can reproduce.
- Put time, randomness, network, storage, and scheduling behind seams the test owns.
- Simulate the network so it delays, drops, duplicates, and reorders messages.
- Simulate storage so it fails writes, tears writes, and loses unsynced data on crash.
- Run the whole simulated system on one thread; the simulator delivers one event at a time.
- Read the seed from a flag or environment variable, generate one if absent, and print it first.
- Safety phase: run a random workload of operations and faults, and check `always` invariants after every step. Stop at the first violation and print the seed and step.
- Liveness phase: pick a core (such as a quorum), restart and reconnect it, keep faults outside the core permanent, stop new faults, and check within a timeout that the core makes progress.
- Check `sometimes` targets at the end of the run.
- Compare the system against a simple model of the expected state when one exists.
- Check invariants at every layer, including cross-replica agreement and state checksums.
- Keep cheap invariant checks in production code; run expensive global checks only in simulation.
- Inject faults as seeded workload events: network drop, delay, duplicate, reorder, partition, heal; crash and restart; slow process; failed, torn, or lost writes; clock jumps; late timers.
- Use swizzle-clog: clog a random subset of nodes one by one, then unclog them in random order.
- Use swarm testing: each seed turns off a random subset of fault types and operations.
- Run a short seed batch in the normal test run and a long, time-boxed batch in CI.
- Shrink a failing run: cut steps from the end and disable fault types one at a time.
- Keep every fixed failing seed as a regression case.
- Run the same seed twice and compare traces before trusting results.
- Use the Antithesis SDK assertions only if the repo already depends on it.

## Anti-patterns

- Simulation for pure functions → property test.
- Real clock, global randomness, real threads, or real network in simulated code → seams the simulator controls.
- Iterating unordered maps or sets where order affects the run → sort first.
- Healing every fault before the liveness check → keep faults outside the core.
- Only black-box checks at the public API → invariants at every layer.
- `always` checks with no `sometimes` targets → prove the interesting states were reached.
- Every fault type enabled in every run → swarm testing.
- Seed not printed → print it before the run.
- A seed that does not replay, ignored → find the nondeterminism leak first.
