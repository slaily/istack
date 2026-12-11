# Metrics

Load in modes `operate`, `raise`, and `investor-lens` when the founder gives numbers. Check the definition before the value. Runway, burn multiple, CAC-payback formula, and Rule of 40 are in `operating.md`. Quote only benchmarks stated here; never fill a missing one from memory. Segment is B2B SaaS unless a line says otherwise.

## Questions

1. Is that number bookings, billings, or recognized revenue? Does ARR include services or one-time fees?
2. Is your growth rate CMGR or a simple average of monthly rates?
3. Is churn gross or net, logo or dollar, monthly or annual?
4. What is paid CAC next to blended CAC? Which costs are in it?
5. Is LTV built on revenue, gross profit, or contribution margin?
6. What are logo churn, dollar churn, and net retention? Which segment drags the blended rate?
7. What share of churn happens in year one? What are the top two coded reasons? How many days to first value?
8. For AI products: what is retention rebased to M3, and M12 / M3? Which cohort retains best? Do you bill monthly or annually?
9. What are your efficiency score and growth endurance over the last two years?
10. What would you have to believe, in 3–5 inputs, to hit next year's plan? Which input is already off?
11. What is liquid cash after receivables, restricted cash, and covenant minimums? Which payables land in the next 90 days?
12. What probability does your revenue plan have? Your cash plan? When did you last update the forecast?
13. Why do newer cohorts retain worse, why is CAC rising, why did organic stall?

## Definitions

- Separate bookings (contract value), billings, and recognized revenue. LOIs and verbal deals are none of them.
- ARR counts recurring subscription revenue only. Never multiply one month's all-in bookings by 12.
- Gross profit includes all costs of delivery and support. Show what is in and out.
- ACV is the 12-month value; TCV adds one-time and services. Both mislead on duration and services; services are low-margin and scale with headcount. Do not pay commission on services.
- Billings = quarter revenue + change in deferred revenue. Example: $2.0M + ($3.5M − $3.0M) = $2.5M. Falling billings under stable revenue means a shrinking backlog.
- CMGR = (latest month / first month)^(1 / months between) − 1. Example: $10K Jan, $40K Jul: (40/10)^(1/6) − 1 = 26.0%.
- Monthly unit churn = customers lost / prior-month total. Gross churn = lost MRR / start MRR; net churn = (lost − expansion) / start. Example: start $100K, lost $5K, upsell $4K: gross 5%, net 1%.
- Blended CAC = all acquisition spend / all new customers; paid CAC = spend / paid-channel customers. Example: $100K, 200 new, 80 paid: blended $500, paid $1,250. Include referral fees, credits, discounts. Show CAC by channel.
- LTV = monthly contribution margin × lifespan, lifespan = 1 / monthly churn. Example: $60 × (1 / 0.04) = $1,500. With thin data, report 12- and 24-month historical LTV, or assume 3–4 years (SMB) and 5–7 years (enterprise).
- Any LTV basis works if stated. Compare a ratio only with benchmarks on the same basis. Use contribution margin to set the CAC ceiling.
- Define "active" for active users. Treat downloads as vanity; show cohort engagement.
- Net burn is the true burn. Use the `operating.md` monthly net burn for runway, smoothed with a 3-month average; an annual average lags.
- Investors read size first (revenue, GMV, bookings), then growth.
- Avoid: LOIs or signed TCV in the revenue line → separate bookings, billings, revenue.
- Avoid: one month × 12 with services included → recurring revenue only.
- Avoid: volatile months averaged to a high MoM → CMGR.
- Avoid: upsell masking losses → report gross and net churn.
- Avoid: organic users flattering CAC → paid CAC and CAC by channel.
- Avoid: LTV on revenue to justify high CAC → contribution margin, basis stated.
- Avoid: a cumulative chart that only goes up → monthly values.
- Avoid: stable revenue with falling billings → track billings quarterly.
- Avoid: unlabeled axes, compressed scales, percentages without absolutes → label and show absolutes.

## SaaS dashboard

- Track five: committed MRR, cash flow, CAC payback, customer lifetime value, churn. Review CMRR, cash, and churn daily or weekly; CAC and LTV quarterly.
- CMRR = recognized MRR + signed contracts going live − known and expected churn.
- Renewal sub-metrics, excluding customers signed in the period: logo churn (500 → 460 = 8%); CMRR churn (lost $30K of $500K = 6%); CMRR renewal (retained end at $550K / $500K = 110%).
- Keep a board-agreed ripcord plan: freeze hiring, slow marketing, or cut to bring gross burn in line with CMRR.
- Cap core KPIs at 5–6 (3–5 at seed, up to 15–20 by Series C). By stage: early, willingness to pay, CAC, conversion; Series A/B, LTV, sales cycle, net retention; B/C, gross margin, cohorts, TAM penetration.
- Write the financial hypothesis: the 3–5 inputs you must believe to hit the goal. Mark each proven or disproven against actuals.
- Track usage as an input metric, even in B2B with annual contracts.
- Write one definition for each non-GAAP metric. Present forecasts as ranges.
- Say when a benchmark comes from VC portfolios; it is a top-company subset.
- Avoid: TCV-chasing reps pushing long, services-heavy deals → pay on CMRR and prepayment.
- Avoid: KPI beats and misses reviewed with no change in tactics → tie each KPI to an action; cut to 5–6.
- Avoid: a VC benchmark quoted as "typical SaaS" → say it is a top-company subset.

## Unit economics

- CAC payback: use under 3–6 months as the Seed–A gate. Extend toward 12 months only after payback was short and retention flattened. Treat 24 months as a ceiling for a scaled enterprise seller near exit. Measure quarterly per unit and per sales org.
- Consumer LTV:CAC: 3x+ reached within 5 years. Per $100 of S&M: 2x gives about 16% operating margin, 3x about 33%, 5x about 46%. Those margins traded near 1.5x, 5.3x, and 8.4x forward gross profit; 2x → 3x can nearly triple value. Prefer monthly-cohort LTV against that month's CAC.
- A customer is profitable only once LTV/CAC passes 1x.
- Efficiency score = ARR growth % + FCF margin %. 40+ is the gold standard; public cloud median is about 33. Example: 50% + (−20%) = 30. Benchmark with stock comp included.
- Before about $10M ARR, judge spend by the growth it buys and unit economics. At scale, in a tight market, or near a PE exit, hold the 40 line.
- Audit the P&L in order, one lever and dollar impact per area:
  1. Gross margin first; it rarely costs growth. At equal opex, 80% vs 60% gross margin differs by at least 50% in value. Public cloud median is about 77%. Add a cloud-cost owner above $1M annual cloud spend. Charge for implementation.
  2. Sales and marketing: ramped reps at 80%+ of quota; move out reps after 2+ quarters under. Quota-carrying to non-quota cost about 1:1 enterprise, 2:1 mid-market, 4:1 SMB. Marketing spend-to-pipeline 8–10x. Pipeline: unweighted out-of-period 3–5x the ARR goal; in-period weighted 2x+.
  3. R&D: riskiest to cut. Force-rank projects; cut the lowest ROI.
  4. G&A: real estate, vendors, automation, collections and payment terms.
  5. People: span of control 5+ (under 3 is a flag); involuntary attrition under 5% suggests weak performance management; require a written case for backfills.
  6. Pricing: raise 3–7% a year with grace periods; default to annual upfront.
- Make a cost reset large enough to avoid a second round.
- Avoid: a second cost-cut round → one substantial reset.
- Avoid: free implementation to close deals → charge or move it to partners.
- Avoid: heavy stock comp flattering margins → benchmark with it included.

## Growth

- Scorecard at $1M–$10M ARR: gross and net retention, ARR growth, CAC payback, LTV/CAC, gross margin, growth endurance, efficiency score, FCF margin.
- Growth endurance = next year's growth / this year's; about 70% is typical. To grow 100%+ at $10M ARR, grow about 140%+ the year before.
- Map runway to milestones in an 8-quarter plan. Prioritize the metrics behind a top-quartile next round.
- Pick a product North Star that leads revenue (signed documents, API calls, activations).
- Get strong net retention in the core ICP before expanding the product suite.
- Hire 1–2 reps first. Add reps only when they hit quota alone and lead flow exceeds quota capacity.
- Functional experts, absent other data: sales by $1M ARR, product $2M, marketing $4M, finance $8M, VP People $10M.
- Customers needed for $1M ARR = $1M / target ACV. Set ACV before planning acquisition.
- Avoid: new products before core NRR is strong → fix ICP net retention first.
- Avoid: many reps hired before the first hit quota → hire 1–2; add after proof.

## Churn

- Treat bands as annual and ask whether the founder uses logo or dollar churn.
  - SMB: good 15–20%, better 10–15%, best 5–10%.
  - ICP upmarket: good 10–15%, better under 10%, best under 5%.
  - Non-ICP or early ICP search: 15–20% normal with a roadmap; 20–30%, investigate.
- Hold net dollar retention at 100%+ even when logo retention cannot be.
- Fix churn in steps:
  1. Code reasons in a drop-down: price, low adoption, missing features, competitor, out of business or merged.
  2. Have a neutral team (for example billing) run exit calls; sales and CS are too close.
  3. Read timing: year-one churn means over-discounting or slow time to value; year 3+ means weak upsell or no downsell.
  4. Form a steering group: CS sponsor plus product, engineering, sales, marketing.
  5. Cut by geography, vertical, segment, and spend. Exit segments with no path to profit.
  6. Make net retention the CS North Star.
- Cut time to first value (for example 60 → 30 days): automatic provisioning, role-based training, welcome emails, renewal prep 120 days out.
- Customer success: make services, support, and renewals sibling teams; point CS at customer health. Find the lowest failing layer and fix it first: (1) technical health, (2) feature gaps, (3) champions and buyers, (4) sentiment, (5) promised outcomes, (6) renew or expand. Expect post-sales revenue to outgrow new logos around $100M ARR. A median enterprise CSM carries $2–5M ARR.
- Avoid: a good blended rate hiding a failing segment → cut by segment.
- Avoid: free-text churn notes with no pattern → five coded reasons.
- Avoid: CSMs selling, running support, and scoping services → sibling teams; CS owns health.

## AI retention

- Start with usage depth, not ARR. For self-serve, monthly-billed AI, rebase retention to M3; curves most often flatten around M3, and expansion can start after 6–12 months.
- Compute M12 / M3 as the leading indicator of 100%+ long-term NDR. Its benchmark values are not available; do not quote any.
- With monthly billing, the retention curve is a direct PMF signal. With annual contracts, track usage and feature adoption.
- Tight paywalls convert more but churn faster; generous free tiers retain better at M3.
- Track cost per retained customer at M3. Afford a longer payback only once the curve flattens.
- Plot cohorts side by side. One cohort far above the rest: study it and build for it. All cohorts identical and low: no PMF.
- Avoid: a steep M0–M3 drop read as no PMF → rebase to M3 and check for flattening.
- Avoid: high annual-contract retention with low usage read as PMF → track usage.
- Avoid: every cohort churning alike → solve one high-value workload better than anyone.

## Cash

- The CEO owns cash. Track it daily on a cash basis.
- Exclude from liquid cash: restricted cash, gateway escrow, receivables, unbilled revenue, loans extended, first-loss equity in warehouse facilities, covenant minimum balances. The most conservative view also excludes debt.
- Keep the next 12 months of operating cash liquid. With 12–18+ months of runway, ladder 6–12-month instruments under a board-approved policy: preservation first, liquidity second.
- Forecast payables (annual licenses, bonuses, earnouts, severance), debt payments, and transfer delays. Revisit monthly.
- Fund predictable cash flows with debt and unproven bets with equity.
- In a liquidity crisis: long-term options are raise, sell, sell a unit, wind down, or cut to profit; short-term options are stop lending to customers, shut a product, or an insider bridge.
- Avoid: receivables counted as cash → liquid cash received only.
- Avoid: yield chased with bills due soon → keep 12 months liquid.
- Avoid: venture debt for a new bet → debt for predictable flows only.

## Forecasting

- Keep the budget fixed for the year and update the forecast. If far off year-to-date by mid-year, write a new H2 budget.
- Build from 6–12 months of history: roll flat items forward, explain each variable item, name 3–4 revenue drivers and their inputs, model upside and downside.
- Update monthly (weekly if the business moves fast); accuracy decays about 50% a month without updates. Re-forecast remaining months after each month of actuals.
- Set achievement probabilities: revenue 50%; profit or cash 70% via a contingency line; public guidance 90%; sales quota and marketing plan 30%. Expect individual quotas to sum about 10% above company quota.
- Run the team on the 50% revenue plan with a management plan 5–10% above the board plan. Commit externally to numbers you will beat. Raise the probability when money is hard to raise, revenue is concentrated, the budget was missed repeatedly, or covenants exist.
- If the whole team hits 30–50% of quota, the quotas are wrong.
- Pay bonuses on a share of profit increase, not on beating the budget.
- In a B2B downturn, replan sales capacity first: AE productivity and ramp. Inspect ASP, win rate, cycle time, and expansion by segment over 18+ months, with medians. One KPI down about 10% over 2 quarters: hold. One far more, or several down: change capacity assumptions, then re-check pipeline.
- Avoid: a flat Q1–Q3 and a big Q4 jump → make Q4 as achievable as Q1–Q3.
- Avoid: a missed budget called "aspirational" afterwards → agree the probability before the year.
- Avoid: a forecast untouched for a quarter → monthly updates.
- Avoid: capacity cut after a 10% dip in one metric → apply the 10%, 2-quarter rule.

## Raise and exit metrics

- Before a raise in a tight market, answer with numbers: why newer cohorts retain worse, why CAC is rising, why organic stalled. Fix red unit economics before scaling.
- Label every spend line a burn-sink or an investment with its reason. Name the unsaturated channels, the segments you will drop, and the features that drive retention.
- PE buyers of software want: growth % + FCF margin % above 40 and cash-flow positive; gross dollar retention above 90%; net retention above 100%; CAC payback under 24 months; gross margin above 80%; growth vectors (cross-sell, M&A, new markets). Position for 40%+ growth at breakeven, or low growth with high profit. Under 30% growth while burning draws the least interest. Pair with the acquisition steps in `operating.md`.
- Avoid: spend with no reason tied to growth → label each line sink or investment.
