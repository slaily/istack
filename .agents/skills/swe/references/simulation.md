# Simulation tests

Load when a test targets ordering, concurrency, retries, or faults across components. Deterministic simulation testing (DST) runs the real code against fake time, randomness, network, and storage. A seed drives every choice, so any failure replays exactly. Approach adapted from TigerBeetle's VOPR and Antithesis.

## When to use

- The code has concurrency, retries, timeouts, or I/O across several components.
- Bugs depend on ordering: a message arrives late, a crash hits between two writes, two clients race.
- Unit and integration tests pass, but production shows rare failures nobody can reproduce.

Do not use simulation for pure functions. Use a property test of the `unit` kind.

## 1. Control every source of nondeterminism

Put each source behind a seam the test owns. The production code receives it through a constructor or parameter.

| Source | Seam | Simulation fake |
|---|---|---|
| Time | `Clock` with `Now()` and timers | Virtual clock the simulator advances |
| Randomness | Injected generator | Generator seeded from the run seed |
| Network | Transport interface | In-memory network that delays, drops, duplicates, and reorders |
| Storage | Store interface | In-memory store that fails writes, tears writes, and loses unsynced data on crash |
| Scheduling | Caller decides what runs next | Simulator picks the next event from a seeded queue |

- Go: use `testing/synctest` (Go 1.25+) for goroutines and timers. `synctest` makes time virtual but does not make goroutine interleaving deterministic. For exact replay, have the simulator deliver events one at a time from its seeded queue. Seed with `rand.New(rand.NewPCG(seed, seed))` from `math/rand/v2`. Never read the global `rand` or `time.Now` in simulated code.
- Python: run the system on one event loop with a virtual clock. Use `random.Random(seed)`, never the module-level `random`. Do not start threads in simulated code.

## 2. Build the simulator loop

1. Read the seed from a flag or environment variable. Generate one if absent. Print it before the run starts.
2. Build the system from the real code and the fakes, all derived from the seed.
3. Run a random workload: client operations mixed with faults. Each step picks one event from the seed.
4. After every step, check the `always` invariants. Stop at the first violation and print the seed and step number.
5. Stop injecting faults, let the system run, and check that it recovers: requests complete, replicas converge, queues drain. TigerBeetle calls this the liveness phase.
6. At the end, check the `sometimes` targets.

Keep a simple model of the expected state next to the real system when one exists, such as a map of committed values. Compare the system to the model in the `always` checks.

## 3. Properties: always and sometimes

- `always`: must hold after every step. Examples: no acknowledged write is lost; balances sum to zero; at most one leader per term.
- `sometimes`: must happen at least once across the run or across the seed batch. Examples: a crash during a write; a retry that succeeds; a partition that heals. A `sometimes` target that never fires means the workload never reached that state, so the `always` checks proved nothing about it.
- If the repo already depends on the Antithesis SDK, use its `Always`, `Sometimes`, `Reachable`, and `Unreachable` assertions. Do not add the SDK otherwise.

## 4. Faults

Inject faults as workload events, from the seed:

- Network: drop, delay, duplicate, reorder, partition, heal.
- Process: crash and restart. Keep durable state, lose volatile state.
- Storage: failed write, torn write, unsynced data lost on crash, slow fsync.
- Time: clock jumps forward, timers fire late.

Use swarm testing. Each seed turns a random subset of fault types and operations off. Some bugs only appear when one fault type is absent and another dominates.

## 5. Run and replay

- Run a short batch (for example 100 seeds) in the normal test run, and a long batch (thousands of seeds, time-boxed) in CI or on demand.
  - Go: a `-sim.seeds` flag or `SIM_SEEDS` env var read in `TestSim`.
  - Python: a `--sim-seeds` option in `conftest.py`, or Hypothesis `@settings(max_examples=...)` when Hypothesis drives the workload.
- Replay a failure with the printed seed. The same seed must produce the same trace.
- Shrink a failing run: cut steps from the end and disable faults one type at a time, while the failure still reproduces.
- Add every fixed failing seed as a fixed regression case.

## 6. Check determinism

Run the same seed twice and compare the event trace. If the traces differ, find the leak before trusting any result.
