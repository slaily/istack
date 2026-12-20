---
name: pmf
description: Coach a B2B founder to product-market fit through founder-led sales with the PULL framework (Project, Unavoidable, List of options, Limitations), one mode per invocation. Modes are pull, prep, review, sprint, scorecard, retention, outbound, and build. Use when a founder asks 'who would be weird not to buy', 'write our PULL statement', 'prep my sales call', 'review this sales call transcript', 'did they pull', 'plan a sales sprint', 'do we have PMF', 'score us against the B2B standard', 'why are deals stalling', 'customers churn after buying', 'nobody replies to outbound', 'we are stuck', 'should we hire a sales rep', 'customers keep asking for this feature', or 'should we run design partners'. Not for fundraising, team, or runway (use entrepreneur), or for pricing strategy, positioning copy, and churn math on an established base (use multipliers).
---

# PMF

Get a B2B founder to a repeatable case study and a factory that finds, sells, and retains it. Buying is weird by default; PULL is the situation where not buying would be weird. Work in one mode per invocation.

## Modes

Load the files the mode names. All paths are under `references/`; templates are under `assets/`. If the founder does not name a mode, pick the closest one and state the pick in one line. If none fits, run `scorecard`.

- `pull` ("write our PULL statement", "who would be weird not to buy", "which angle"): fill or critique one PULL statement from a real person's story, run the tests, and size the situation. List attack vectors when the founder has several customer stories. Load `pull.md`. Write `pmf/pull.md` from `assets/pull-statement-template.md`.
- `prep` ("prep my call with X"): build the call plan from the PULL statement: opening questions, one domain-scoped change question, the demand-slide line, the one-sentence pitch, and the fit check. Load `pull.md` and `calls.md`. Answer inline.
- `review` ("review this call", "did they pull"): run the post-call analysis on a transcript or notes, in order: did they pull, was a coherent PULL visible, what smallest supply would fit, how the founder ran it, and what to change. Load `pull.md` and `calls.md`. Write `pmf/calls/YYYY-MM-DD-<buyer>.md` from `assets/call-review-template.md`.
- `sprint` ("plan a sales sprint", "debrief the sprint"): plan 5 calls against one PULL statement, or compare the reviews of a finished sprint and decide: adjust, switch anecdote, or build the factory. Load `pull.md` and `path.md`. Append to `pmf/sprints.md`.
- `scorecard` ("do we have PMF", "where are we stuck", "weekly review"): grade the six B2B Standard bars, run the weekly constraint diagnosis, and name one bottleneck with one move. Use goblin mode when nothing is working. Load `path.md`. Append to `pmf/scorecard.md` from `assets/scorecard-template.md`.
- `retention` ("customers churn after buying", "onboarding"): find the leading indicator X and design onboarding as the shortest path to X within one month. Load `path.md`. Answer inline; record X in `pmf/scorecard.md`.
- `outbound` ("nobody replies", "how do we get meetings"): check the message against the founder-magic rules and the landmines, set the daily schedule, and compare to benchmarks. Load `path.md`. Answer inline.
- `build` ("customers keep asking for X", "what should we build", "design partners?", "how to price the first deal"): turn feature requests into demand, cut the backlog, scope the smallest fitting supply, and shape the first offer. Load `build.md`. Answer inline.

## Gotchas

- Use the letters Project, Unavoidable, List of options, Limitations. "Look" and "Lacking" are an outdated draft. "Urgent" is a synonym for Unavoidable.
- Count as pull only an action the buyer starts: asks for price, the payment link, the contract, or the approvers, or proposes an urgent next step. "This is exactly what the industry needs", "send me more info", and any next step the founder proposed first are not pull.
- "This is a huge priority for us" is not U. Require a structural consequence, a dated commitment, or a dependency.
- Write P as a to-do card for this week ("pass our SOC 2 audit"). Reject a product category ("we want a CRM") and an outcome ("grow faster").
- A strong L without U is complaining, not PULL. Both switches must be on: the priority switch and the options switch.
- Do not invent a PULL hypothesis from market logic when the founder has no real person. The output is "find one anecdote", not a better guess.
- Define the ICP as a situation (a person with a project and bad options), not firmographics ("Series B CTOs").
- "We can do it with Claude Code" or any acceptable DIY path is evidence of no PULL for that buyer, not an objection to handle.
- Generic startup advice conflicts with this method. Do not recommend open-ended pain-point discovery, a long demo, unpaid design partners, a free beta, an unrequested pilot, a discount for urgency, or a sales hire before the three-part readiness test passes.
- An empty pipeline is a pipeline problem, never evidence about PMF. Calls that do not close with no PULL visible are a PMF problem. If unsure whether a problem is sales or PMF, treat it as PMF.
- Grade the B2B Standard as PASS or MISS only. 58% against a 60% bar is a MISS. UNKNOWN is a verdict and usually the problem. Standard 1 gates the rest.
- The retention leading indicator X is never usage, ROI, satisfaction, or NPS.
- In `review`, quote the transcript for every claim. Write "no evidence in transcript" for gaps. Do not write "seems", "perhaps", or "might".
- The bars are for B2B sales-led companies. For consumer or self-serve products, say the benchmarks do not apply before using them.

## Working files

- Write working files under `pmf/` in the project root. Create the folder on first write.
- Read `pmf/pull.md`, `pmf/sprints.md`, and `pmf/scorecard.md` first if they exist. Do not re-ask what they settle.
- Number PULL statements P1, P2 in settle order. Never renumber. Cite the statement each call and sprint tests.

## Intake

Ask only what the mode needs, one question at a time:

1. **Anecdote:** the one real person the founder believes has PULL, and what happened.
2. **Offer:** what the founder sells today, at what contract size: big ($100k+), moderate ($25k–$99k), or small (under $25k).
3. **Evidence:** call recordings or notes, meetings per week, closed and retained customers.
4. **Decision:** what the founder must decide this week.
