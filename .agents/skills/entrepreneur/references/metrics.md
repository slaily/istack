# Metrics, Benchmarks, and Cash Planning

Loaded by modes `operate`, `raise`, and `investor-lens` to check how a founder defines a number, benchmark it by segment and date, plan cash and forecasts, or fix churn.

## Contents

- [Already covered elsewhere](#already-covered-elsewhere)
- [Frameworks](#frameworks)
- [Diagnostic questions](#diagnostic-questions)
- [Numbers and heuristics](#numbers-and-heuristics)
- [Traps](#traps)
- [Tensions](#tensions)

## Already covered elsewhere

Do not repeat these. Load the file named.

- Runway formula, the 4 runway methods, and the 5-scenario template: `operating.md`, "Runway and efficiency math".
- Burn multiple (net burn / net new ARR) and its 1-1.5x Seed/A target: `operating.md`. A16Z uses the same formula [the-16-commandments-of-raising-equity-in-a-challenging-market, A16Z 2023].
- CAC payback under 3-6 months at Seed-A: `operating.md` [new-rules-growth-profitability, PF 2020].
- Rule of 40 (growth % + profit margin % > 40) and the Startup Glide Path: `operating.md`.
- Board runway bands (18-24, 12+, under 12, 3-6 months) and the business equation: `operating.md`, "Board meetings".
- Raise for 18-24 months of runway; Series A bar of 10%+ MoM for 6+ months; the 10-point KPI checklist: `fundraising.md`.
- PMF judged on cohort retention, not acquisition: `early-traction.md`.
- "Retention curves over AI tourism; measure usage depth, not ARR" [false-positive-incumbent, NFX 2025]: `direction.md`.

## Frameworks

### 16 metric definitions investors check [16-startup-metrics, A16Z 2015]

- When to use: the founder shows a metric, a chart, or a deck. Check the definition before you benchmark the value.
- The 16 items:
  1. Bookings vs revenue. Bookings is contract value. Revenue is recognized as the service is delivered. LOIs and verbal deals are neither.
  2. Recurring vs total revenue. ARR excludes one-time fees and services. Do not multiply one month's all-in bookings by 12.
  3. Gross profit. Include all costs of manufacturing, delivery, and support. Be ready to show what is in and out.
  4. TCV vs ACV. TCV includes one-time, services, and recurring charges. ACV is the 12-month value; ask whether it is growing.
  5. LTV. Use net profit (contribution margin) over the customer life, not revenue or gross margin. Lifespan = 1 / monthly churn. With few months of data, report 12- and 24-month historical LTV.
  6. GMV vs revenue. Revenue is the marketplace's take of GMV.
  7. Deferred revenue and billings. Billings = quarter revenue + change in deferred revenue. Stable revenue can hide a shrinking backlog.
  8. CAC, blended vs paid. Include referral fees, credits, and discounts. Paid CAC = acquisition cost / customers from paid channels. Show both, plus CAC by channel.
  9. Active users. State the definition of "active".
  10. MoM growth. Use CMGR = (latest month / first month)^(1 / number of months) - 1, not the simple average.
  11. Churn. Monthly unit churn = lost customers / prior-month total. Show cohort retention. Separate gross churn from net churn.
  12. Burn rate. Net burn is the true measure. Gross burn is expenses and other cash outlays only.
  13. Downloads. A vanity metric. Show cohort engagement (DAU, MAU, core actions).
  14. Cumulative charts. They rise even when the business shrinks. Show monthly values.
  15. Chart tricks. Unlabeled Y-axis, compressed scale, percentages without absolute numbers.
  16. Order of operations. Investors look at size (GMV, revenue, bookings) first, then growth.
- Worked examples (show this arithmetic to the founder):
  - CMGR: $10K in January, $40K in July, 6 monthly steps. (40 / 10)^(1/6) - 1 = 1.260 - 1 = 26.0%.
  - Gross vs net churn: start MRR $100K, lost $5K, upsell $4K. Gross = 5 / 100 = 5%. Net = (5 - 4) / 100 = 1%.
  - Paid vs blended CAC: spend $100K, 200 new customers, 80 from paid. Blended = 100,000 / 200 = $500. Paid = 100,000 / 80 = $1,250.
  - Billings: Q revenue $2.0M, deferred revenue up from $3.0M to $3.5M. Billings = 2.0 + 0.5 = $2.5M.
  - LTV: contribution margin $60/month, monthly churn 4%. Lifespan = 1 / 0.04 = 25 months. LTV = 60 x 25 = $1,500.
- How to apply: Ask for the definition behind each number in the deck. Recompute growth as CMGR and churn as gross churn. Flag every cumulative chart.

### Five cloud metrics and renewal sub-metrics [cloud-computing-metrics, BVP 2012]

- When to use: a B2B SaaS founder needs a top-level dashboard, or reports TCV or ACV as the headline number.
- The 5 metrics: (1) committed MRR (CMRR); (2) cash flow; (3) CAC payback; (4) customer lifetime value (CLTV); (5) churn.
- CMRR = recognized MRR + signed contracts going into production - known and expected churn. BVP calls it the single most important cloud metric.
- TCV and ACV mislead on two counts: contract duration and services revenue. Professional services revenue is low-margin and scales only with headcount. Do not pay sales commission on it.
- Externally, quote ARR (recognized MRR x 12) and ARRR (ARR + non-recurring revenue). BVP calls these "vanity" metrics.
- Cash flow: track gross and net burn. Smooth lumpy months with a rolling 3-month average. Keep a "ripcord" plan agreed with the board: freeze hiring, slow marketing, or make targeted cuts to bring gross burn in line with CMRR.
- CLTV worked example (BVP's own): $10K ARR, 70% gross margin, 10% R&D, 10% G&A. Profit = 7 - 1 - 1 = $5K a year. Over 5 years = $25K. A 12-month payback means CAC = $7K. CLTV = 25 - 7 = $18K. A 15% discount rate cuts it to $12.3K.
- Customer life when churn data is thin: 3-4 years for SMB, 5-7 years for enterprise (conservative).
- Renewal sub-metrics (exclude customers signed during the period):
  1. Logo churn %: 500 customers at start, 460 at end. 40 / 500 = 8%.
  2. CMRR churn %: the 40 lost customers had $30K of $500K CMRR. 30 / 500 = 6%.
  3. CMRR renewal %: the 460 retained customers end at $550K. 550 / 500 = 110%.
- Review cadence: CMRR, cash flow, and churn daily or weekly. CAC and CLTV are strategic and slower.
- Skip this article's deal A vs deal B example. Its ACV figures exceed TCV and look wrong.
- How to apply: Ask for CMRR and the three renewal sub-metrics. Ask whether a ripcord plan exists and who approved it.

### LTV:CAC and valuation [why-do-investors-care-so-much-about-ltvcac, A16Z 2023]

- When to use: a consumer founder asks how much CAC efficiency matters, or the board debates more paid spend.
- Benchmark: LTV of 3x CAC or more, reached within 5 years. Investors use it for consumer companies.
- Definitions in this article: LTV = gross profit from a customer over time (a proxy for contribution profit). CAC = all S&M spend to acquire that customer. Prefer monthly cohort LTV against that month's CAC.
- Across 60+ US public consumer internet companies, R&D averaged about 20% and G&A about 14% of gross profit. S&M efficiency then drives operating margin.
- Per $100 of S&M spend: 2x LTV:CAC gives a 16% margin and $68 for R&D and G&A; 3x gives 33% and $102; 5x gives 46% and $170.
- Valuation: ~16% margins traded at ~1.5x forward gross profit; 33% at ~5.3x; 46% at ~8.4x. Moving from 2x to 3x LTV:CAC can nearly triple valuation.
- How to apply: Ask for LTV:CAC by monthly cohort and the margin basis of LTV. Show the 2x / 3x / 5x margin table against the founder's ratio.

### Metrics by stage and the financial hypothesis [cfo-playbook-mastering-metrics-and-managing-boards-for-saas-finance-success, BVP 2024, guest: Alex Wu]

- When to use: the founder tracks too many KPIs, the wrong KPIs for the stage, or misses targets without changing course.
- Metrics by stage:
  - Early stage: prove willingness to pay and viability. CAC, conversion rates, first customer feedback.
  - Series A/B: prove a repeatable sales cycle. LTV, sales cycle length, net revenue retention.
  - Series B/C: prove profitable service and market size. Gross margin, cohort analysis, TAM penetration.
- Core KPIs: 5-6 at most. Finance leaders tracked 3-5 at seed and 15-20 by Series C.
- Warning sign: management meetings review KPI beats and misses with no change in tactics, priorities, or resources.
- Financial hypothesis: a model of the 3-5 inputs that answer "What do we have to believe to reach our goals?" Compare actuals to each input and mark it proven or disproven.
- Startup Z (one line): assumed 10% lead conversion, 100% sell-through, $10 per lead for $3M revenue; actuals of 5%, 60%, and $3 gave $300K, and investors only got their money back.
- Usage is an input metric that B2B companies rarely track. One $3B enterprise SaaS company found 25% of paying users had not logged in for a year.
- Write one standard definition for every non-GAAP metric. Present forecasts as ranges. If you reset targets, reset once and fully.
- VC benchmarks come from VC portfolios, a subset of the best-funded companies. Say so when you quote one.
- How to apply: Ask the founder to state the financial hypothesis in 3-5 inputs. Cut the KPI list to 5-6 for the stage. Add one usage metric.

### Growth endurance and the $1M-$10M ARR scorecard [scaling-from-1-to-10-million-arr, BVP 2022]

- When to use: a B2B SaaS company between $1M and $10M ARR plans growth, hiring, or the next round.
- Scorecard: gross and net retention, ARR growth rate, CAC payback, CLTV/CAC, gross margin, growth endurance, efficiency score, FCF margin.
- Growth endurance = next year's growth rate / this year's. In private cloud companies it runs about 70%.
- Worked example: to grow 100%+ at $10M ARR, grow about 140%+ the year before (100 / 0.7 = 143). At 150% growth now, expect about 105% next year (150 x 0.7).
- Map runway to milestones in an 8-quarter plan. Prioritize the metrics that drive a top-quartile next round.
- Get strong net retention in the core ICP before you expand the product suite.
- Pick a product North Star that leads revenue: signed envelopes (DocuSign), API calls (Twilio), activations (Zapier).
- Measure CAC payback quarterly, per unit and per sales org. A customer is profitable only once CLTV/CAC passes 1x.
- Sales hiring: hire 1-2 reps first. Add reps only when those reps hit quota on their own and lead velocity exceeds quota capacity.
- Functional-expert milestones (BVP's rules of thumb "absent of data"): sales by $1M ARR, product by $2M, marketing by $4M, finance by $8M, VP People by $10M.
- How to apply: Calculate growth endurance from the last two years. Ask for the 8-quarter plan and the milestone that unlocks the next round.

### Efficiency score and the P&L audit [a-ceo-s-tactical-guide-to-driving-profitable-growth, BVP 2023]

- When to use: a B2B SaaS company must improve profitability without killing growth, or the board asks for "profitable growth".
- Efficiency score = ARR (or revenue) growth % + FCF (or EBITDA) margin %. Gold standard: 40+. Median BVP Cloud Index company: 33. PE-managed software companies: mostly 40+.
- Worked example: ARR growth 50%, FCF margin -20%. Score = 50 + (-20) = 30. Below the median and below 40.
- Audit the P&L in this order:
  1. Gross margin first. It rarely costs growth. At equal opex, 80% vs 60% gross margin cuts business value by at least 50%. Add a cloud-cost FTE above $1M annual cloud spend. Charge for implementation; do not give it away to close deals.
  2. Sales and marketing. Ramped reps at 80%+ quota attainment. Most companies move out reps after 2+ quarters of underperformance. Quota-carrying to non-quota cost: ~1:1 enterprise, ~2:1 mid-market, ~4:1 SMB. Spend-to-pipeline 8-10x. Unweighted out-of-period pipeline 3-5x the ARR goal; in-period weighted 2x+.
  3. R&D. The riskiest place to cut. Force-rank projects and cut the lowest ROI.
  4. G&A. Real estate, vendors, automation, working capital (collections, payment terms).
  5. People. Span of control 5+ direct reports; under 3 is a flag. Involuntary attrition under 5% suggests weak performance management. Require a written case for voluntary backfills.
  6. Pricing. Raise prices 3-7% a year with grace periods. Default to annual upfront prepayment.
- Benchmark with stock-based compensation included. A 70/30 stock/cash payer looks more efficient than a 50/50 payer.
- If you reset costs, make the reset large enough to avoid a second round.
- SendGrid case: from -30% to about breakeven in six quarters; payback extended from 6 to up to 12 months to double the paid budget; a 50% price rise for the lowest-volume senders added about $5-7M, with a few dozen unhappy customers out of 30,000+.
- The article's good-better-best CAC payback benchmarks by segment exist only as an image. Do not quote values.
- How to apply: Compute the efficiency score. Walk the 6 P&L areas in order and name one lever per area with its dollar impact.

### Churn bands and the churn action plan [understanding-churn-and-building-an-action-plan-to-fix-the-proverbial-leaky-bucket, BVP 2023, guest: Gabe Miller-Smith]

- When to use: the founder asks "is our churn OK?" or needs a plan to fix it.
- The bands do not state the period or basis. Treat them as annual and ask which basis (logo or dollar) the founder uses.
- Churn bands:
  - SMB (lower CAC): good 15-20%, better 10-15%, best 5-10%.
  - ICP, upmarket: good 10-15%, better under 10%, best under 5%. Double-digit churn means room to improve.
  - Non-ICP or early ICP search: 15-20% is normal with a roadmap; at 20-30%, investigate.
- Net dollar retention should be 100%+ even when logo retention cannot be.
- Action plan:
  1. Codify churn reasons in a drop-down, not free text: price, lack of adoption, missing features, switch to competitor, out of business or merged.
  2. Have a neutral team (billing at Procore) run exit calls or surveys. Sales and CS are too close to judge.
  3. Read the timing. Year-one churn means over-discounting or slow time to value. Churn in year 3+ means weak upsell, or no willingness to downsell.
  4. Form a cross-functional steering committee: CS sponsor plus product, engineering, sales, and customer marketing.
  5. Cut deep: by geography, vertical, segment, and spend. A small, failing segment hides inside a good blended rate.
  6. Exit segments with no path to profit. Their CAC and churn will not work.
  7. Make net retention the CS North Star.
- Procore time-to-value case: first value took 60 days; target 30. Levers: automatic provisioning (was 7 days), role-based certification, welcome drip emails, renewal prep 120 days out.
- How to apply: Place the founder's churn in a band by segment. Ask for churn by reason and by customer age. Name the one segment to fix or exit.

### Customer-success hierarchy of needs [customer-success-is-broken-heres-how-to-fix-it, A16Z 2023]

- When to use: churn or expansion stalls and CS owns a mixed bag of work. Mostly a scaling-stage tool.
- Failure modes (3): CS fills in for AEs (owns renewals, so AEs oversell); CS fills in for support (escalations, incident comms, RCAs); CS fills in for services (project plans, scoping).
- Fix: make services, support, and renewals sibling teams under one customer or revenue leader. Point CS at customer health.
- Hierarchy, bottom to top (6):
  1. Technical health: does the product work?
  2. Feature completeness: are features missing?
  3. Key relationships: are champions and economic buyers nurtured? AEs build champions; CSMs maintain them.
  4. Customer sentiment: do you agree on how to solve the customer's problem?
  5. Outcomes: are you delivering the business value agreed in presale?
  6. Commercial health: will the customer churn, renew, or expand?
- Expansions become CS-qualified leads (CSQLs). When CS and sales forecasts for an account differ, reconcile them.
- Around $100M ARR, post-sales revenue outgrows new-logo revenue.
- How to apply: Find the lowest layer where at-risk accounts fail. Fix that layer first. Ask for a customer health scorecard.

### AI retention: rebase to M3 and find the foundational cohort [ai-retention-benchmarks, A16Z 2025] [the-cinderella-glass-slipper-effect-retention-rules-in-the-ai-era, A16Z 2025]

- When to use: an AI product with self-serve or monthly billing shows steep early churn, or the founder benchmarks AI retention against SaaS.
- AI tourists sign up and churn within a few months. Curves anchored at M0 or M1 understate long-term retention.
- Curve phases: acquisition M0-M3, retention M3 to M6-9, expansion M9+. Curves most often flatten around M3. Expansion can start after about 6-12 months.
- M12 / M3 = how the customers who survive tourist churn perform over their first year. A16Z reads it as a leading indicator of 100%+ long-term NDR. The benchmark values exist only as an image. Do not quote values.
- Paywall effect: tight paywalls get many paying users who churn fast. Generous free tiers convert fewer but retain better at M3.
- Monthly contracts: the retention curve is a direct PMF signal. Annual contracts: high retention can be false security; track usage and feature adoption.
- Track cost per retained customer at M3 for GTM efficiency. Afford a longer payback only once the curve flattens.
- A "smiling" curve (churned users return as the product improves) is rare and positive.
- Glass slipper [the-cinderella-glass-slipper-effect-retention-rules-in-the-ai-era, A16Z 2025]: the first cohort to find workload-model fit can retain better than every later cohort. All cohorts identical and low means no PMF. One cohort far above the rest: study it and build for it.
- How to apply: Rebase the founder's curve to M3 and compute M12 / M3. Plot cohorts side by side and name the best one. Ask whether the founder bills monthly or annually before you read retention as PMF.

### Cash: what counts, and the cash plan [how-founders-should-think-about-cash-management, A16Z 2022]

- When to use: runway looks fine on paper, the founder counts receivables as cash, or the company holds idle cash or debt.
- The CEO owns cash. Do not hand it to the CFO.
- Liquid cash excludes: restricted cash, escrow with payment gateways, receivables, unbilled earned revenue, loans extended, first-loss equity in warehouse facilities, and covenant minimum balances. The most conservative view also excludes debt.
- Track cash on a cash basis, daily. Accrual (GAAP) views overstate usable cash.
- Split operating cash (the next 12 months: salaries, rent, interest) from strategic cash.
- Add to the forecast: payables (annual licenses, contractual bonuses, earnouts, office build-out, severance), debt principal and interest, ACH clearing delays, and intercompany transfers. Keep a timing buffer.
- Revisit the forecast and runway at least monthly.
- Investing cash: preservation first, liquidity second. Get a board-approved investment policy. With 12-18+ months of runway, ladder 6-12-month instruments for near-term expenses.
- Debt finances predictable cash flows. Equity finances the unpredictable. Do not fund unproven products with debt.
- Liquidity crisis: long-term (raise equity, sell, carve out and sell a unit, wind down, cut to profitability); short-term (stop lending to customers, shut a product, demand note, insider bridge as a convertible or debt with warrants).
- How to apply: Recompute cash with the exclusions. Recompute runway on that number with `operating.md`. Ask which payables and covenants land in the next 90 days.

### Forecasting and the Goldilocks budget [forecasting-101, BVP 2023] [how-cfos-build-a-just-right-budget, BVP 2023]

- When to use: the founder builds a budget or forecast, or keeps missing the plan.
- The budget does not change during the year. The forecast updates. Exception: if you are far off the year-to-date budget in June, write a new H2 budget.
- Three forecast questions [forecasting-101, BVP 2023, guest: Elena Gomez]: (1) what is the goal; (2) what drives actual results; (3) what are the upside and downside scenarios?
- Five build steps [forecasting-101, BVP 2023, guest: Rami Essaid]: (1) collect 6-12 months of history; (2) roll flat items forward; (3) explain each variable item; (4) name the main revenue drivers and how hard to push them; (5) list the inputs to each driver.
- A model's accuracy decays about 50% a month without updates [forecasting-101, BVP 2023, guest: Rami Essaid]. Update weekly or monthly if the business is dynamic, quarterly if steady.
- Use a stagger chart: re-forecast the remaining months after each month of actuals.
- Model scenarios (demand X vs X + 50%). Keep a management plan 5-10% above the board plan. Hedge the aggregate by about 5%. Focus on 3-4 levers [forecasting-101, BVP 2023, guest: Elena Gomez].
- If the whole team hits 30-50% of quota, the quotas are wrong [forecasting-101, BVP 2023, guest: Meena Srinivasan].
- Budget probabilities of achievement [how-cfos-build-a-just-right-budget, BVP 2023]:
  1. Revenue: 50%.
  2. Profit (or cash flow for a private company): 70%, via a contingency line.
  3. Public guidance: 90%.
  4. Sales quota: 30%. Marketing plan: 30%.
- Individual quotas often sum to about 10% above the company quota.
- Aim for a higher probability when money is hard to raise, concentration is high, the budget was missed several years running, the economy worsens, or debt covenants exist.
- Bonuses tied to budget turn budgeting into a pay negotiation. Alternative: pay a share of the profit increase.
- How to apply: Ask what probability the current revenue plan has. Set revenue at 50%, cash at 70%, quota at 30%. Check that Q4 is no harder to hit than Q1-Q3.

### Downturn replan: sales capacity first [the-first-step-to-replanning-in-a-downturn, A16Z 2023]

- When to use: B2B revenue plan and sales delivery diverge in a downturn.
- First step: revisit AE productivity and ramp time. They drive the sales capacity plan.
- KPIs to inspect (committed-spend subscriptions): average selling price, win rate, sales cycle time, expansion or consumption rate.
- Inspection rules: 18+ months of history by month or quarter; each sales segment separately; use medians or remove whale deals; compare the last 2 quarters with like-for-like prior periods (H2 vs prior H2).
- Decision rule: one KPI down about 10% over 2 quarters, hold assumptions. One KPI down much more than 10%, or several trending down, change productivity and ramp assumptions. Then re-check the pipeline plan.
- How to apply: Ask for the 4 KPIs by segment over 18 months. Apply the 10% rule. Rebuild capacity before you set new quotas.

### Pre-raise metric stress test [the-16-commandments-of-raising-equity-in-a-challenging-market, A16Z 2023]

- When to use: `raise` mode in a tight market, before the first investor meeting.
- Answer the pushback questions before investors ask: why do newer cohorts retain worse? Why is CAC rising? Why did organic acquisition stall?
- Track burn multiple month by month and quarter by quarter. Sort spend into "burn-sinks" and burn-investments, with a reason for each investment.
- Use of proceeds: name the unsaturated channels, the segments you will drop because their unit economics fail at scale, and the features that drive retention.
- In 2023, investors weighted profitability over growth inside the Rule of 40. Fix red unit economics before you scale growth.
- How to apply: Draft one answer per pushback question with a number in it. Label each spend line sink or investment.

### PE-buyer exit metrics [ten-lessons-from-a-decade-of-vertical-software-investing, BVP 2022]

- When to use: a software company off the IPO path weighs a sale, or prepares years ahead. Pair with the acquisition framework in `operating.md`.
- PE buyers value (B2B vertical software):
  1. Revenue growth % + FCF margin % above 40, and cash-flow positive. Most PE buyers will not touch a cash-burning business.
  2. Gross dollar retention above 90%; net retention above 100%. Lenders focus on gross retention.
  3. CAC payback under 24 months from a repeatable sales engine.
  4. Gross margin above 80%.
  5. Future growth vectors: cross-sell, M&A, new markets.
- Positioning: either 40%+ growth at breakeven (revenue multiple) or low growth with high profit (EBITDA multiple). Under 30% growth at breakeven or burning draws the least PE interest.
- How to apply: Score the 5 metrics against the thresholds. Name which position the company can reach within 8 quarters.

## Diagnostic questions

Definitions
- Is that number bookings, billings, or recognized revenue? Does ARR include services or one-time fees?
- Is your growth rate CMGR or a simple average of monthly rates?
- Is churn gross or net, logo or dollar, monthly or annual?
- What is your paid CAC next to your blended CAC? Which costs are in it?
- Is your LTV built on revenue, gross profit, or contribution margin?
- How do you define an active user?

Retention and churn
- What are your three renewal sub-metrics: logo churn, dollar churn, net retention?
- Which churn band are you in for your segment, and which segment drags the blended rate?
- What share of churn happens in year one, and what are the top two coded reasons?
- How many days to first value? Who owns cutting it?
- For AI products: what is retention rebased to M3, and what is M12 / M3? Which cohort retains best?

Efficiency and growth
- What is your efficiency score and your growth endurance over the last two years?
- What is your gross margin, and what share of revenue is services?
- What share of ramped reps hit 80% of quota?
- What would you have to believe, in 3-5 inputs, to hit next year's plan? Which input is already off?

Cash and planning
- What is your liquid cash after receivables, restricted cash, and covenant minimums?
- Which payables, debt payments, or severance land in the next 90 days?
- What probability does your revenue plan have? Your cash plan?
- When did you last update the forecast, and how far did actuals miss?
- In a downturn: have ASP, win rate, or sales cycle moved more than 10% over 2 quarters?

Raise and exit
- Why do newer cohorts retain worse, why is CAC rising, why did organic stall?
- Which spend lines are burn-sinks?
- Against the PE thresholds (40, 90%, 100%, 24 months, 80%), which metric misses most?

## Numbers and heuristics

Segment is B2B SaaS unless the row says otherwise.

| Heuristic | Value | Source | Status |
|---|---|---|---|
| CAC by audience size (user acquisition) | ~$1 first 1,000 users; $2 next 10,000; $5-10 next 100,000 | [16-startup-metrics, A16Z 2015] | dated 2015 |
| LTV with thin data | Report 12- and 24-month historical LTV | [16-startup-metrics, A16Z 2015] | stable |
| LTV:CAC (consumer) | 3x+ within 5 years | [why-do-investors-care-so-much-about-ltvcac, A16Z 2023] | dated 2023 |
| R&D / G&A as % of gross profit (public consumer internet) | ~20% / ~14% | [why-do-investors-care-so-much-about-ltvcac, A16Z 2023] | dated 2023 |
| LTV:CAC to margin (consumer) | 2x: 16%; 3x: 33%; 5x: 46% | [why-do-investors-care-so-much-about-ltvcac, A16Z 2023] | dated 2023 |
| Margin to forward gross-profit multiple (public consumer internet) | 16%: ~1.5x; 33%: ~5.3x; 46%: ~8.4x | [why-do-investors-care-so-much-about-ltvcac, A16Z 2023] | dated 2023 |
| Top-performer churn (cloud) | Annual logo churn under 7%; CMRR churn under 5% | [cloud-computing-metrics, BVP 2012] | dated 2012 |
| Customer life if data is thin | SMB 3-4 years; enterprise 5-7 years | [cloud-computing-metrics, BVP 2012] | stable |
| Core KPIs | 5-6 maximum; 3-5 at seed, 15-20 by Series C | [cfo-playbook-mastering-metrics-and-managing-boards-for-saas-finance-success, BVP 2024, guest: Alex Wu] | stable |
| Board time split | 2/3 on pending decisions, 1/3 on reporting | [cfo-playbook-mastering-metrics-and-managing-boards-for-saas-finance-success, BVP 2024] | stable |
| Growth endurance (private cloud) | ~70% of last year's growth rate | [scaling-from-1-to-10-million-arr, BVP 2022] | dated 2022 |
| Growth bar at $10M ARR | 100%+, implying ~140%+ the year before | [scaling-from-1-to-10-million-arr, BVP 2022] | dated 2022 |
| Planning horizon ($1M-$10M ARR) | 8-quarter plan mapping runway to milestones | [scaling-from-1-to-10-million-arr, BVP 2022] | stable |
| Functional experts by ARR | Sales $1M; product $2M; marketing $4M; finance $8M; VP People $10M | [scaling-from-1-to-10-million-arr, BVP 2022] | dated 2022 |
| Efficiency score | Gold standard 40+; BVP Cloud Index median 33; PE-managed 40+ | [a-ceo-s-tactical-guide-to-driving-profitable-growth, BVP 2023] | dated 2023 |
| Gross margin (high-growth public cloud) | Median 77% | [a-ceo-s-tactical-guide-to-driving-profitable-growth, BVP 2023] | dated 2023 |
| R&D / G&A as % of revenue (high-growth public cloud) | Median 20% / 12% | [a-ceo-s-tactical-guide-to-driving-profitable-growth, BVP 2023] | dated 2023 |
| Gross margin 80% vs 60% | Cuts business value by at least 50% | [a-ceo-s-tactical-guide-to-driving-profitable-growth, BVP 2023] | stable |
| ARR per enterprise CSM | Median $2-5M | [a-ceo-s-tactical-guide-to-driving-profitable-growth, BVP 2023] | dated 2023 |
| Ramped-rep quota attainment | 80%+; move out after 2+ quarters under | [a-ceo-s-tactical-guide-to-driving-profitable-growth, BVP 2023] | dated 2023 |
| Quota-carrying to non-quota cost | ~1:1 enterprise; ~2:1 mid-market; ~4:1 SMB | [a-ceo-s-tactical-guide-to-driving-profitable-growth, BVP 2023] | dated 2023 |
| Pipeline coverage | Unweighted out-of-period 3-5x ARR goal; in-period weighted 2x+ | [a-ceo-s-tactical-guide-to-driving-profitable-growth, BVP 2023] | dated 2023 |
| Marketing spend-to-pipeline | 8-10x | [a-ceo-s-tactical-guide-to-driving-profitable-growth, BVP 2023] | dated 2023 |
| Span of control / involuntary attrition | 5+ reports (under 3 is a flag) / above 5% | [a-ceo-s-tactical-guide-to-driving-profitable-growth, BVP 2023] | dated 2023 |
| Annual price increase | 3-7% | [a-ceo-s-tactical-guide-to-driving-profitable-growth, BVP 2023] | dated 2023 |
| Acquire vs retain cost | 5-25x | [understanding-churn-and-building-an-action-plan-to-fix-the-proverbial-leaky-bucket, BVP 2023, guest: Gabe Miller-Smith] | stable |
| Churn bands, SMB | Good 15-20%; better 10-15%; best 5-10% | [understanding-churn-and-building-an-action-plan-to-fix-the-proverbial-leaky-bucket, BVP 2023, guest: Gabe Miller-Smith] | dated 2023 |
| Churn bands, ICP upmarket | Good 10-15%; better under 10%; best under 5% | [understanding-churn-and-building-an-action-plan-to-fix-the-proverbial-leaky-bucket, BVP 2023, guest: Gabe Miller-Smith] | dated 2023 |
| Churn, non-ICP | 15-20% normal; 20-30% investigate | [understanding-churn-and-building-an-action-plan-to-fix-the-proverbial-leaky-bucket, BVP 2023, guest: Gabe Miller-Smith] | dated 2023 |
| Renewal prep lead time | 120 days before renewal | [understanding-churn-and-building-an-action-plan-to-fix-the-proverbial-leaky-bucket, BVP 2023, guest: Gabe Miller-Smith] | stable |
| Post-sales revenue overtakes new logos | Around $100M ARR | [customer-success-is-broken-heres-how-to-fix-it, A16Z 2023] | dated 2023 |
| AI retention curve (self-serve, monthly billing) | Flattens ~M3; expansion after ~6-12 months | [ai-retention-benchmarks, A16Z 2025] | dated 2025 |
| AI NDR at scale (AI, speculative) | 150% at $500M+ ARR "might be yes" | [ai-retention-benchmarks, A16Z 2025] | dated 2025 |
| Frontier-model launch cohorts (AI developers) | Gemini 2.5 Pro ~35% after 5 months; Claude 4 Sonnet ~40% by month 4 | [the-cinderella-glass-slipper-effect-retention-rules-in-the-ai-era, A16Z 2025] | dated 2025 |
| Operating cash | Next 12 months of needs | [how-founders-should-think-about-cash-management, A16Z 2022] | stable |
| Yield on liquid cash | 2-3% in a sweep or money market account | [how-founders-should-think-about-cash-management, A16Z 2022] | dated 2022 |
| Forecast decay | ~50% accuracy lost per month without updates | [forecasting-101, BVP 2023, guest: Rami Essaid] | stable |
| Management plan vs board plan | 5-10% higher | [forecasting-101, BVP 2023, guest: Elena Gomez] | stable |
| Budget achievement probability | Revenue 50%; profit or cash 70%; guidance 90%; quota and marketing 30% | [how-cfos-build-a-just-right-budget, BVP 2023] | stable |
| Downturn replan trigger | One KPI down well over 10%, or several down, over 2 quarters | [the-first-step-to-replanning-in-a-downturn, A16Z 2023] | stable |
| PE-buyer thresholds (vertical software) | Growth + FCF margin > 40; GRR > 90%; NRR > 100%; payback < 24 months; GM > 80% | [ten-lessons-from-a-decade-of-vertical-software-investing, BVP 2022] | dated 2022 |
| Customers to $1M ARR | $1M / target ACV; set ACV before you plan acquisition | [the-founders-playbook-for-scaling-to-1-million-arr, BVP 2025] | stable |

## Traps

| Trap | Sign | Fix | Source |
|---|---|---|---|
| Bookings sold as revenue | LOIs or signed TCV in the revenue line | Separate bookings, billings, recognized revenue | [16-startup-metrics, A16Z 2015] |
| Inflated ARR | One month's bookings x 12, services included | Recurring subscription revenue only | [16-startup-metrics, A16Z 2015] |
| Simple-average growth | Volatile months averaged to a high MoM | Report CMGR | [16-startup-metrics, A16Z 2015] |
| Net churn hides losses | Upsell masks gross churn | Report gross and net churn separately | [16-startup-metrics, A16Z 2015] |
| Blended CAC flatters paid | Organic users lower the average | Show paid CAC and CAC by channel | [16-startup-metrics, A16Z 2015] |
| Revenue-based LTV | LTV on revenue or gross margin justifies high CAC | Use contribution margin; state the basis | [16-startup-metrics, A16Z 2015] |
| Cumulative chart | Line only goes up | Show monthly values | [16-startup-metrics, A16Z 2015] |
| Backlog masks decline | Revenue stable, billings falling | Track billings each quarter | [16-startup-metrics, A16Z 2015] |
| TCV-chasing sales comp | Reps push long, services-heavy deals | Pay on CMRR and prepayment, not services | [cloud-computing-metrics, BVP 2012] |
| KPI theater | Beats and misses reviewed, nothing changes | Tie each KPI to an action; cut to 5-6 | [cfo-playbook-mastering-metrics-and-managing-boards-for-saas-finance-success, BVP 2024] |
| Portfolio benchmarks as market | VC benchmark quoted as "typical SaaS" | Say the benchmark is a top-company subset | [cfo-playbook-mastering-metrics-and-managing-boards-for-saas-finance-success, BVP 2024, guest: Alex Wu] |
| Expanding on a leaky core | New products before core NRR is strong | Fix ICP net retention first | [scaling-from-1-to-10-million-arr, BVP 2022] |
| Sales hiring ahead of proof | Many reps hired before the first ones hit quota | Hire 1-2; add only after they hit quota alone | [scaling-from-1-to-10-million-arr, BVP 2022] |
| Death by a thousand cuts | Second cost-cut round planned | One substantial reset | [a-ceo-s-tactical-guide-to-driving-profitable-growth, BVP 2023] |
| Free implementation to close | Services at a loss | Charge for implementation or move it to partners | [a-ceo-s-tactical-guide-to-driving-profitable-growth, BVP 2023] |
| Efficiency without SBC | Heavy stock pay makes margins look good | Benchmark with SBC included | [a-ceo-s-tactical-guide-to-driving-profitable-growth, BVP 2023] |
| Blended churn hides a segment | Good overall rate, one segment failing | Cut by geography, vertical, segment, spend | [understanding-churn-and-building-an-action-plan-to-fix-the-proverbial-leaky-bucket, BVP 2023, guest: Gabe Miller-Smith] |
| Free-text churn reasons | No pattern in churn notes | Drop-down of 5 coded reasons | [understanding-churn-and-building-an-action-plan-to-fix-the-proverbial-leaky-bucket, BVP 2023, guest: Gabe Miller-Smith] |
| CS as a catch-all | CSMs sell, run support, and scope services | Sibling teams; CS owns customer health | [customer-success-is-broken-heres-how-to-fix-it, A16Z 2023] |
| AI tourists read as failure | Steep M0-M3 drop judged as no PMF | Rebase to M3; check if the curve flattens | [ai-retention-benchmarks, A16Z 2025] |
| Annual contracts read as PMF | High retention, low usage | Track usage and feature adoption | [ai-retention-benchmarks, A16Z 2025] |
| Commodity cohorts | Every cohort churns alike | Solve one high-value workload better than anyone | [the-cinderella-glass-slipper-effect-retention-rules-in-the-ai-era, A16Z 2025] |
| Receivables counted as cash | Runway uses accrual revenue | Count only liquid cash received | [how-founders-should-think-about-cash-management, A16Z 2022] |
| Cash locked in long instruments | Treasury yield chased with near-term bills due | Keep 12 months of operating cash liquid | [how-founders-should-think-about-cash-management, A16Z 2022] |
| Debt funds an unproven product | Venture debt for a new bet | Debt for predictable flows only | [how-founders-should-think-about-cash-management, A16Z 2022] |
| Q4 hockey stick | Flat Q1-Q3 budget, big Q4 jump | Make Q4 as achievable as Q1-Q3 | [how-cfos-build-a-just-right-budget, BVP 2023] |
| Aspirational budget denial | Budget missed, called "aspirational" afterwards | Agree the probability before the year starts | [how-cfos-build-a-just-right-budget, BVP 2023] |
| Stale model | Forecast not updated for a quarter | Update monthly; use a stagger chart | [forecasting-101, BVP 2023, guest: Rami Essaid] |
| Over-rotating on one KPI | Capacity plan cut after a 10% dip in one metric | Apply the 10%, 2-quarter rule | [the-first-step-to-replanning-in-a-downturn, A16Z 2023] |
| Burn-sinks in the plan | Spend with no reason tied to growth | Label each line sink or investment | [the-16-commandments-of-raising-equity-in-a-challenging-market, A16Z 2023] |

## Tensions

**CAC payback target.** NFX: under 3-6 months at Seed-A before you grow aggressively [new-rules-growth-profitability, PF 2020] vs SendGrid deliberately extended a 6-month payback to up to 12 months to double paid spend [a-ceo-s-tactical-guide-to-driving-profitable-growth, BVP 2023] vs PE buyers accept under 24 months [ten-lessons-from-a-decade-of-vertical-software-investing, BVP 2022]. When each applies: use NFX's 3-6 months as the Seed-A gate. Extend toward 12 only after payback was short and retention flattened [ai-retention-benchmarks, A16Z 2025]. Treat 24 months as a ceiling for a scaled enterprise seller near exit, not a target.

**Growth vs efficiency.** NFX: Seed-A founders are "tasked with not being profitable"; under-spending signals low ambition [new-rules-growth-profitability, PF 2020] vs a 40+ efficiency score is the gold standard [a-ceo-s-tactical-guide-to-driving-profitable-growth, BVP 2023] and investors in 2023 weighted profitability over growth [the-16-commandments-of-raising-equity-in-a-challenging-market, A16Z 2023]. When each applies: before about $10M ARR, judge spend by growth it buys and unit economics [scaling-from-1-to-10-million-arr, BVP 2022]. At scale, in a tight market, or near a PE exit, hold the 40 line.

**Measuring AI retention.** NFX: measure retention curves and usage depth, not ARR, to see past AI tourism [false-positive-incumbent, NFX 2025] vs A16Z: rebase curves to M3 and use M12 / M3 [ai-retention-benchmarks, A16Z 2025] vs the launch cohort can be the best cohort, so look at M0 cohorts side by side [the-cinderella-glass-slipper-effect-retention-rules-in-the-ai-era, A16Z 2025]. Classic metrics set Month 1 = 100% [16-startup-metrics, A16Z 2015]. When each applies: start with NFX's usage depth. For self-serve, monthly-billed AI, add the M3 rebase for unit economics. Use cohort comparison to find PMF and the segment to build for.

**LTV basis.** Net profit or contribution margin, never revenue or gross margin [16-startup-metrics, A16Z 2015] vs gross profit as a proxy for contribution [why-do-investors-care-so-much-about-ltvcac, A16Z 2023] vs profit after R&D and G&A, minus CAC [cloud-computing-metrics, BVP 2012]. When each applies: any basis works if stated. Compare a ratio only with benchmarks on the same basis. Use contribution margin to set the CAC ceiling.

**Which margin in Rule of 40.** Growth + profit margin [new-rules-growth-profitability, PF 2020] vs growth + FCF or EBITDA margin [a-ceo-s-tactical-guide-to-driving-profitable-growth, BVP 2023] vs growth + FCF margin for PE buyers [ten-lessons-from-a-decade-of-vertical-software-investing, BVP 2022]. When each applies: for a private company, use FCF margin. State the margin used.

**How ambitious the plan is.** NFX: "Hitting 95% of your goal is missing your goal" [39-moves-survive-thrive-downturn, PF 2022]; forecast 15%, deliver 20% [fundraising-checklist-13-proof-points-series-a, PF pre-2019] vs set revenue at a 50% probability and quotas at 30% [how-cfos-build-a-just-right-budget, BVP 2023]. When each applies: commit externally (investors, board plan) to numbers you will beat. Run the team on the 50% revenue plan and a management plan 5-10% higher. Raise the probability when cash is tight.

**Burn rate calculation.** Monthly burn = (cash at start of year - cash at end) / 12 [16-startup-metrics, A16Z 2015] vs a rolling 3-month average [cloud-computing-metrics, BVP 2012] vs net burn = expenses - cash collected, as used in `operating.md` [39-moves-survive-thrive-downturn, PF 2022]. When each applies: use the `operating.md` monthly net burn for runway. Smooth it with the 3-month average. The annual average lags; use it only for history.
