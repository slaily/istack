# The seven lenses

Use this file when running a design through the lenses in `SKILL.md`. Run only the lenses that matter for the mode and scope.

## 1. State and durability

- Where is the authoritative copy of each dataset?
- What happens when the host, process, or region holding it is lost?
- Does the durability boundary match the failure domain? For example, `fsync()` returning from local disk does not survive host retirement.

## 2. Compute model

- Is compute held per session, per call, or per task?
- For agentic workloads, default to serverless-per-call with durable shared storage.
- For durable agents that survive process restarts, model the run as a state machine with checkpointed phases.
- Use long-lived sandboxes only for self-modifying agents, dev servers, or continuous compute.

## 3. Interfaces and contracts

- What are the public interfaces between components? APIs, events, queues, or shared storage?
- Are interfaces synchronous or asynchronous? Prefer async when callers do not need an immediate answer.
- Are contracts versioned? Can a consumer upgrade independently of a producer?

## 4. Data model and databases

- What entities exist, how do they relate, and how will they grow?
- Which access patterns are critical? Optimize the schema and indexes for them.
- Is consistency required, or can reads lag? Choose the database and isolation level accordingly.
- How will the data be partitioned or sharded as it grows?

## 5. Scalability and coupling

- Which components share fate? Which scale independently?
- Are there single points of contention: one database, one queue, one lock, one leader?
- Is fan-in or fan-out bounded?

## 6. Security and trust boundaries

- Who can call what? Authenticate and authorize at every boundary.
- Where is data encrypted in transit and at rest?
- What happens if a tenant escapes its boundary, a secret leaks, or an agent runs untrusted code?
- Apply least privilege to every component and every call.

## 7. Failure modes, cost, and operability

- List at least three: host loss, partial partition, runaway cost.
- For each, state what the user sees and how the system recovers.
- What does the design cost when idle?
- How do you observe, debug, and migrate away from each component?
- Is data stored in a portable format?
