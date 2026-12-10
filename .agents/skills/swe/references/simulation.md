# Simulation tests

Load when a test targets ordering, concurrency, retries, or faults across components. Deterministic simulation testing (DST) runs the real code against simulated time, randomness, network, and storage. A seed drives every choice, so any failure replays exactly. Tool names for each language live in `go.md` and `python.md`.

Sources: FoundationDB's simulation testing, TigerBeetle's VOPR (safety, liveness, and protocol-aware simulation), Antithesis.

## When to use

- The code has concurrency, retries, timeouts, or I/O across several components.
- Bugs depend on ordering: a message arrives late, a crash hits between two writes, two clients race.
- Unit and integration tests pass, but production shows rare failures nobody can reproduce.

Do not use simulation for pure functions. Use a property test (see `testing.md`).

## 1. Control every source of nondeterminism

Put each source behind a seam the test owns. The production code receives it through a constructor or parameter.

| Source | Seam | Simulated version |
|---|---|---|
| Time | Clock with "now" and timers | Virtual clock the simulator advances |
| Randomness | Injected generator | Generator seeded from the run seed |
| Network | Transport interface | In-memory network that delays, drops, duplicates, and reorders |
| Storage | Store interface | In-memory store that fails writes, tears writes, and loses unsynced data on crash |
| Scheduling | Caller decides what runs next | Simulator picks the next event from a seeded queue |

Run the whole simulated system on one thread, as FoundationDB does. The simulator delivers one event at a time. Real threads and real schedulers break replay.

## 2. Build the simulator loop

1. Read the seed from a flag or environment variable. Generate one if absent. Print it before the run starts.
2. Build the system from the real code and the simulated dependencies, all derived from the seed.
3. **Safety phase.** Run a random workload: client operations mixed with faults. Each step picks one event from the seed. After every step, check the `always` invariants. Stop at the first violation and print the seed and step number.
4. **Liveness phase.** Pick a core: the minimum set of components that must stay available, such as a quorum. Restart and reconnect every core component. Keep faults outside the core permanent. Run without new faults, then check within a timeout that the core makes progress: requests complete, replicas converge, queues drain. (TigerBeetle's liveness mode. Healing everything hides bugs that only appear while part of the system stays down.)
5. At the end, check the `sometimes` targets.

Keep a simple model of the expected state next to the real system when one exists, such as a map of committed values. Compare the system to the model in the `always` checks.

## 3. Properties

- `always`: must hold after every step. Examples: no acknowledged write is lost; balances sum to zero; at most one leader per term.
- `sometimes`: must happen at least once across the run or the seed batch. Examples: a crash during a write; a retry that succeeds; a partition that heals. A `sometimes` target that never fires means the workload never reached that state, so the `always` checks proved nothing about it.
- Check invariants at every layer, not only at the public API. Black-box checks miss internal divergence. Examples: replicas agree on each committed entry; checksums of replicated state match.
- Keep cheap invariant checks in production code. Run expensive global checks, such as comparing all replicas, only in simulation.
- If the repo already depends on the Antithesis SDK, use its `Always`, `Sometimes`, `Reachable`, and `Unreachable` assertions. Do not add the SDK otherwise.

## 4. Faults

Inject faults as workload events, from the seed:

- Network: drop, delay, duplicate, reorder, partition, heal.
- Network "swizzle-clog" (FoundationDB): pick a random subset of nodes, clog their connections one by one, then unclog them in a random order. It finds deep bugs that single partitions miss.
- Process: crash and restart. Keep durable state, lose volatile state. Slow one process down.
- Storage: failed write, torn write, unsynced data lost on crash, slow sync.
- Time: clock jumps forward, timers fire late.

Use swarm testing. Each seed turns off a random subset of fault types and operations. Some bugs only appear when one fault type is absent and another dominates.

## 5. Run and replay

- Run a short batch (for example 100 seeds) in the normal test run, and a long batch (thousands of seeds, time-boxed) in CI or on demand.
- Replay a failure with the printed seed. The same seed must produce the same trace.
- Shrink a failing run: cut steps from the end and disable fault types one at a time, while the failure still reproduces.
- Add every fixed failing seed as a fixed regression case.

## 6. Check determinism

Run the same seed twice and compare the event traces. If the traces differ, find the leak before trusting any result. Common leaks: unordered map or set iteration, the wall clock, global randomness, real threads, real network calls.
