# Stage map

Load in mode `checkup` to place a founder on the startup journey and pick the next one or two decisions. This file routes. The frameworks themselves live in the other reference files.

## Contents

- [Placement signals](#placement-signals)
- [Stages](#stages)
- [Cross-stage checks](#cross-stage-checks)
- [Ladder of Proof, compact](#ladder-of-proof-compact)
- [Triage questions](#triage-questions)
- [Traps](#traps)

## Placement signals

Place the company in exactly one stage. Use evidence, not the founder's label.

| Stage | Signals | Source |
|---|---|---|
| Idea | No product live. No paying or retained users. | [hidden-patterns-great-startup-ideas, JC 2019] |
| Pre-product-market fit | Product live. Sign-ups or pilots, but weak retention or no pull. Take-away test fails: users would not miss it. | [10-places-to-find-product-market-fit, NFX 2021]; [product-market-fit, NFX 2022] |
| Post-product-market fit (Seed–A) | Users refuse to give it up. Word of mouth. Retention holds by cohort. Growth on a non-leaky bucket. | [product-market-fit, NFX 2022]; [new-rules-growth-profitability, PF 2020] |
| Scaling (B and later) | Repeatable acquisition. Growth or profit is a choice, not forced. Multiple channels. | [new-rules-growth-profitability, PF 2020] |

Acquisition is not product-market fit. Cheap sign-ups with poor engagement place the company in pre-product-market fit [product-market-fit, NFX 2022].

## Stages

### Idea

- What matters: idea quality multiplies everything after it [hidden-patterns-great-startup-ideas, JC 2019]. Timing, fast-moving water, one miracle, founder-market fit.
- Usual decisions: build or drop; which wedge; whether to pivot an existing idea.
- Route: `idea` to judge one idea. `bootstrap` for the step-by-step path from idea to first customers. Load `early-traction.md` for founders without an idea yet (ideation frameworks).

### Pre-product-market fit

- What matters: find the white-hot center and retention before growth. Growth on a leaky bucket is pointless [new-rules-growth-profitability, PF 2020].
- Usual decisions: who the first customers are; how to test product-market fit; how fast the team learns; whether to raise pre-seed or seed.
- Route: `bootstrap` for first customers and product-market fit tests. `gtm` for pricing and the sales motion. `speed` when learning cycles are slow. `raise` for pre-seed and seed. Pre-seed raises on team and idea; seed needs one marquee customer with a repeatable process [3-reasons-why-nfx-invested-in-candex, JC 2021].

### Post-product-market fit (Seed–A)

- What matters: grow the key metric 3–5x a year with fast payback; prioritize unit and cohort profitability over company profitability [new-rules-growth-profitability, PF 2020]. Build defensibility layers.
- Usual decisions: Series A readiness; pricing; first leaders and org chart; which defensibility to build next.
- Route: `raise` (13 Series A proof points). `moat`. `gtm` for pricing. `operate` for hiring and team.

### Scaling (B and later)

- What matters: create optionality; diversify channels before cheap ones saturate; know cohort profitability deeply [new-rules-growth-profitability, PF 2020].
- Usual decisions: growth vs profitability; leadership hires; culture drift; exits.
- Route: `operate`. `moat` for reinforcing defensibility. `investor-lens` before a large round or an acquisition offer.

## Cross-stage checks

Run these at every stage. Each failure overrides the stage routing.

| Check | Red flag | Route | Source |
|---|---|---|---|
| Runway band | Under 12 months: start raise prep. 3–6 months: red flag. | `operate` (cash math), then `raise` | [how-to-run-board-meetings-early-stage, NFX 2026] |
| The 6 basics | Any of fundraising, shipping, customer focus, growth, EQ, ethics is failing | the matching mode | [9-habits-world-class-startups, JC pre-2019] |
| Learning speed | Prototype-to-ship or V1-to-V2 time is not shrinking | `speed` | [ai-first-company-structure-mission-pods, NFX 2026] |
| Co-founder health | Unresolved conflict, unclear ownership, misaligned vision | `operate` | [the-pyramid-of-cofounder-success, PF 2021] |
| Direction | Fast execution in slow water; more than one miracle needed | `idea` | [find-the-fast-moving-water, JC 2022] |

## Ladder of Proof, compact

Bottom to top. Rungs marked (*) carry the most weight [ladder-of-proof, JC pre-2019]. Full use in `fundraising.md`.

Customer Need → Big Market → Great Team (*) → Fresh, Good Idea (*) → Expert Advisors → Ability to Build Product → Customer Waitlist → Active Users → Customer Retention → Paying Customers (*) → Good Unit Economics → Scalable Acquisition → Team in One Place → Reputable Investors → Channel Partnerships → Low CAC → High LTV → Competitive Opening → Business (Not Product) → Good Company Name → Network Effects → Other Defensibilities → Rapid Growth (*)

Name the highest rung with evidence. The next rung up is usually the next decision.

## Triage questions

Ask only what the profile and the conversation do not already answer. One question at a time.

1. What is live today, and who uses it?
2. If the product disappeared tomorrow, how many users would be very disappointed?
3. What is your runway in months, and your monthly net burn?
4. What is the highest Ladder of Proof rung you can show evidence for?
5. What decision keeps you up at night this month?
6. How long did your last prototype take to reach real users?
7. Is anything unresolved between the co-founders?

## Traps

| Trap | Sign | Fix | Source |
|---|---|---|---|
| Stage by label | Founder says "we have PMF" with no retention data | Place by signals; run the PMF tests in `early-traction.md` | [product-market-fit, NFX 2022] |
| Scaling a leaky bucket | Growth spend before cohort retention holds | Route to `gtm` (PMF tests) before `raise` or growth | [new-rules-growth-profitability, PF 2020] |
| Pitching the previous stage | Raising a seed on team and idea alone | Route to `raise` readiness check | [3-reasons-why-nfx-invested-in-candex, JC 2021] |
| Too many priorities | Checkup ends with five "next steps" | Name one or two decisions only | [9-habits-world-class-startups, JC pre-2019] |
