# Database principles

Use this file when the design involves choosing, modeling, or scaling a database.

## Choose by access pattern

- **Transactional workloads with strong consistency:** use a relational database.
- **High-write streams, logs, time-series:** use a column store or append-optimized engine.
- **Document-shaped data with flexible schemas:** use a document database.
- **Graph traversals and relationship-heavy queries:** use a graph database.
- **Caching and session state:** use an in-memory key-value store with TTL.
- **Search and ranking:** use a search index, not a general-purpose database.
- **Edge or local-first workloads:** use an embedded or sync database. Replicate centrally when online.
- **Financial ledgers or balances:** use a database designed for strict serializability and deterministic state machines.

## Data modeling

- Model around access patterns, not perfect normalization.
- Define primary access paths before choosing indexes.
- Avoid hot rows and hot partitions. Spread write load across keys or shards.
- Use foreign keys and transactions when consistency across entities matters.
- Prefer immutable event logs for audit-heavy or event-sourced domains.
- Consider a block-based or entity-attribute-value model when the schema is user-defined or highly flexible.
- Use database-per-tenant when isolation and per-tenant branching matter more than shared storage efficiency.

## Consistency and isolation

- Default to ACID for financial, inventory, and identity data.
- Use strict serializability for ledgers, balances, and any state where reordering writes changes the outcome.
- Use eventual consistency only when the business accepts stale reads.
- Understand the database's default isolation level. Many default to read committed, which allows anomalies the application must handle.
- Use optimistic locking for contended records instead of long transactions.

## Scaling

- Read replicas improve read throughput but add replication lag. Route only lag-tolerant reads to them.
- Sharding splits data by a key. Choose the shard key carefully; resharding is expensive.
- Caching reduces database load but introduces consistency windows. Define the invalidation strategy up front.
- Connection pooling prevents the database from drowning in client connections.
- For serverless relational databases, use connection pooling or HTTP-based query APIs to avoid connection limits from ephemeral compute.

## Reliability

- Replicate to at least one other availability zone or region before acknowledging critical writes.
- Test backup restore, not just backups.
- Keep schemas versioned and migrations reversible.
- Use non-blocking schema changes for large tables. Online migration tools prevent long locks.
- Monitor slow queries, lock wait time, and replication lag.

## Schema evolution

- Treat schema changes like code changes: branch, review, and deploy them incrementally.
- Use database branching so development and staging environments do not share production schema state.
- Validate migrations against a copy of production data when possible.
- Keep rollbacks ready before deploying schema changes that touch critical paths.

## Anti-patterns

- Using one database for every workload.
- Storing large blobs in a transactional row store.
- N+1 queries from nested loops.
- Using the database as a message queue.
- Sharing one schema across unrelated bounded contexts.
- Treating an edge or embedded database as a single source of truth without a reconciliation story.
- Running blocking `ALTER TABLE` on large production tables without a migration strategy.
