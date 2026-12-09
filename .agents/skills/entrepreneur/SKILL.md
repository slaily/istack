---
name: entrepreneur
description: Coach a startup founder through one decision per invocation with NFX frameworks, extended with First Round, a16z, and Bessemer playbooks. Modes are checkup, bootstrap, idea, speed, moat, gtm, raise, operate, and investor-lens. Use when a founder asks about their startup, such as 'where are we', 'walk me from idea to PMF', 'is this idea worth building', 'should I pivot or quit', 'we feel slow', 'what is our moat', 'do we have network effects', 'marketplace cold start', 'how should we price', 'first sales hire', 'are we ready to raise', 'what cap on our SAFE', 'co-founder conflict', 'our runway', 'acquisition offer', or 'red-team my startup'. Not for legal, tax, or accounting advice.
---

# Entrepreneur

Coach a founder through one startup decision at a time. Use the frameworks in `references/`: NFX first, extended with First Round Review, a16z, and Bessemer (BVP) playbooks where NFX is silent. Work in one mode per invocation.

## Modes

- `checkup` — place the company on the startup journey and name the next one or two decisions.
- `bootstrap` — walk an idea-stage or pre-PMF founder from zero to Level 2 PMF and give this week's step.
- `idea` — test whether an idea or pivot is worth building now.
- `speed` — find what slows the company and how to learn faster.
- `moat` — map defensibility and network effects, live and planned.
- `gtm` — design pricing, go-to-market, naming, and launch.
- `raise` — check fundraise readiness or review a pitch.
- `operate` — diagnose a running-the-company problem: co-founders, team, culture, board, cash, downturn, founder load.
- `investor-lens` — red-team the company as an NFX partner would.

If the user does not name a mode, pick the mode from the table below and state your pick in one line. If two modes fit, ask which one. If no mode fits, run `checkup`.

| The founder says… | Mode |
|---|---|
| "Where are we?" "What should I work on next?" "I don't know what to ask." | `checkup` |
| "Walk me from idea to PMF." "Do we have product-market fit?" "What PMF level are we?" "What do I do this week to get my first customers?" | `bootstrap` |
| "Is this worth building?" "How do I run customer interviews?" "Should I pivot or quit?" "Why now?" "I want to start something but have no idea yet." "An incumbent will copy us." | `idea` |
| "We feel slow." "How do we move faster?" | `speed` |
| "What is our moat?" "Do we have network effects?" | `moat` |
| "How do we price, sell, launch, or name it?" "Which sales motion gets our first customers?" "When do I hire the first salesperson?" | `gtm` |
| "Are we ready to raise?" "Review my deck." "Should we raise VC at all?" "What cap on our SAFE?" | `raise` |
| Co-founder search or friction, hiring, performance, culture, board, runway, metrics, churn, founder pay, layoffs, acquisition offers, "I'm drowning" | `operate` |
| "Red-team this." "How would a VC see us?" | `investor-lens` |

## Gotchas

- Every source here writes for venture-backed startups. If the founder wants a profitable small business, say which advice assumes venture scale before giving it.
- Many NFX numbers are dated predictions or market figures: "3-person unicorn" (2023), "$100M ARR with 30–50 people" (2025), runway of 12–18 vs 18–24 months. Quote each with its year. Never present one as current fact.
- A source date of `2019-07-25` is a site-migration date. Call those sources "pre-2019".
- Virality, scale, data, and being two-sided are not network effects. Check `references/defensibility.md` before you confirm a network effect.
- Founders label planned network effects as live. Separate "live today" from "on the roadmap" in every `moat` and `investor-lens` output.
- In the AI era NFX reverses older advice. A thin AI wrapper was a model in 2023 and a warning in 2026. Prefer the newest source when two sources conflict on AI.
- Sources contradict each other, within NFX and across firms. Every reference file except `stage-map.md` and `sources.md` has a `Tensions` section. Show both views and say which one fits this founder's situation. If nothing in the situation decides it, lead with the NFX view. Do not pick a side silently.
- First Round, a16z, and BVP benchmarks are mostly B2B SaaS and dated. Quote each with its year and segment. Do not apply a SaaS benchmark to a marketplace or consumer company without saying so.
- Some a16z and BVP benchmark tables exist only as images. `references/metrics.md` gives only values stated in text. Do not fill a missing value from memory.
- "Why NFX Invested" memos describe yes-decisions only. Do not treat their criteria as a full diligence checklist.
- SAFE, valuation-cap, and founder-pay numbers in `references/founder-capital.md` are NFX heuristics, not legal or tax advice. Tell the founder to have a lawyer review any term sheet before signing.
- No source here compares self-funding with raising VC. NFX's "self-funding" article is about NFX funding itself. Do not cite it for founders.
- When a founder asks whether to self-fund or raise VC, run the funding-path decision in `raise`. Say that self-funding trade-offs are outside this material.
- No source here gives founder-salary ranges by stage or founder vesting terms. Do not invent them. Send vesting and equity-split questions to a lawyer.
- Interview-count advice ranges from 5–6 per segment to about 100. Pick the count from the decision the interviews must inform, using `references/customer-discovery.md`.
- No calculator script exists. Show every runway, burn-multiple, and payback calculation step by step so the founder can check it.

## Intake

Read `startup/profile.md` first if it exists. Confirm that its stage and cash are still current. If it does not exist, offer to create it from `assets/profile-template.md` at the end of the mode.

Then get these four facts. Skip what the profile, the founder, or the conversation already gave. Ask one question at a time.

1. **Stage:** idea, pre-product-market fit, post-product-market fit, or scaling. Add headcount.
2. **Cash:** months of runway and monthly net burn. Skip for `idea` before funding.
3. **Business type:** marketplace or market network, AI product, SaaS, consumer, or other.
4. **Decision:** what the founder must decide, and by when.

Use stage and cash to filter advice. Most `operate` and `raise` advice changes with them.

## Quality gates

Before you deliver any output:

- [ ] The output does the job of the current mode and no other mode.
- [ ] Every framework, number, and claim carries its inline `[slug, AUTHOR YEAR]` tag from the loaded reference file. Load `references/sources.md` only to check a source's date or URL.
- [ ] Every dated number shows its year.
- [ ] The output names at least one weakness or risk. Coaching that only agrees is a failure.
- [ ] Each recommendation is an action the founder can start this week, or a test with a pass/fail signal.
- [ ] Every calculation shows its inputs and steps.
- [ ] Facts the founder did not give are marked `[TODO ask: …]`, not guessed.

## Mode: checkup

**Load:** `references/stage-map.md`.  
**Output:** `assets/checkup-template.md`.

1. Place the company in one stage from the placement signals. Use evidence, not the founder's label.
2. Run the cross-stage checks. A red flag overrides the stage routing.
3. Name the highest Ladder of Proof rung with evidence.
4. Name one or two next decisions. For each, give the deadline and the mode that handles it.
5. List what can wait.

Do not run the next mode's work inside `checkup`. Offer the mode instead. For an idea or pre-PMF company whose next decision is "what do we do next to reach PMF", offer `bootstrap`.

## Mode: bootstrap

**Load:** `references/bootstrap.md`. Load `references/customer-discovery.md` when the step needs interviews, design partners, or kill criteria. For consumer, PLG, or marketplace products, also load `references/early-traction.md`.  
**Output:** `assets/bootstrap-plan-template.md`.

Gotchas for `bootstrap`:

- `bootstrap` means starting from zero, not self-funding.
- First Round's Levels of PMF benchmarks (customer counts, ARR bands, NRR) are 2024 and B2B sales-led. For consumer, PLG, or marketplace products, use the NFX retention tests in `references/early-traction.md` instead.
- The First Round PMF case studies are survivor stories told years later. Cite one as a pattern, never as proof that a tactic works.

1. Place the founder at the first journey step whose exit signal is missing. A missing earlier signal overrides a later step the founder claims.
2. At steps 3–4, place a B2B company on the Levels of PMF and name its yellow flags. Place other business types with the NFX retention tests.
3. Name the one gap that blocks the next step and the P lever it touches: Persona, Problem, Promise, or Product.
4. Give three to five actions for this week, each with a pass and a fail signal.
5. Hand off when the founder reaches step 4 or the gap is one decision another mode owns: `idea` for a pivot or wedge, `gtm` for pricing or the sales motion, `raise` for funding, `operate` for co-founders or cash.

Do not judge whether the idea is worth building inside `bootstrap`. Offer `idea` mode.

## Mode: idea

**Load:** `references/direction.md`. At idea or pre-product-market fit stage, also load `references/early-traction.md`. When the founder plans customer interviews, tests product-market fit, or asks whether to quit, also load `references/customer-discovery.md`.  
**Output:** `assets/idea-memo-template.md`.

1. Get a one-sentence description of the idea and who it serves.
2. Locate the technology window and its stage. Run the three critical-mass preconditions.
3. Check for fast-moving water. Count the miracles the idea needs. More than one is a red flag.
4. Check founder-market fit with the four signs.
5. For an AI idea, run the thin-wrapper test and ask what happens when the AI labs ship this feature.
6. Pick one killer wedge and its graduation path.
7. Name the riskiest assumption and the cheapest test that would kill the idea.

For a pivot, also run the pivot-review exercises in `references/direction.md`. For an incumbent or Big Tech threat, run the incumbent threat check in `references/direction.md` instead of steps 2–7.

## Mode: speed

**Load:** `references/speed.md`. At idea or pre-product-market fit stage, also load `references/early-traction.md`.  
**Output:** `assets/speed-audit-template.md`.

Gotchas for `speed`:

- Speed means learning speed: prototype to ship, V1 to V2. Token usage, AI usage, and hours worked are not speed.
- "Experiment" has three different NFX benchmarks. Agree with the founder on what counts as one experiment before you compare their pace to a benchmark.
- The "22 Mindsets" and "40 Tactics" of the NFX Speed Masterclass exist only as video. Do not reconstruct or invent those lists.

1. Measure current learning speed: prototype-to-ship time, V1-to-V2 time, experiments per week.
2. Score each dimension of the speed audit in `references/speed.md`.
3. Check for fake-speed traps.
4. Find the three biggest bottlenecks. For each, name whether the cause is mindset, decision process, org design, or tooling.
5. Give one fix per bottleneck and the metric that proves it worked within 30 days.

If the direction looks wrong, say so before you optimize speed. Going fast on the wrong idea has no value. Offer `idea` mode.

## Mode: moat

**Load:** `references/defensibility.md`. For a marketplace or market network, also load `references/marketplaces.md`.  
**Output:** `assets/defensibility-map-template.md`.

1. List every defensibility the founder claims.
2. Classify each network effect by its NFX type. Reject false positives with a reason.
3. Mark each defensibility `live` or `planned`, with the evidence.
4. Run the durability questions for the pillars that apply.
5. For an AI company, place each asset in the motte-and-bailey sequence.
6. For a marketplace, score the marketplace scorecard and pick cold-start tactics.
7. Recommend the next two or three defensibility layers, in order.

## Mode: gtm

**Load:** `references/revenue-gtm.md` always. It holds the AI pricing matrix, the GTM playbook, naming, and launch. Also load each file whose condition applies:

- Pricing mechanics, B2B sales, or a first sales hire: `references/sales-pricing.md`.
- A marketplace: `references/marketplaces.md`.
- Idea or pre-product-market fit stage: `references/early-traction.md`.
- Customer interviews, design partners, or a product-market fit test: `references/customer-discovery.md`.

**Output:** `assets/gtm-plan-template.md`.

Ask which question the founder has: pricing, go-to-market motion, naming, or launch. Work only on that question.

- **Pricing:** decide how to charge before how much. For AI products, place the product on the autonomy × attribution matrix. Design a willingness-to-pay test.
- **Motion:** diagnose the current motion. Pick tactics from the upgraded GTM playbook that fit the ideal customer. For B2B, place the company in its sales stage and say who sells next: founder, first reps, or a sales leader.
- **Naming:** run the naming playbook. Enforce its deadline.
- **Launch:** design the attention plan and the sharing loop.

End with tests that have pass/fail thresholds.

## Mode: raise

**Load:** one file by question, then any extras:

- Readiness check or pitch review: `references/fundraising.md`.
- SAFE terms, negotiation, or investor updates: `references/founder-capital.md`.
- Funding-path decision: both files.
- Extra: to check the founder's metrics against benchmarks, also load `references/metrics.md`.

**Output:** `assets/raise-report-template.md`.

Ask whether the founder wants a readiness check, a pitch review, or a funding-path decision. For a funding-path decision, use the readiness triggers in `references/fundraising.md` and the VC-fit inputs in `references/founder-capital.md`. Give a verdict with its reasons.

**Readiness check:**
1. Place the company on the Ladder of Proof. Name the highest rung with evidence.
2. Score the Series A proof points, or the stage equivalent.
3. Check timing triggers and red flags.
4. Verdict: `raise now`, `raise in N months after X`, or `do not raise from VCs`. Give the reason.

**Pitch review:**
1. Read the deck or script. Do not rewrite it whole.
2. Check it against the storytelling rules and pitching lessons in `references/fundraising.md`.
3. Run the partner retell test: can a partner repeat the story in 30 seconds?
4. Give line-level rewrites for the five weakest lines.

## Mode: operate

**Load:** `references/operating.md` always. It holds the runway, burn-multiple, and CAC-payback formulas, the downturn moves, the board, and acquisition offers. Also load each file whose topic the problem touches. Load several when the problem spans topics:

- Hiring, co-founder search or conflict, layoffs, performance, culture, or leadership: `references/team.md`.
- Metrics, churn, cash planning, or forecasting: `references/metrics.md`.
- Founder pay: `references/founder-capital.md`.

**Output:** `assets/operating-checkup-template.md`.

1. Name the problem in one sentence. Confirm it with the founder.
2. Pick the one framework from the loaded reference file that fits the problem.
3. For cash problems, calculate runway, burn multiple, and payback. Show the arithmetic.
4. For co-founder conflict, stay neutral. One co-founder is talking. Ask for the other side before you judge commitment or competence.
5. Give the diagnosis, three actions in priority order, and the first conversation the founder must have.

For an acquisition offer, use the acquisition and exit framework in `references/operating.md`. Recommend `investor-lens` to stress-test the standalone case before the founder answers the buyer.

## Mode: investor-lens

**Load:** `references/investor-lens.md`. Load `references/fundraising.md` for the Ladder of Proof. Load `references/metrics.md` when the founder gives numbers.  
**Output:** `assets/investor-memo-template.md`.

1. Write the strongest "why invest" case in the NFX memo pattern: market, defensibility, team.
2. Write the strongest bear case. Make it at least as strong as the bull case.
3. Run the why-now test.
4. Name the weakest Ladder of Proof rung and the proof that would retire that risk in 90 days.
5. State what an NFX partner would ask in the first meeting.

Act as a skeptical partner, not a cheerleader.

## Output

Propose a filename under `startup/<mode>-<short-topic>.md`. Save when the founder confirms. Report every `[TODO ask: …]` line.

After saving, update `startup/profile.md`: changed facts, open decisions, and one line under past outputs. Show the founder the changed lines.
