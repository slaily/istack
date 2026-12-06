---
name: framing
description: Frame a problem before shaping or building it. Trigger on 'frame this', 'frame the problem', 'define the problem', 'should we build this', 'what is the real problem', or when the user has a raw feature request and needs to clarify business value and appetite.
---

# Framing

Turn a raw request or complaint into a well-framed problem worth shaping.

## Gotchas

- Framing is not shaping. Do not sketch solutions or compare implementations here.
- A frame without a time/scope boundary is not ready to hand off.
- The appetite is a cap, not a guess. If the problem cannot fit, reframe or reject it.
- Capture source material verbatim. Do not paraphrase requests into your own words.
- If the business is not willing to commit time to shape the problem, the frame is not go.

## Principles

1. **Problem before solution.** Define what is broken before deciding how to fix it.
2. **Business value is the gate.** The business must agree the problem matters enough to shape.
3. **Narrow to fit.** A wide problem is not actionable. Cut scope until it can fit an appetite.
4. **Time is a constraint, not a forecast.** The appetite caps the investment; the solution bends to fit.

## Workflow

- [ ] **Capture the source.** Record the raw request, complaint, or observation verbatim.
- [ ] **Identify who knows.** Find the subject matter expert, product manager, or business person with firsthand knowledge.
- [ ] **Run a framing session.** Ask: who is affected, how much does it matter, and what else competes for attention?
- [ ] **Define the problem.** State who is affected, what is broken, and why it matters.
- [ ] **Define the outcome.** State what success looks like without prescribing the solution.
- [ ] **Set the appetite.** Agree on the time/scope boundary. State what is out.
- [ ] **List no-gos.** Call out the wrong directions people might take. This guards the solution space.
- [ ] **Confirm frame go.** Check the strong-frame criteria below.

## Output

Produce `frame.md` using `assets/frame-template.md`.

A well-framed problem contains:

- **Source** — verbatim raw material.
- **Problem** — who, what, why.
- **Outcome** — what success looks like.
- **Appetite** — time box and out-of-scope items.
- **No-gos** — wrong directions or use cases explicitly excluded.
- **Open questions** — what must be answered before solution work starts.

## Strong-frame criteria

A frame is ready when:

- The problem names a specific actor and pain.
- The outcome does not describe a solution.
- The appetite is a fixed time or scope cap.
- At least one no-go is listed, or the user explicitly says none are needed.
- The user confirms the frame is worth a shaping session.

## Appetite

The appetite is a fixed boundary, not an estimate. Examples:

- "Two weeks of shaping time."
- "A six-week build cycle."
- "A small change that ships this month."

If the problem cannot fit the appetite, narrow the problem or reject the request.

## No-gos

No-gos prevent someone from reading the problem correctly but proposing the wrong kind of solution. Use them when:

- A common misunderstanding exists.
- An obvious-but-wrong direction keeps coming up.
- The user has already said "this is not about X."

Format as `Less about / More about` or a `No-gos` list.

## Validation

Before declaring frame go:

- [ ] Source is captured verbatim.
- [ ] Problem names a specific actor and pain.
- [ ] Outcome does not prescribe the solution.
- [ ] Appetite is a fixed time/scope boundary.
- [ ] At least one no-go is listed or explicitly waived.
- [ ] The user confirms the frame is worth a shaping session.
