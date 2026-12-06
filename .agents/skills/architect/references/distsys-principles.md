# Distributed-systems principles

Use this file when the design involves distributed state, replication, consensus, partitioning, or coordination across machines.

## Core principles

- **Define the failure model.** State what you assume about network, host, and clock failures before claiming correctness.
- **Avoid shared mutable state.** Prefer immutable events, idempotent operations, or explicit ownership.
- **Make boundaries explicit.** Every service, partition, and replica should have a clear owner and consistency boundary.
- **Prefer async to synchronous coupling.** A remote call that blocks on another service couples their availability.
- **Avoid distributed transactions.** Use sagas, compensating actions, or idempotent at-least-once processing instead.
- **Test with deterministic simulation.** Replay scheduled faults to find bugs that only appear under concurrency or failure.

## State

- **Single source of truth.** One component owns each dataset. Others cache, derive, or subscribe.
- **Replicate before acknowledging.** To survive host loss, replicate writes to another machine or zone before `fsync()` or commit returns.
- **CAP trade-off.** Pick partition tolerance and either consistency or availability per dataset. Do not claim both for the same data.
- **Quorums.** Use majority or configurable quorums to avoid waiting for the slowest replica.

## Coordination

- **Avoid global locks.** Locks across machines fail when the lock holder disappears. Use leases with bounded expiry instead.
- **Idempotency.** Every mutating operation should be safe to retry. Use unique operation IDs or natural keys.
- **Backpressure.** Bounded queues shed load instead of cascading failures.
- **Timeouts and retries.** Set end-to-end timeouts. Retry with exponential backoff and jitter.

## Partitioning and scale

- **Partition by tenant or entity.** Avoid hot shards and single-writer bottlenecks.
- **Eventual consistency is fine for derived data.** Logs, metrics, and caches can lag. Payments and inventory usually cannot.
- **Reconcile, not just prevent.** Detect divergence with version vectors, checksums, or reconciliation jobs.

## Failure-mode checklist

- Host loss: do in-flight writes survive?
- Partial partition: can two sides both believe they are primary?
- Clock skew: does the design depend on synchronized clocks?
- Thundering herd: does recovery replay work to all clients at once?
- Distributed transaction fallout: what happens if a compensating action fails?
- State-machine determinism: does the same input sequence always produce the same state?
