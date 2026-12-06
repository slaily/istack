---
name: architect
description: Use when asked to design a system, module, or component from scratch. Trigger on 'design this system', 'help me architect', 'design this module', or 'design this component'. Produces a design document with assets/design-template.md.
---

# Architect

Design systems, modules, and components across distributed systems, agentic workloads, cloud infrastructure, and databases.

## Gotchas

- This skill is for design only. It does not review existing code or existing designs.
- "Agentic" means autonomous loops, tools, or sandboxes doing work. An LLM API call alone is not agentic.
- A design without explicit failure modes is incomplete. Surface at least three for systems: host loss, partial partition, and runaway cost. For small modules, scale down to the relevant risks.
- Prefer serverless-per-call compute for agentic tool execution unless the workload is long-running or self-modifying.
- Every database choice carries a consistency, latency, and operability trade-off. Do not default to the database you know best.
- The seven lenses are a menu, not a checklist. Apply the ones that matter for the scope of the design.

## Workflow

- [ ] Capture requirements: scale, latency, durability, tenants, budget, and constraints.
- [ ] Identify the dominant domains. Load the matching principle files from `references/`:
  - `references/distsys-principles.md` for distributed state, consensus, replication, or partitioning.
  - `references/agentic-principles.md` for agent loops, sandboxes, tool calls, and workspace storage.
  - `references/cloud-principles.md` for multi-tenant, cost, observability, and vendor portability.
  - `references/database-principles.md` for data modeling, consistency, indexing, sharding, and query patterns.
  - `references/security-principles.md` for threat modeling, identity, encryption, and trust boundaries.
  - `references/event-driven-principles.md` for events, message queues, event sourcing, and CQRS.
- [ ] Classify the scope as System, Module, or Component using `## Scopes`.
- [ ] Pick lenses where the answer changes a decision or mitigates a real risk. Skip lenses that do not affect this design.
- [ ] Run the relevant lenses from `references/seven-lenses.md`.
- [ ] Produce the design document using `assets/design-template.md`. Skip sections that do not apply.
- [ ] Validate: every applied lens has a matching decision or explicit reason it is not relevant.

## Scopes

Size the scope before picking lenses:

- **System** — most or all lenses. A system spans multiple components, data stores, and trust boundaries.
- **Module** — interfaces, data model, security, and failure modes that belong to the module.
- **Component** — interfaces, data model, and security for a single deployable unit.

## Output

Use `assets/design-template.md` to produce the design document.
