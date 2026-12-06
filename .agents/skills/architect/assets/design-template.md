# Design document

## 1. Summary

One paragraph: what is being built, for whom, and the key constraint.

## 2. Components and data flow

List the components, their responsibilities, and how data moves between them.

## 3. Design decisions

For each major decision, state the decision, the rationale, the trade-offs, and the risks:

```
Decision: Use serverless per-call execution for agent tool calls.
Rationale: Agent sessions spend most of their time waiting. Serverless per-call compute matches the duty cycle.
Trade-offs: Long-running dev servers or self-modifying agents need a separate persistent sandbox path.
Risks: Cold start, per-call timeout, output size limits.
```

## 4. Data model

Key entities, relationships, access patterns, and the chosen database(s) with justification.

## 5. Failure modes

| Scenario | What the user sees | How the system recovers |
|---|---|---|
| Host loss | ... | ... |
| Partial partition | ... | ... |
| Runaway cost | ... | ... |

## 6. Security considerations

Trust boundaries, authentication, authorization, encryption, and secrets handling.

## 7. Cost and operability

- Idle cost estimate.
- Scaling bottleneck.
- Observability approach: metrics, logs, traces, and alerts.
- Testing and deployment approach.
- Migration path.


