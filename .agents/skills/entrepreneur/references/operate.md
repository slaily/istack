# Operate

## Steps
1. Name the problem in one sentence. Ask the founder to confirm it.
2. Get the stage, headcount, cash in bank, and monthly net burn. Place the company in one stage: pre-PMF founding team, post-PMF at about 15–50 people, 75–500 people, or late stage.
3. If runway is under 18 months, run "Runway" and "Downturn moves" before any other advice. If runway is 18 months or more, ask whether to play offense.
4. Pick the section in this file that matches the problem. Write its name in the result.
5. For co-founders, hiring, executives, equity, performance, culture, layoff execution, or AI agents, use `team.md`.
6. For metric definitions, benchmarks, churn, or forecasting, use `metrics.md`. Check each definition before its value.
7. For a cash problem, calculate runway, burn multiple, and CAC payback. Show the inputs, the formula, the substitution, and the result for each.
8. Write the diagnosis. Say what the section shows about this company.
9. Give three actions in priority order. Give each action a deadline.
10. Name the first conversation the founder must have. Write who, the goal, and the opening line.
11. Write the result with `operating-checkup-template.md`.

## Runway
- Runway (months) = cash / monthly net burn. Net burn = monthly expenses − monthly cash collected. Use liquid cash only (`metrics.md`). Example: cash $6.0M, expenses $600k, collections $200k: 6,000 / 400 = 15 months.
- Compute four views: (1) zero revenue (6,000 / 600 = 10 months) as the floor; (2) last month's collections; (3) the revised plan's revenue; (4) a modest downgrade, for example 15% below plan (collections $170k, runway 14.0 months). Plan on view 4.
- Recession case: revenue takes 2x as long and lands at 60–70% of plan (at 65%: collections $130k, runway 12.8 months).
- Model 5 scenarios over 2 years (revenue, burn, headcount, cash, zero-cash date): base; revised for recession; revised + hiring freeze + lower opex; + small layoff; + large layoff. Shortlist 3–5 options and take them to the board first.
- Target 18–24 months of runway in a long downturn; 12–18 months is the floor in a short shock. Smooth lumpy months with a rolling 3-month average.
- Avoid: operations planned on zero revenue → plan on view 4; use view 1 only as the floor.

## Burn multiple
- Burn multiple = net burn / net new ARR over the same period. Example: net burn $3.0M in a quarter; ARR rose from $4.0M to $6.0M: 3.0 / 2.0 = 1.5x.
- Target 1–1.5x at Seed and Series A post-PMF; later stages need a clear path under 1x. Track it monthly and quarterly.

## CAC payback
- Payback (months) = CAC / monthly gross profit per new customer. Example: CAC $1,200; price $300/month; gross margin 80%: 1,200 / 240 = 5 months.
- Require under 3–6 months at Seed–A before growing aggressively. Rules for longer payback are in `metrics.md`.

## Rule of 40 and the glide path
- Rule of 40: annual growth % + profit margin % > 40. For a private company use FCF margin and state which margin. Example: 60% growth, −25% margin = 35, below the line.
- Seed–A: find PMF first, then grow the key metric 3–5x a year. Prioritize unit and cohort profitability, not company profit.
- Grow hard only with fast payback and a burn multiple in range. In tight markets, efficiency wins.
- Series B–C: make growth vs profit a choice survival does not depend on; diversify channels before cheap ones saturate. Late stage: glide toward profitability; FCF beats EBITDA.
- Give networks and low-churn marketplaces more loss tolerance than SaaS or DTC.
- Avoid: paid spend before retention → find PMF first.
- Avoid: DTC-style burn with weak cohorts → blitzscale only with cohort profit, scalable channels, and strong network effects.

## Downturn moves
- Sort every action into three parts, each with at least one action: managing losses, gaining ground, managing psychology. Rule 1 is survive; rule 2 is win.
- Managing losses: prioritize cash; decide fast on downsizing; protect product and engineering and repurpose people; reward top performers with stock; cut low-ROI marketing, PR, software, and pet projects; drop loss-making, non-strategic customers; incentivize faster payment; renegotiate contracts and leases; build an M&A pipeline.
- Gaining ground: lock in supply where supply and demand are imbalanced; push annual upfront payment; revisit pricing (offer `gtm`); 10x the product; consider an acquihire or tuck-in if you have cash; turn fixed costs variable; spend founder time on top accounts; use debt (revenue-based, factoring, venture debt) only with strong, improving financials.
- Freeze hiring after a layoff or when cash-constrained. With cash and no recent layoff, hire opportunistically.
- Run a high-performance culture: explain what and why; give each function numeric goals; show how goals affect other functions; make metrics visible; reforecast fairly. Hitting 95% of a goal is missing it.
- In the first weeks after a shock, play not to lose. Once the reset is done, shift founder time to offense: 20% or less during cuts, 20% then 50% after staffing and spend reset, about 80% one to two months later.
- Expect the team to lag the CEO (CEO at 50/50, team at 40/60 or 30/70). Give defense to a co-founder or shield a named offense team.
- Offense questions: what will competitors cut that you keep funding; where are customers struggling; is marketing or talent cheaper now; can you open a product gap; can you buy a competitor; what does your cash let you do that unfunded rivals cannot?
- Hibernation test: if all you can do is cut and wait, the idea may be too weak.
- Avoid: recovery expected in "a quarter or two" → multiply the estimate by 2–3x.
- Avoid: cuts done and no growth meeting on the calendar → wear the offense hat daily.
- Avoid: new spend announced the week of a layoff → let the team recover; shift gradually.

## Layoffs
- Cut when the scenario model shows a zero-cash date before revenue recovers. First check: is recovery a year or more out? Were furloughs or voluntary pay cuts tried?
- Consider a 3–12-month furlough first: salary stops, benefits continue.
- In a team of hundreds, a broad pay cut can save roles. In a small team, cut leaders' pay as a symbol, furlough or lay off once, and protect IC pay. A 10–20% pay cut barely moves burn below hundreds of staff, and people start looking within 2–3 pay periods.
- Cut once, deep, and early, sized to reach the runway target. Tell the stay team it is the only round.
- Execute the cut with "Layoffs" in `team.md`.
- Avoid: skipping a needed cut and running out of cash in 2–3 months → cut now.
- Avoid: a second round being planned → one deep, early cut.

## Acquisition offers
- Give no negotiation playbook, valuation multiples, or earn-out terms from memory. Send legal and tax questions to the company's lawyer and a tax advisor.
- Walk these checks in order. Return sell, negotiate, or decline with the deciding check:
  1. Align the founders on destination: sell for $20M, IPO, or impact. Use the lowest risk tolerance among them.
  2. Ego check: take 24 hours. Decide for all shareholders, not your pride.
  3. Name the buyer's clock: what it lacks that you have, and how fast that value compounds. A compounding network effect forces the buyer to move.
  4. Break-even dilution: if you raise instead, what must you sell for later, after dilution, to match today's offer? How likely is that?
  5. Compare the standalone path: glide-path stage, runway, burn multiple. If the only plan is cut and hibernate, the idea may be too weak.
  6. Check personal pressure. Underpaid founders accept mediocre offers; fix founder pay or use a strategic secondary first.
  7. Check investor incentives: at $20M post for 25%, a $100M exit only returns the VC's money. Ask any conflicted director to disclose and recuse.
  8. Get a second bidder before negotiating; it is the main leverage.
  9. Bring it to the board as a strategic item with your plan and reasons. Pre-wire each director 1:1.
- Hold out when the standalone path compounds faster than the offer prices in. Sell when checks 1–7 show no better standalone path.
- PE buyers of software want: growth % + FCF margin % above 40 and cash-flow positive; gross dollar retention above 90%; net retention above 100%; CAC payback under 24 months; gross margin above 80%; growth vectors (cross-sell, M&A, new markets). Under 30% growth while burning draws the least interest.
- Build relationships with likely acquirers from year one. Keep an M&A pipeline; limit corp-dev time sinks. Do not build the company to be acquired.
- Avoid: surprise at an offer because exit goals were never said → have the destination conversation now.
- Avoid: rejecting offers by reflex → forced reality checks and 2–3 tough advisors.

## Board
- Seed board: lead investor plus up to 2 founders. Add an independent expert after PMF.
- Send written updates monthly. Meet every 6–12 weeks for 60–90 minutes. Send the deck and pre-read (dashboard, model, org chart, 2–3 questions) a few days ahead.
- Split 30% updates, 70% forks in the road. Run the first half fast: mission, then cash/burn/runway with and without hitting forecast, then a quarterly goal reality check.
- Set the agenda by runway band: 18–24 months, ambitious goals with budget and people; 12+, heads down on milestones; under 12, extensions or cuts; 3–6, red flag, cash is the only priority.
- Weight the quarterly goals. Red means change the plan, not failure. Show a going-well vs going-badly page.
- Take 1–2 strategic items per meeting.
- Approve equity grants from a simple spreadsheet (name, role, shares, fully diluted %, vesting). End with a short directors-only session.
- Write the business equation (for example active salespeople × conversion × order value × retention). Track expected vs actual each meeting; name the weakest lever.
- A VC director owes all shareholders first but is paid by the fund. The company's lawyer is not the founder's lawyer.
- Avoid: 90% updates → flip to 30/70 with pre-reads.
- Avoid: equal-weight goals with 4 months of runway → size each goal by priority.
- Avoid: "what should we do?" → bring a plan and reasons.
- Avoid: a sensitive item (founder pay rise, pool top-up, legal) first raised in the room → pre-wire 1:1.
- Avoid: a vote that helps the fund, not common holders → ask the director to disclose and recuse.

## Management
- Run the CEO cycle weekly: set strategy, recruit the team for it, set goals, assist when they drift, reassess.
- Pick one North Star for the highest-leverage constituency. Stack-rank constituents and side with the top one in trade-offs.
- Repeat the "why" far more than feels needed. Test it: call a junior employee and ask the strategy.
- Delegate tactics. Keep strategic and mission-critical decisions, key customers, and product reviews. Keep agreements; renegotiate explicitly.
- At about 50 people or 3–5 teams, run a monthly planning meeting: 20% trajectory, 50% six-month plan, 30% blockers. Founders set mission and KPIs; teams own tactics.
- Check drift as the company grows: role–person fit now and mid-term, named rituals, one defined problem before diversifying.
- Avoid: the founder writes every roadmap → control only strategic decisions; run the planning meeting.
- Avoid: the team never challenges the CEO → let the team speak first.
- Avoid: dismissing a small but accelerating curve → track the growth rate, not the level.

## Founder load
- Name this year's 2–3 hires and 2–3 decisions; they deliver most of the value. Spend 30+ minutes a week allocating time to them. Default lens: people, cash, strategy.
- Book 30–60 minutes of thinking time a day. Timebox the calendar; do not run on a to-do list. Run a 10–15-minute Monday schedule sync.
- Audit time weekly or monthly by color. Ask "Am I the best person for this?" Meetings over 15 minutes need an agenda, owner, and notes.
- Decide small, tactical calls fast; decide big, irreversible ones at about 70% of the information.
- Name the bias before taking advice: you favor advice that confirms priors, feeds ego, delays hard talks, or comes from a favored person or style. Advisors project their stage and era. Defy unanimous advice only with a specific, stated reason.
- Separate how important an issue is from how bad it feels. Expect 2–5 "it's over" moments; they feel worse than they are. Write your logic down; talk to founders who survived the same call.
- Second-time founders: check overconfidence, too much money too soon, loyalty hires, late-stage spending habits, fighting the last company's ghosts, and an idea with no founder-market fit.
- Avoid: only reactive work → timebox and book thinking time.
- Avoid: waiting for certainty → decide at 70%.

## New bets
- Starting or pivoting in a downturn: aim at second- and third-order effects (first-order ones crowd); exploit incumbent weaknesses (assets turned liabilities, cash cow beats new bets, slow pricing changes); build a painkiller and test with customers first.
- Platforms: check the core is buildable, stable, and cheap at market scale. Let paying customers pick the first application. Use an adjacent market for earlier revenue.
- Avoid: a platform team spread over unrelated applications → aligned programs that share tools.
