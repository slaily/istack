---
name: shaping
description: Shape a solution for a framed problem. Trigger on 'shape this', 'let's shape', 'define the shape', 'create a package', or when the user has a well-framed problem and needs to compare solution options and slice them for build.
---

# Shaping

Guide a user from a framed problem to a build-ready package. A package combines the problem, a shaped solution, rabbit holes, no-gos, and vertical slices the team can demo.

## Gotchas

- Shaping starts from a framed problem. If the problem, outcome, or appetite is unclear, clarify them before sketching solutions.
- Shaping is not requirements gathering for its own sake. Stop when you can compare solutions and pick one.
- A fit check is binary: ✅ pass, ❌ fail. A mechanism you do not understand is ❌.
- If a selected shape has unknown mechanics, run a spike before slicing. You cannot slice what you do not understand.
- Changes ripple across documents. Update the shaping doc and slices doc together.

## Principles

1. **Shape one thing per time box.** Commit to finishing it.
2. **Shape with the right people.** Run live sessions with the SME and a senior engineer.
3. **Wiring first, polish last.** Shape the mechanism; high fidelity comes in build.
4. **Vertical slices.** Every slice must demo something clickable.

## What is a package

A package is the output of shaping. It contains:

- **Problem** — from the frame.
- **Appetite** — from the frame.
- **Solution** — the selected shape and breadboard.
- **Rabbit holes** — tricky details or risks worth calling out.
- **No-gos** — what is intentionally out of scope.
- **Slices** — vertical, demo-able increments for build.

## Workflow

- [ ] **Capture or confirm the frame.** Read `frame.md` if it exists, or capture problem, outcome, and appetite from the user. If any strong-frame criterion is missing, ask the user for it before continuing.
- [ ] **Gather requirements.** List ≤9 top-level requirements (R0, R1...). Status: Core goal, Must-have, Nice-to-have, Undecided, Out.
- [ ] **Sketch shapes.** Propose 2–4 mutually exclusive options (A, B, C...). Each part describes a mechanism to build.
- [ ] **Check fit.** Build a binary matrix: requirements × shapes. Mark unknowns as ❌.
- [ ] **Select and detail.** Pick the shape that fits the must-haves and appetite. Detail it into affordances and wiring.
- [ ] **Resolve flags.** Run spikes for any ⚠️ in the parts table.
- [ ] **Package and slice.** Add rabbit holes and no-gos. Break the breadboard into ≤9 vertical, demo-able slices.

## Strong-frame criteria

Before shaping, verify the input:

- The problem names a specific actor and pain.
- The outcome does not describe a solution.
- The appetite is a fixed time or scope cap.
- At least one no-go is listed or explicitly waived.
- The user confirmed the problem is worth solving.

If any criterion is missing, ask the user for the missing piece before sketching shapes.

## Requirements (R)

- Number R0, R1, R2...
- Keep ≤9 top-level items. Group related items as R3.1, R3.2...
- R states what is needed, not how it is satisfied.
- When a fit check reveals an implicit requirement, add it as a standalone R.

## Shapes (S)

- Use letters A, B, C... for mutually exclusive options.
- Use C1, C2... for parts of shape C.
- Use C3-A, C3-B... for alternatives within a part.
- Give each shape a short title that captures the approach.
- Parts must describe mechanisms to build, not constraints. Constraints belong in R.
- Extract shared logic into its own part so other parts can reference it.

## Fit check

The fit check is a binary decision matrix. Requirements are rows; shapes are columns.

```markdown
| Req | Requirement | Status | A | B |
|-----|-------------|--------|---|---|
| R0 | Full requirement text | Core goal | ✅ | ✅ |
| R1 | Full requirement text | Must-have | ❌ | ✅ |
```

Rules:

- Show full requirement text in every row.
- Shape columns contain only ✅ or ❌.
- Explain failures in a Notes section below the table.
- If a shape passes all checks but feels wrong, add the missing requirement to R and rerun.

### Macro fit check

Use for early-stage shapes when mechanisms are still unclear.

| Req | Requirement | Addressed? | Answered? |
|-----|-------------|:----------:|:---------:|
| R0 | Full requirement text | ✅ | ❌ |
| R1 | Full requirement text | ⚠️ | ❌ |

- **Addressed?** — Does the shape speak to this requirement at a high level? Use ✅, ⚠️, ❌.
- **Answered?** — Can you trace the concrete how? Use ✅ or ❌.
- Follow with a Gaps table listing missing sub-requirements or open questions.

## Breadboard

Turn the selected shape into concrete affordances and wiring.

- **UI affordances** — things users see and interact with: inputs, buttons, displays.
- **Non-UI affordances** — stores, handlers, queries, services.
- Use a Mermaid diagram grouped by place.
- Treat the tables as source of truth; the diagram follows them.
- Use **CURRENT** to describe the existing system baseline.

## Flags and spikes

- A part with an empty flag is understood.
- A part with ⚠️ is a flagged unknown.
- A flagged part fails the fit check.
- Run spikes in a separate file (`spike-[topic].md`) to resolve flags.
- Spike acceptance describes information gained, not a decision made.

A spike is done when you can describe the steps to implement the component, not when you have decided whether to proceed.

## Slicing

After breadboarding, break the shape into vertical implementation increments.

Rules:

- Maximum 9 slices.
- Each slice is independently demo-able.
- A slice without visible output is a horizontal layer, not a slice.
- Sequence by dependency and risk: unknown or risky mechanics first.

## Documents

| Document | Contains | Template |
|----------|----------|----------|
| `frame.md` | Source, problem, outcome, appetite, no-gos | Produced outside this skill or supplied by the user |
| `shaping.md` | R, shapes, fit check, selected shape, breadboard, rabbit holes, no-gos, slices | `assets/shaping-doc-template.md` |

## Validation

Before declaring shape go:

- [ ] A frame exists and passes the strong-frame criteria.
- [ ] R has ≤9 top-level items.
- [ ] Each shape has a title and mechanism-based parts.
- [ ] Fit check is binary and shows full requirement text.
- [ ] Selected shape has no unresolved flags, or each flag has an open spike.
- [ ] Breadboard tables are source of truth and diagram matches them.
- [ ] Rabbit holes and no-gos are listed.
- [ ] Slices are ≤9, vertical, and independently demo-able.
