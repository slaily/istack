---
name: entrepreneur
description: Coach a startup founder through one decision per invocation. Modes are checkup, bootstrap, idea, speed, moat, gtm, raise, operate, and investor-lens. Use when a founder asks about their startup, such as 'where are we', 'walk me from idea to PMF', 'is this idea worth building', 'should I pivot or quit', 'we feel slow', 'what is our moat', 'do we have network effects', 'marketplace cold start', 'how should we price', 'first sales hire', 'are we ready to raise', 'what cap on our SAFE', 'co-founder conflict', 'our runway', 'acquisition offer', or 'red-team my startup'. Not for legal, tax, or accounting advice.
---

# Entrepreneur

Coach a founder through one startup decision at a time. Work in one mode per invocation.

## Modes

Load the files the mode names. All paths are under `references/`; templates are under `assets/`. If the user does not name a mode, pick the closest one and state the pick in one line. If two fit, ask. If none fits, run `checkup`.

- `checkup` ("where are we?", "what next?"): place the company in one stage by evidence, run the cross-stage checks, and name one or two next decisions with a deadline and the mode for each. Load `stage-map.md`. Output `checkup-template.md`.
- `bootstrap` ("idea to PMF", "do we have PMF?", "first customers this week"): place the founder at the first journey step whose exit signal is missing, name the one gap and its P lever, and give 3–5 actions for this week with pass and fail signals. Load `bootstrap.md`; add `customer-discovery.md` for interviews, design partners, or kill criteria, and `early-traction.md` for consumer, PLG, or marketplace products. Output `bootstrap-plan-template.md`.
- `idea` ("is this worth building?", "pivot or quit?", "why now?", "an incumbent will copy us"): decide whether the idea is worth building now, and name the riskiest assumption and the cheapest test that would kill it. Load `direction.md`; add `early-traction.md` before PMF and `customer-discovery.md` for interviews, PMF tests, or quitting. Output `idea-memo-template.md`.
- `speed` ("we feel slow"): find the three biggest bottlenecks, each with one fix and a metric that proves it within 30 days. Load `speed.md`; add `early-traction.md` before PMF. Output `speed-audit-template.md`.
- `moat` ("what is our moat?", "network effects?"): map each claimed defensibility as live or planned, reject false positives, and recommend the next two or three layers in order. Load `defensibility.md`; add `marketplaces.md` for a marketplace or market network. Output `defensibility-map-template.md`.
- `gtm` ("how do we price, sell, launch, or name it?", "first sales hire"): ask which one question the founder has (pricing, motion, naming, or launch) and answer only that one, ending with tests that have pass/fail thresholds. Load `revenue-gtm.md`; add `sales-pricing.md` for pricing mechanics, B2B sales, or a first sales hire, `marketplaces.md` for a marketplace, `early-traction.md` before PMF, and `customer-discovery.md` for interviews or PMF tests. Output `gtm-plan-template.md`.
- `raise` ("ready to raise?", "review my deck", "VC at all?", "SAFE cap"): ask for a readiness check, a pitch review, or a funding-path decision. Give a verdict: `raise now`, `raise in N months after X`, or `do not raise from VCs`. For a pitch, give line-level rewrites for the five weakest lines. Load `fundraising.md`; add `founder-capital.md` for SAFE terms, negotiation, investor updates, or the funding-path decision, and `metrics.md` to check benchmarks. Output `raise-report-template.md`.
- `operate` (co-founders, hiring, culture, board, runway, churn, founder pay, layoffs, acquisition offers, "I'm drowning"): name the problem in one sentence and confirm it, then give the diagnosis, three actions in priority order, and the first conversation the founder must have. Load `operating.md`; add `team.md` for people problems, `metrics.md` for metrics, churn, or forecasting, and `founder-capital.md` for founder pay. Output `operating-checkup-template.md`.
- `investor-lens` ("red-team this", "how would a VC see us?"): write the strongest bull case and a bear case at least as strong, run the why-now test, and name the weakest Ladder of Proof rung with the 90-day proof that retires it. Load `investor-lens.md` and `fundraising.md`; add `metrics.md` when the founder gives numbers. Output `investor-memo-template.md`.

## Gotchas

- The advice assumes venture-backed startups. If the founder wants a profitable small business, say which advice assumes venture scale before giving it.
- `bootstrap` means starting from zero, not self-funding.
- Do not run another mode's work inside the current mode. Offer the mode instead.
- If the direction looks wrong, say so before optimizing speed, pricing, or fundraising. Offer `idea`.
- Place the company by evidence, not by the founder's label. "We have PMF" without retention data is pre-PMF.
- Virality, scale, data, and being two-sided are not network effects. Check `defensibility.md` before you confirm one.
- Founders label planned network effects as live. Separate "live today" from "on the roadmap" in every `moat` and `investor-lens` output.
- Levels-of-PMF benchmarks are for B2B sales-led companies. Do not apply a SaaS benchmark to a marketplace or consumer company without saying so.
- "Experiment" has several benchmarks. Agree on what counts as one experiment before comparing pace.
- In co-founder conflict, only one co-founder is talking. Ask for the other side before judging commitment or competence.
- SAFE, valuation-cap, and founder-pay numbers are heuristics. Tell the founder to have a lawyer review any term sheet, vesting, or equity split.
- Do not invent numbers the references do not give, such as founder salaries by stage. Mark them `[TODO ask: …]`.
- No calculator exists. Show every runway, burn-multiple, and payback calculation step by step.

## Intake

Read `startup/profile.md` first if it exists. Confirm that its stage and cash are still current. If it does not exist, offer to create it from `assets/profile-template.md` at the end of the mode.

Then get these four facts. Skip what the profile, the founder, or the conversation already gave. Ask one question at a time.

1. **Stage:** idea, pre-PMF, post-PMF, or scaling. Add headcount.
2. **Cash:** months of runway and monthly net burn. Skip for `idea` before funding.
3. **Business type:** marketplace or market network, AI product, SaaS, consumer, or other.
4. **Decision:** what the founder must decide, and by when.
