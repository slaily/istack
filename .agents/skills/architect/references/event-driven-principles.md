# Event-driven principles

Use this file when components communicate through events, message queues, or event logs.

## When to use events

- Use events when the producer does not need an immediate response.
- Use events to decouple teams, components, or release cycles.
- Use events to buffer load during traffic spikes.
- Prefer direct API calls when the caller needs a synchronous answer or strong consistency.

## Event design

- Design events as facts, not commands. Name them in past tense: `OrderPlaced`, not `PlaceOrder`.
- Keep events small. Include only the data subscribers need, plus identifiers for lookups.
- Use a stable schema with versioning. Never rename or remove fields without a version bump.
- Include a correlation ID and causation ID for tracing.

## Delivery guarantees

- At-most-once: messages may be lost. Acceptable for metrics or logs.
- At-least-once: messages are delivered one or more times. Subscribers must be idempotent.
- Exactly-once: the hardest guarantee. Usually implemented as idempotent at-least-once delivery.
- Default to at-least-once with idempotent consumers.

## Ordering and partitions

- Preserve order only within a partition keyed by an entity ID.
- Do not assume global order across partitions or across event types.
- Design consumers to handle out-of-order events within their partition if possible.

## Failure handling

- Use dead-letter queues for messages that fail processing after retries.
- Set a maximum retry count and backoff to avoid poison pills stalling the pipeline.
- Monitor lag, error rate, and dead-letter queue depth.
- Make reprocessing safe. Consumers must handle the same event twice.

## State and events

- Event sourcing stores state as a log of events. Rebuild state by replaying the log.
- CQRS separates read and write models. Writes emit events; read models project them.
- Both add complexity. Use them when the audit log or read flexibility justifies the cost.

## Anti-patterns

- Using events as a hidden request-response mechanism.
- Emitting events without subscribers, creating dead code and confusion.
- Building distributed transactions across event producers and consumers.
- Letting consumers depend on global ordering.
