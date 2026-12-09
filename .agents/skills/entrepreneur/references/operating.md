# Operating the Company

Loaded by mode `operate`: co-founder friction, board, cash, downturn, founder-to-CEO, acquisition offers and exits, founder mindset, time, and "I'm drowning" requests.

For hiring, interviews, performance, team, culture, and leadership, load `team.md`.

## Contents

- [Intake](#intake)
- [Runway and efficiency math](#runway-and-efficiency-math)
- [Frameworks](#frameworks)
  - [Acquisition offers and exit decisions](#acquisition-offers-and-exit-decisions-synthesis)
  - [Defense and Offense hats](#defense-and-offense-hats-start-playing-offense-nfx-2020)
- [Diagnostic questions](#diagnostic-questions)
- [Numbers and heuristics](#numbers-and-heuristics)
- [Traps](#traps)
- [Tensions](#tensions)

## Intake

Ask for stage and cash position before you give any advice. Most advice in this file changes with them: the glide path, hiring freeze vs opportunistic hiring, burn-multiple targets, and runway targets [39-moves-survive-thrive-downturn, PF 2022] [new-rules-growth-profitability, PF 2020].

Stage buckets [4-signs-world-class-team, PF 2020]: (1) pre-PMF founding team, where experiment speed matters and structure barely does; (2) post-PMF, about 15 to 50+ people, simple functional org; (3) 75 to 500 people, the hardest stage, key leaders installed before about 100 (Dunbar 150); (4) late or pre-IPO, glide toward profitability.

Cash position: ask for cash in bank, monthly gross burn, monthly revenue and collections, net new ARR last quarter, headcount, and the date of the last raise.

Classify the founder. Cash-constrained (under 18 months of runway): run the scenario models and downturn playbook first. Not cash-constrained: ask whether they can play offense with opportunistic hires, acquihires, and pushing while others coast [39-moves-survive-thrive-downturn, PF 2022].

Do not project your situation or era onto the founder. Advisors projecting their stage or era is a listed bias [guide-founder-advice, JC 2020].

## Runway and efficiency math

No scripts exist. Show every step of the arithmetic in the reply. State the inputs, the formula, the substitution, and the result.
For metric definitions (net vs gross burn, CMGR, churn, paid CAC), segment benchmarks, liquid cash, forecasts, and churn fixes, load `metrics.md`.

### Runway

- Formula: runway (months) = cash / monthly net burn, where net burn = monthly expenses - monthly cash collected.
- Worked example: cash $6.0M. Expenses $600k/month. Collections $200k/month. Net burn = 600 - 200 = $400k. Runway = 6,000 / 400 = 15 months.
- Run the 4 runway methods from [39-moves-survive-thrive-downturn, PF 2022]. Flint prefers method 4.
  1. Zero revenue: 6,000 / 600 = 10 months.
  2. Current revenue and last month's collections: 6,000 / 400 = 15 months.
  3. Revenue per the revised plan: use the revised plan's monthly revenue in place of collections.
  4. Modestly downgraded, conservative target. Example: revenue 15% below plan, so collections = 170k. Net burn = 430k. Runway = 6,000 / 430 = 14.0 months.
- Reid Hoffman's recession scenario: revenue takes 2x as long and comes in at 60-70% of plan. Do not plan for zero revenue for 6 months [the-great-reset-reid-hoffman, JC 2020, guest: Reid Hoffman]. Example at 65%: collections = 0.65 x 200 = 130k. Net burn = 470k. Runway = 6,000 / 470 = 12.8 months.
- Scenario template: model revenue, cash burn, headcount, and cash balance with the zero-cash date over the next 2 years for 5 scenarios [39-moves-survive-thrive-downturn, PF 2022]:
  1. Base plan.
  2. Revised plan for recession or underperformance.
  3. Revised plan + hiring freeze + reduced opex.
  4. Same + small layoff.
  5. Same + large layoff.
- Shortlist 3-5 options. Discuss with co-founders and the board (board first, if you have one), then close investors and advisors.

### Burn multiple

- Formula: burn multiple = net burn / net new ARR, over the same period [39-moves-survive-thrive-downturn, PF 2022].
- Source example: $10M burn in a quarter for $5M net new ARR = 10 / 5 = 2.0x.
- Worked example: net burn $3.0M in Q3. ARR went from $4.0M to $6.0M, so net new ARR = $2.0M. Burn multiple = 3.0 / 2.0 = 1.5x. This sits at the top of the Seed/A target.
- Targets: Seed and Series A post-PMF 1-1.5x. Later stage: a clear path to under 1x. NFX calls it more complete than LTV/CAC.

### CAC payback

- Formula: payback (months) = CAC / monthly gross profit per new customer. The notes give the target, not the formula. This formula is the standard definition.
- Worked example: CAC $1,200. Price $300/month. Gross margin 80%. Monthly gross profit = 300 x 0.8 = $240. Payback = 1,200 / 240 = 5 months.
- Target: under 3-6 months, or shorter, at Seed-A before you grow aggressively [new-rules-growth-profitability, PF 2020]. The example passes at 6 and fails at 3.

### Rule of 40

- Formula: annual growth rate % + profit margin % > 40 (software) [new-rules-growth-profitability, PF 2020].
- Worked example: growth 60%, operating margin -25%. Score = 60 + (-25) = 35. Below 40. At growth 30% and margin 15%: 30 + 15 = 45. Above 40.

## Frameworks

### Startup Glide Path [new-rules-growth-profitability, PF 2020]
- When to use: the founder asks "grow or get profitable?", or you place the company on a stage.
- Early (Seed-A): grow aggressively when cash is strong and payback is fast. Prioritize unit and cohort profitability, not company profitability.
  - Find PMF first. Growth on a leaky bucket is pointless.
  - After PMF, grow the key metric 3-5x a year (SaaS revenue; marketplace supply; platform developers; market-network interactions).
  - Spending too little on growth signals a lack of ambition.
  - Efficiency indicators: payback, retention/churn, NRR (SaaS), user retention (marketplaces). Best companies reach net negative revenue churn.
- Mid (B-C): create optionality. Make growth or profit a choice that survival does not depend on. Diversify channels before cheap ones saturate. Know cohort profitability deeply.
- Late (pre-IPO): glide toward profitability. Growth still matters more than profit. Best case is both; FCF is a stronger signal than EBITDA.
- Business model sets loss tolerance. Networks and marketplaces with low churn get more tolerance. SaaS and DTC get less. Blitzscale only with cohort profitability, scalable channels, and strong network effects.
- High-quality revenue: recurring, low-churn, paid up front, high gross margin, not concentrated, network-effect driven.
- Trulia crisis sequence: (1) frugality to cash-flow neutral ("infinite runway"); (2) find profitable streams; (3) reinvest revenue to scale.
- How to apply: Place the company in one bucket. Check PMF, payback, growth rate, and Rule of 40. Ask whether growth vs profit is a choice or forced.

### Crisis management: 3-part frame [39-moves-survive-thrive-downturn, PF 2022] [28-moves-survive-thrive-downturn, PF 2020]
- When to use: any downturn, cash crunch, or shock.
1. Managing losses. Hardest, because it involves people. How you cut matters more than what you cut.
2. Gaining ground. Refocus tactics and team to come out ahead.
3. Managing psychology. Keep yourself and the team healthy, sane, and productive.
- Rule 1 is survive. Rule 2 is win.
- How to apply: Sort every proposed action into one of the 3 parts. Make sure each part has at least one action.

### 39 moves for a downturn, 2022 edition [39-moves-survive-thrive-downturn, PF 2022]
- When to use: the founder needs a full downturn checklist. Pick moves by stage and cash position.
- Managing losses (1-19):
  1. Change plans to prioritize cash. Choose a route: profitability, or survive long enough while growing efficiently enough to raise.
  2. Assume you cannot raise money soon.
  3. Protect at least 18-24 months of runway. (2022 text: avoid fundraising until 2024.)
  4. Accept substantially lower valuations.
  5. Decide fast whether to downsize, using scenario models.
  6. If you lay off, cut deep and early.
  7. Focus on the stay team. Care deeply for the leave team.
  8. Make sure the stay team can turn things around. Do not decimate product and engineering. Repurpose people (A+ PM to RevOps).
  9. Reward outstanding performance with stock.
  10. Adjust compensation creatively to cut burn and share risk.
  11. Refocus marketing on the highest-ROI activities.
  12. Reconsider PR budgets.
  13. Assess all software and infrastructure costs.
  14. Eliminate other drag: vanity metrics, pet projects.
  15. Fire certain customers. Renegotiate or drop loss-making, non-strategic ones.
  16. Reorient channels and control your destiny (go direct).
  17. Give incentives for faster customer payment.
  18. Renegotiate contracts and leases.
  19. Build an M&A pipeline now. Beware corp-dev time sinks.
- Gaining ground (20-32):
  20. Find massive supply/demand imbalances. Lock in supply. Nurture demand at low cost.
  21. Expect customer behavior to change a lot.
  22. Give incentives for paying up front (annual vs monthly). This is also a PMF signal.
  23. Get smart on pricing (see revenue-gtm.md).
  24. 10x your product.
  25. Consider an acquihire or small tuck-in if you have cash.
  26. Make sales more efficient. Track burn multiple.
  27. Turn fixed costs into variable costs.
  28. Replace people-driven processes with technology where it makes sense. Spend founder time on top accounts.
  29. Hire opportunistically and unlock talent.
  30. Find alternative funding, including debt (RBF, factoring, venture debt, notes). Use debt only if financials are strong and improving.
  31. Commit to a high-performance culture (5 steps below).
  32. Move fast and try new things.
- Managing psychology (33-39):
  33. Adapt culture fast. Mental health, happiness, and connectivity are the #1 culture goal.
  34. Empathize with employees.
  35. Build camaraderie (book clubs; bring kids, dogs, or parents to work).
  36. Practice spontaneous, random acts of care (handwritten notes, video replies).
  37. Make space for creative collisions. Remote suits clear PMF. Finding PMF needs in-person time.
  38. Celebrate small victories.
  39. Get inside a VC's mind. Less money flows to VCs. The bar rises to "climbed the Ladder of Proof". Seed is a "safe harbor".
- High-performance culture steps: (1) explain what and why; (2) give each function clear numerical goals; (3) show how each goal affects other functions (new in 2022); (4) make metrics visible company-wide; (5) be fair, reforecast targets. "Hitting 95% of your goal is missing your goal."
- What changed from the 28 moves (2020) [28-moves-survive-thrive-downturn, PF 2020]:
  - Frame: 2020 was a sudden shock ("PMF may have evaporated"). 2022 is "bigger and likely to last much longer".
  - Added in 2022: 18-24-month runway and 9/6-month raise rule; lower valuations; scenario template; firing customers; M&A pipeline; upfront-payment incentives; pricing; acquihires; burn multiple; debt; creative collisions; VC-mind section; 5th culture step.
  - Softened: hiring freeze became "hire opportunistically"; "avoid pitching VCs" became "possible, but the bar is higher"; remote rituals became in-person camaraderie; technology "wherever possible" became "where it makes sense".
- How to apply: Pick 5-8 moves that fit the stage and cash position. Assign an owner and a date to each.

### Layoffs: once, deep, early [39-moves-survive-thrive-downturn, PF 2022] [the-great-reset-reid-hoffman, JC 2020, guest: Reid Hoffman]
- When to use: the scenario model shows a zero-cash date before the next realistic raise.
- Cut once, deep, and early. Tell the stay team it is the only round. Trulia cut one-third of the company once.
- Spend most of your time on the stay team. Be generous to the leave team (Trulia ran a job fair).
- Do not hire for a while after a layoff [28-moves-survive-thrive-downturn, PF 2020].
- Reid's RIF stack, in order: (1) is the industry "slaughtered", recovery a year+ out? (2) try furloughs or voluntary pay cuts first; (3) help leavers find jobs; (4) skipping a RIF and dying in 2-3 months helps nobody.
- How to apply: Ask for the scenario that triggers the cut. Size one cut that reaches the runway target. Draft the stay-team message.

### Eight downturn mind shifts [psychology-winning-founders-downturns, JC 2020]
- When to use: the founder is in shock, denial, or paralysis.
1. Your psychology makes or breaks the company. Move through grief fast into creativity.
2. It is worse than you think. Multiply recovery and fundraising estimates by 2-3x. Post-Series A thinks like seed again.
3. Shift from playing to win to playing not to lose. After the truck hits you, go to the hospital, not the finish line.
4. Embrace the crisis. It aligns stakeholders and melts politics. "Never let a good crisis go to waste."
5. Recommit emotionally to the mission, even with a week of cash left.
6. Return to creativity to find fast-moving water (Trulia's bankruptcy listings; Lava Trading after 9/11).
7. Push hard when others do not. Train top salespeople, publish more, cut transaction friction.
8. Say "Screw it!" and do something counterintuitive with small downside.
- Ultimate shift: see reality and still believe.
- How to apply: Ask where the founder sits in the grief cycle. Re-estimate the timeline at 2-3x. Ask for one push-while-others-coast move.

### Defense and Offense hats [start-playing-offense, NFX 2020]
- When to use: after the defensive cuts are done, or the founder only cuts and hibernates. Run it after the crisis frame and the 39 moves above; it extends their "Gaining ground" part. Examples are from the 2020 remote shift (dated 2020).
- Wartime vs peacetime is not a phase. Wear both hats in the same day. Defense Hat: cut costs, lay off, extend runway, focus on not losing. Offense Hat: "with no restrictions, how do I come out of this as the winner?"
- Playing to win in a downturn (3): take risks to widen the gap; spend on the future when few others can; spending when everyone else spends dilutes your resources.
- Switch on purpose. Use a physical cue (the author splashed cold water on his face and wore "high-energy" clothes). Do not walk into the cost-cut meeting thinking about winning, or into the growth meeting thinking about not losing.
- Calibrate founder time on Offense: 20% or less during the cuts; 20%, then 50% once staffing and spend are reset; about 80% one to two months after the reset.
- The team lags the CEO. At a CEO 50-50 split, the team sits at 40-60 or 30-70; senior people sit closer to the CEO. Do not push heavy offense, especially new spend, right after a layoff.
- Split the hats: give Defense to a co-founder, or name an "Offense Team" shielded from the painful meetings with a clean slate.
- Offense Hat questions (11): biggest advantage; ability to grow faster now; what competitors will not do; what they will cut that you keep funding; where customers will struggle; where competitors' changes upset customers; how to take advantage; where to be 2x as aggressive; how to come out 10x better; what your raise lets you do that unfunded rivals cannot; how to run forward faster.
- 17 offense questions (source says not exhaustive):
  1-4. Growth spend: is marketing cheaper with better returns; is ARPU higher so you can spend more; is the audience more available for sales; can remote selling multiply meetings.
  5. Pricing: push longer contracts for reliable cash flow.
  6-7. Talent: can you recruit better people now; can remote hiring add quality at lower cost.
  8-9. Product: can you open a product gap now; can you collect deeper customer feedback while customers are available.
  10-11. Brand: can marketing open an awareness gap on slower rivals; will customers amplify you now.
  12. Org: can you fix organizational issues while people are focused and open.
  13. M&A: can you buy a competitor or adjacent company for customers, engineers, or product.
  14-15. Community and free: supercharge the community; give a component free or open source to take share, convert later.
  16. Capital: which investors, or strategics with frozen internal innovation, would fund spending now.
  17. Employees: what would raise loyalty, and where can you help those in need.
- Hibernation test: if all you can do is cut and wait, the idea may be too weak to survive the crisis. Consider a new idea.
- How to apply: Ask what share of last week went to Offense and compare it with the calibration. Pick 3 of the 17 questions and name an owner for each.

### Five mind shifts, founder to CEO [how-ceos-think-mental-models-shift-founder-to-ceo, PF 2020] [strong-startup-ceo, NFX pre-2019]
- When to use: the company outgrows the founder's product-manager mode, or the founder is a bottleneck.
- CEO as manager, a 5-stage cycle [strong-startup-ceo, NFX pre-2019]: (1) define strategy, the vector; (2) recruit the team best placed to execute it; (3) set goals and let the team run; (4) assist when the team hits trouble or drifts off course; (5) monitor and reassess strategy and team, then restart. Run it weekly in a startup, monthly in a large company.
- CEO as leader, orbiting the cycle [strong-startup-ceo, NFX pre-2019]: people, vision, culture. Your example is the ceiling for the team on these three, not the floor.
  - People: hire slower than you do anything else; a bad hire costs more than a failed experiment. Care visibly: make time for 1:1s; let the team speak first, because people rarely challenge a view the CEO already stated.
  - Vision: repeat the "why" far more often than feels needed. Show each person how their role ties to it. Test it by calling employees and asking them the strategy.
  - Culture (5 levers): encourage collaboration; push communication and transparency; fight complacency after success; promote self-awareness, so challenging the CEO is welcome; be optimistic.
  - Daily check: Am I taking the team where it ought to go? Am I stuck in management or leading? Am I leading by example?
1. Pick a clear North Star. Optimize value for the highest-leverage constituency. Being polarizing is fine (Trulia chose consumers over agents).
2. Understand your multiple constituents. Write down and stack-rank each one's metrics and needs. In trade-offs, side with the most important one.
3. Seek advice and feedback. Find straight talkers and act on what they say. Use AMAs, anonymous surveys, and 360s. Cover knowledge, mental health, and leadership (guest: Iman Abuzeid).
4. Leverage your time and delegate. Shift time to internal communication and recruiting. Keep the unique things that made you successful (key customers, product reviews). Responsibilities outgrow capabilities at about 150 people (Rich Barton).
5. Build trust by being authentic. Do not act like a stereotypical CEO. Keep "impeccable agreements": do what you say, renegotiate explicitly, listen for a "whole body yes" (Lynn Jurich).
- How to apply: Ask for the North Star and the stack-ranked constituency list. Ask which of the founder's last 10 decisions could have been delegated.

### Don't believe your own B.S. [reality-distortion-field, PF pre-2019]
- When to use: a winning streak, a founder who sets every roadmap, or a big exit or merger decision.
- Founder-Dictator trap: you think you are egalitarian but run central planning. Remedies: move from product manager to company manager; loosen control to gain knowledge and speed; control only strategic and mission-critical decisions; run a consistent empowerment process (the Slingshot meeting).
- Invincibility trap: winning too much hides problems. Remedies: processes that force reality checks; celebrate wins with leaders present; regular team and customer surveys; 2-3 tough advisors.
- Founder press is not company press. Early press, conferences, and podcasts rarely win customers or talent and can inform competitors. Never air dirty laundry.
- Ego check on exits: moved to "Acquisition offers and exit decisions" below (step 2).
- How to apply: Ask whether the board deck has bad news. Ask what the founder changed after the last critique.

### Pyramid of co-founder success [the-pyramid-of-cofounder-success, PF 2021]
- When to use: any co-founder friction, role change, or equity question.
- Layer 1, 3 values: (1) transparent, high-frequency communication, no "we're killing it" hyperbole; (2) clear ownership, all work mapped to owners, CEO breaks ties; (3) alignment of vision: personal impact, kind of company, kind of work.
- Layer 2, 5 operating principles:
  1. Elevate your co-founders (public credit).
  2. Do not ignore best practices: co-founder 1:1s and performance reviews from day one.
  3. Drop pebbles, not rocks. Raise small pinches early. Separate task conflict from relationship conflict.
  4. Disagree, but commit. Settle disputes 1:1. Show a united front.
  5. Offer support. Invite asks for help ahead of time.
- Layer 3, 5 failure modes:
  1. Power and ego. Grows where decision rights are unclear. Fix with public recognition.
  2. Lack of alignment. Use the impact-money matrix: sell for $20M, IPO, or impact. Align on destination, not path.
  3. Poor communication. A facade compounds. It usually comes from skipped 1:1s.
  4. Competency gap. Equity should reflect competencies. Re-run the gap analysis as you grow.
  5. Commitment gap. One partner out-works the other. Find the cause (fun, purpose, culture, personal life) before you criticize.
- Landing spots when a role outgrows a co-founder: recruiting, key customers, new product development, culture.
- How to apply: Score each of the 13 items red, amber, or green. Return 3 actions. Stay neutral when only one founder is in the conversation.

### Acquisition offers and exit decisions [synthesis]
- Sources: [behind-the-houzz-acquisition-of-ivymark, NFX pre-2019], plus the citation on each line.
- When to use: the founder holds an offer, an acquirer is circling, or the founder asks "sell or keep going?".
- Source limit: the sources give no negotiation playbook, valuation multiples, earn-out terms, or deal-failure checklist. Do not invent them. Send legal and tax questions to the company's lawyer and a tax advisor.
- What made IvyMark worth buying, 6 lessons [behind-the-houzz-acquisition-of-ivymark, NFX pre-2019]:
  1. Speed. Third pivot: new plan in 3 days, V1 in 3 weeks, demand tested with mockups and ads before code.
  2. Network effects. Market-network value grew geometrically; Houzz had to buy before the valuation rose 5-10x a year. The buyer gained a network-effect type it lacked (Zillow-DotLoop is the same pattern).
  3. Founder-market fit. Customers embraced the founders within 4 weeks: word of mouth, retention, better decisions.
  4. Founder compatibility. Co-founders who like each other survive the pivots and financings.
  5. Shared networks. Israel-US founder and investor ties between buyer and target helped the deal.
  6. Great investors. Early backers supported the team through several business models and rounds.
- Coach a founder holding an offer, in this order:
  1. Align the founders on destination: sell for $20M, IPO, or impact [the-pyramid-of-cofounder-success, PF 2021]. Use the lowest risk tolerance among the co-founders. It is easier to push a founder to less risk than to more [good-vs-great-companies, JC 2020, guest: Selina Tobaccowala, quoting Reid Hoffman].
  2. Run the ego check. Take 24 hours to ask whether you believe your own B.S. Decide for all shareholders. Flint rejected Zillow repeatedly, then merged for $3.5B [reality-distortion-field, PF pre-2019].
  3. Name the buyer's clock. Ask what the buyer lacks that you have, and how fast its value compounds. A compounding network effect forces the buyer to move [behind-the-houzz-acquisition-of-ivymark, NFX pre-2019].
  4. Run the break-even dilution question: if we raise the next round instead, what must we sell for later, after dilution, to match today's offer? What is the risk of not getting there? Ask other founders who have done this [good-vs-great-companies, JC 2020, guest: Selina Tobaccowala].
  5. Compare with the standalone path: glide-path bucket, runway, burn multiple (this file). If the only standalone plan is to cut and hibernate, the idea may be too weak to continue [start-playing-offense, NFX 2020].
  6. Check personal pressure. Underpaid founders accept mediocre acquisitions. A strategic secondary can relieve pressure without a sale [how-much-should-founders-get-paid, NFX 2026]. See `founder-capital.md`.
  7. Check investor incentives. At $20M for 25%, a $100M exit returns the VC's money with zero carry [nfx-fundraising-manual, NFX 2021]. Ask any conflicted director to disclose and recuse [how-to-run-board-meetings-early-stage, NFX 2026].
  8. Get a second bidder to the table before you negotiate. It is the main source of leverage [good-vs-great-companies, JC 2020, guest: Selina Tobaccowala].
  9. Bring it to the board as a strategic item with your plan and reasons. Pre-wire each director 1:1 [how-to-run-board-meetings-early-stage, NFX 2026].
- Sell when there is no true path to a higher return, for example when the next raise is large and hard and unit economics miss the investor bar [good-vs-great-companies, JC 2020, guest: Selina Tobaccowala]. Do not build the company to be acquired; it distorts daily decisions [good-vs-great-companies, JC 2020, guest: Selina Tobaccowala].
- Build options before an offer arrives: build relationships with likely acquirers and strategic partners from the first year [good-vs-great-companies, JC 2020, guest: Selina Tobaccowala]; keep an M&A pipeline, and limit corp-dev time sinks [39-moves-survive-thrive-downturn, PF 2022]. PE buyers are a growing share of exits [new-rules-growth-profitability, PF 2020].
- Buy side: with cash, consider an acquihire or tuck-in [39-moves-survive-thrive-downturn, PF 2022], or a competitor or adjacent company for customers, engineers, or product [start-playing-offense, NFX 2020].
- How to apply: Ask for the offer, each founder's destination, the runway, and the board's view. Walk steps 1-9. Return sell, negotiate, or decline, with the step that decided it.


### Entropy: 3 drift zones [entropy, PF pre-2019]
- When to use: the company "feels slower" or culture is fading with growth.
1. Role-employee fit. Compare the person's skills to what the role needs now and mid-term. No best cooks working as carpenters.
2. Rituals. "If you can't tell me your company's rituals, you don't have a strong culture."
3. Product focus. Solve a defined problem. Do not diversify until you have a clear line of sight to leadership.
- How to apply: Audit each zone. Name one drift and one fix per zone.

### Slingshot meetings [slingshots, PF pre-2019]
- When to use: command-and-control breaks (about 50 people), or there are 3-5 teams.
- Speed x quality grid: dead zone (slow, low quality); incumbent zone (slow); frenetic zone (fast, reckless); target zone (fast with a long-term view).
- Format: monthly, later quarterly. Founders set mission and KPIs. Teams own tactics. Split: 20% check trajectory, 50% six-month plan, 30% reduce friction and blockers. Plans are public; anyone may attend; a founders' dinner afterward rebalances resources.
- How to apply: Place the company on the grid. Draft one Slingshot agenda with the 20/50/30 split.

### Board meetings: flip the meeting [how-to-run-an-early-stage-board-meeting, PF 2021] [how-to-run-board-meetings-early-stage, NFX 2026]
- When to use: preparing a board meeting, fixing a board that only gets reports, or a founder asking whether an early-stage company needs board meetings.
1. Company-board fit. At seed: lead investor plus up to 2 founders. Add an independent expert after PMF.
2. Flip the meeting: 30% updates, 70% forks in the road, strategy, competition, org. Go deep on 1-2 items.
3. Short and frequent. Updates monthly at minimum. Seed meetings every 6-12 weeks, 1-2 hours. Pre-read 48 hours ahead: dashboard, model, org chart, 2-3 questions. Always show cash and runway with and without hitting forecast.
4. "Only the paranoid survive." Use a going-well vs going-badly page, or traffic lights.
5. Expose the board to the team. Rotate senior leaders into meetings.
6. Find your business equation: the multiplicative chain of levers. Trulia B2B: active salespeople x conversion rate x average order value x retention. Track expected vs actual every meeting.
- 2026 additions [how-to-run-board-meetings-early-stage, NFX 2026]:
  - Cap the meeting at 60-90 minutes. Run the first half fast, in this order: (1) mission and vision, to raise energy; (2) simple financials: cash, burn, runway; (3) quarterly goal reality check.
  - Read the runway into the agenda: 18-24 months, set ambitious goals with budget and people; 12+ months, stay heads down on product and technical milestones; under 12, start raise prep (narrative, prospect list, data room) and discuss extensions or burn cuts if milestones slip; 3-6 months, red flag, fundraising is the only priority (emergency or internal rounds).
  - Weight the quarterly goals. Equal weights tell the board you cannot prioritize. Use slide design as a forcing function: with under 4 months of runway, fundraising fills the slide. Red means change the plan, not failure.
  - Strategic areas: 1-2 only (fundraising, product priorities, M&A offers, major legal issues, top hires, scientific advisors). Come with a plan and its reasons, not a question.
  - Board matters: approve equity grants from a simple spreadsheet (name, role, shares, fully diluted %, vesting) and state the pool used. End with a short directors-only session; it is standard, not a bad sign.
  - Optional: management presentations, and a social meal where the board meets the team.
  - Prepare: with a template, prep takes a few hours at most. Send the deck a few days ahead. Handle sensitive items (founder pay raise, ESOP top-up, legal) in 1:1 calls first. No surprises.
  - Use the board for what it sees more of: right milestones, fundraise timing, investor intros, deck feedback, storytelling help, amplification, hiring.
  - Fiduciary duty: a VC director owes the company and all shareholders first, but the fund pays them. Name a material conflict and ask the director to disclose and recuse. The company's lawyer is not the founder's lawyer.
  - A board meeting builds a record of plan vs actual that proves execution to the next round.
- How to apply: Draft the agenda with the 30/70 split, inside 60-90 minutes. Weight the quarterly goals against the runway band. Write the business equation and name the weakest lever.

### High-leverage time management [time-management-for-founders, PF 2020]
- When to use: "I'm drowning", or the calendar does not match priorities.
- Routines: 15-minute blocks; fewer decisions; do anything under 2 minutes now. Meetings: review recurring ones often; keep 1:1s short; over 15 minutes needs agenda, purpose, owner, notes; async by default.
- Delegate and say no: "Am I the best person for this?" Hire people who manage up. Run a prioritization cycle every 3 weeks, then 6 weeks, then quarterly.
- Recalibrate: weekly or monthly color-coded time audit; change your management schedule every 12-24 months; important over urgent; no multitasking.
- Sami Inkinen lens: each year 2-3 hires, 2-3 decisions, and a few other items deliver 95% of the value. Spend 30+ minutes a week allocating time to them. Default lens: People, Cash, Strategy.
- How to apply: Ask for last week's calendar by category. Ask the founder to name this year's 2-3 hires and 2-3 decisions.

### Focus: traction vs distraction [psychology-of-focus, JC 2020, guest: Nir Eyal]
- When to use: reactive days, no thinking time, or a to-do-list life.
- Any action is traction or distraction depending on whether you planned it. The worst distraction makes the urgent look important.
- 4 steps: (1) master internal triggers (boredom, uncertainty, fatigue, loneliness, anxiety); (2) make time for traction by timeboxing, not a to-do list; (3) hack back external triggers; (4) prevent distraction with pacts.
- The CEO's only job is to prioritize. Book 30-60 minutes a day to think. Turn your values into time. Run a 10-15 minute Monday schedule sync.
- How to apply: Ask how much thinking time is on this week's calendar and which trigger drives reactive work.

### Taking advice [guide-founder-advice, JC 2020]
- When to use: conflicting advice, a big decision, or building an advisor network.
- Rings: center is you (take your own advice first); ring 1 inner circle (equity holders, long-term, trusted); ring 2 about 6 quarterly advisors; ring 3 about 15 infrequent specialists; edge nodes (promote gems inward).
- From the inner circle, bad advice is worse than no advice. Reference-call CEOs a VC backed before a 7-10 year "marriage".
- 7 receiver biases. You favor advice that: (1) confirms priors; (2) feeds ego; (3) delays hard conversations; (4) is most recent; (5) came first; (6) comes from a favored person; (7) comes in a favored style.
- 7 giver projections: (1) their experience; (2) their personality; (3) their situation (Series C vs seed); (4) their era; (5) overprotectiveness; (6) groupthink; (7) weak empathy for your customers, team, or investors.
- Decision types: small and tactical, ask a few experts and decide fast; big and irreversible, decide at about 70% of the information.
- Advice matrix: messenger style x advice quality. Most dangerous cell: bad advice in a style you like. If all advisors agree, "the math is against you" if you defy them.
- "13 ways of doing anything, and 11 of them will work. Just pick one."
- How to apply: Classify the decision. Name the receiver bias and giver projection in play. Return take, experiment, or decline.

### Second-time founders: 5 advantages and 14 traps [second-time-founders-win-avoid-common-mistakes, JC 2020]
- When to use: the founder has built a company before.
- Advantages (5): network; easier capital; better team (you know the top 5%); better decisions; faster decisions.
- Traps:
  1. Overconfidence and entitlement, leading to superficiality.
  2. Losing beginner's mind; not asking "stupid" questions.
  3. Sycophants.
  4. Too much money too soon ($6M makes you feel like year 2 with no culture or process).
  5. Underestimating luck, the "cascade of miracles".
  6. Impatience: grabbing a mediocre idea out of restlessness.
  7. Making impact the driver, which creates two ways to fail.
  8. No founder-market fit: a money opportunity, someone else's idea, or a VC-offered idea.
  9. Status anxiety: not launching until perfect, or pleasing status players.
  10. Overspending from late-stage budget habits.
  11. Hiring purely out of loyalty.
  12. Over-indexing on past pain. "Don't fight the old ghosts."
  13. Operational blind spots from the prior culture.
  14. Biz-dev deals "because you can".
- How to apply: Run the 14 traps as a self-assessment. Ask where the idea came from and how much luck was in the last win.

### Scientist's mental models [scientific-approach-to-your-company, NFX 2024]
- When to use: the founder judges progress linearly, cannot get people to act, or asks which constraints to fight.
- Science is not belief. Form a hypothesis, test it, adjust or discard it. It is the best method to stop lying to yourself.
1. Spot exponential curves early. Investor yeses, customer demand, and technology all compound. An accelerating rate matters more than today's level; investors care about the terminal value.
2. Manage activation energy. Lower it for what you want (one-click sign-up), raise it for what you do not (hidden cancel links). The biggest hump is the "imagination barrier": make recruits, customers, and investors see the world with your company in it (walk a recruit past "their desk").
3. Break man-made rules, never physics. First ask "is this even physically possible?" A plan that breaks physics signals dishonesty or disaster.
4. Stand under the falling beach balls. New technologies drop money on a field. A $1B ball falls 10-50 times a year and needs you directly under it. A $10B ball rewards founders and early staff. A $100B ball falls about once every 5 years; even a glancing blow pays, so run to it.
- How to apply: Ask for the growth rate of the founder's key curve over the last 3 periods. Ask which barrier stops the next recruit or investor from imagining the outcome.

### Starting or restarting in a downturn [10x-advantage-of-starting-a-company-now, NFX 2020]
- When to use: the founder asks whether to start, restart, or pivot during a downturn. Every example comes from the 2020 pandemic (dated 2020).
- Incumbent weaknesses (4): assets (leases, data centers, stale deals) become liabilities; the cash cow beats new bets; layoffs free talent they cannot rehire; open-sourcing or pricing changes need many sign-offs.
- Picking a field (4): disruption you saw before the downturn accelerates; the hardest-hit sectors reappear in new forms; serve constant emotional needs in new ways (Outdoorsy RVs instead of flights and hotels); go to second- and third-order effects, because first-order ones are crowded.
- Easier now (5): iterating to PMF from a clean slate; getting sales meetings and trials (dated 2020: video calls); people are open to new habits; VC math still works because costs are lower; adversity builds a culture of speed and shared purpose.
- Checklist (5): study which fields change, expecting the future sooner than experts say; build a painkiller and find PMF; test fast, customers first; use the chaos as a smokescreen while others self-select out; confirm you want this, then move fast.
- How to apply: Ask for the first-, second-, and third-order effect behind the idea. Name which incumbent weakness the plan exploits.

### Platform companies: first application and model [what-doesnt-kill-you-mutates, NFX 2022]
- When to use: a platform or core technology (TechBio, deep tech) could serve many applications and the founder cannot choose.
- A platform is core IP that spawns many applications. Check that it is tractable: buildable, stable, and cheap enough to make at the scale the market needs.
- First application: listen to the market. resistanceBio's pharma partners wanted the cell lines the team thought were not cool enough. "Pharma companies want to take your money. Why aren't you letting them?"
- Pick aligned programs: three disparate programs is the worst case; three aligned programs form a pipeline where every tool improvement helps all.
- Business model: vertical (own products) or horizontal (partner, platform as a service). Use an adjacent market for earlier revenue and learning (Centivax: pig influenza vaccines, a $180M a year market).
- Fundraising: about 80% of company-running skill transfers across fields. Answer 3 questions: big enough to return a fund? defensible, magical technology? the right people to execute?
- How to apply: Ask which customer already offered to pay. Ask whether the first 3 programs share tools.

## Diagnostic questions

Stage, cash, downturn
- What is your cash, net burn, and zero-cash date under each of the 5 scenarios?
- What was your burn multiple last quarter? Show the numbers.
- Is growth vs profitability a choice for you, or forced?
- If you double or triple your recovery estimate, what changes?
- Which loss-making, non-strategic customers could you drop? What can you get paid up front?
- Where can you push while competitors coast?
- What share of last week did you spend wearing the Offense Hat? Where is your team on the same split?
- If all you can do is cut and wait, is the idea strong enough to continue?

Founder and CEO
- What is your North Star, and which constituency does it serve?
- Does your last board deck include the bad news?
- Which decisions last month were neither strategic nor mission-critical?
- If I call a junior employee today, can they state the strategy and their part in it?
- Which key curve is accelerating, and over how many periods?

Co-founders
- Do you hold 1:1s and performance reviews with each other?
- What does each founder want: sell for $20M, IPO, or impact? Have you said it aloud?
- Is the friction task conflict or relationship conflict?

Exits and offers
- What does the buyer lack that you have, and how fast is its value compounding?
- What is your standalone path: runway, burn multiple, and next milestone?
- Is personal financial pressure pushing you toward this sale?
- Which director has a conflict on this deal, and has it been disclosed?

Board
- How long was your last board meeting, and what share went to updates?
- How are this quarter's goals weighted, and does the weighting match your runway band?
- For each strategic item, what is your plan and why? Which items need 1:1 calls before the meeting?

Time, focus, advice
- What are this year's 2-3 key hires and 2-3 key decisions?
- How much thinking time is on this week's calendar?
- Is this decision tactical or a one-way door? Which receiver bias is in play?

## Numbers and heuristics

| Heuristic | Value | Source | Status |
|---|---|---|---|
| Runway target | 18-24 months, "at least 24" | [39-moves-survive-thrive-downturn, PF 2022] | dated 2022 |
| Runway target (Reid) | 12 minimum, 18+ preferred | [the-great-reset-reid-hoffman, JC 2020, guest: Reid Hoffman] | dated 2020 |
| Avoid fundraising until | 2024 (as of May 2022) | [39-moves-survive-thrive-downturn, PF 2022] | dated 2022 |
| Start raise with / close with | 9+ months cash / 6+ months left | [39-moves-survive-thrive-downturn, PF 2022] | stable |
| Valuation reset | Public multiples down up to 80%; up to 1/5 of last round | [39-moves-survive-thrive-downturn, PF 2022] | dated 2022 |
| Burn multiple target | Seed/A post-PMF 1-1.5x; later path to under 1x | [39-moves-survive-thrive-downturn, PF 2022] | dated 2022 |
| CAC payback | Under 3-6 months | [new-rules-growth-profitability, PF 2020] | dated 2020 |
| Post-PMF growth (Seed-A) | 3-5x a year in key metric | [new-rules-growth-profitability, PF 2020] | dated 2020 |
| Rule of 40 | Growth % + margin % > 40 | [new-rules-growth-profitability, PF 2020] | stable |
| Recession planning scenario | Revenue 2x as long, at 60-70% | [the-great-reset-reid-hoffman, JC 2020, guest: Reid Hoffman] | stable |
| Recovery estimate multiplier | 2-3x | [psychology-winning-founders-downturns, JC 2020] | stable |
| PE share of startup exits | 4% (2008), 11% (2019) | [new-rules-growth-profitability, PF 2020] | dated 2019 |
| Goal miss | 95% of goal = missed | [39-moves-survive-thrive-downturn, PF 2022] | stable |
| Command-and-control breaks | About 50 people | [slingshots, PF pre-2019] | stable |
| Board split | 30% updates / 70% strategy | [how-to-run-an-early-stage-board-meeting, PF 2021] | stable |
| Board cadence (seed) | Every 6-12 weeks, 1-2 hours; pre-read 48h | [how-to-run-an-early-stage-board-meeting, PF 2021] | stable |
| Board meeting length | 60-90 minutes maximum | [how-to-run-board-meetings-early-stage, NFX 2026] | stable |
| Board runway bands | 18-24 ambitious; 12+ heads down; under 12 raise prep; 3-6 red flag | [how-to-run-board-meetings-early-stage, NFX 2026] | stable |
| Board strategic areas | 1-2 per meeting | [how-to-run-board-meetings-early-stage, NFX 2026] | stable |
| Board prep time | A few hours at most, with a template | [how-to-run-board-meetings-early-stage, NFX 2026] | dated 2026 |
| Advisor rings | About 6 quarterly, about 15 specialists | [guide-founder-advice, JC 2020] | stable |
| Big-decision threshold | Decide at about 70% information | [guide-founder-advice, JC 2020] | stable |
| Value of a year | 2-3 hires + 2-3 decisions = 95% | [time-management-for-founders, PF 2020] | stable |
| Thinking time | 30-60 min a day | [psychology-of-focus, JC 2020, guest: Nir Eyal] | stable |
| Second-time success rates (HBS) | 21% first; 30% prior success; 22% prior failure | [second-time-founders-manual, JC 2020] | dated 2020 |
| Founder time on Offense after cuts | 20% or less during cuts; 20% then 50% after reset; about 80% one to two months after reset | [start-playing-offense, NFX 2020] | stable |
| Team Offense lag | CEO at 50-50, team at 40-60 or 30-70 | [start-playing-offense, NFX 2020] | stable |
| CEO management cycle cadence | Weekly in a startup; monthly in a large company | [strong-startup-ceo, NFX pre-2019] | stable |
| Startup vs standard leadership difficulty | 10x tougher | [strong-startup-ceo, NFX pre-2019] | stable |
| Acquirer urgency (IvyMark) | Valuation set to rise 5-10x a year from network effects | [behind-the-houzz-acquisition-of-ivymark, NFX pre-2019] | dated pre-2019 |
| Beach-ball frequency | $1B: 10-50 a year; $100B: about once every 5 years | [scientific-approach-to-your-company, NFX 2024] | dated 2024 |
| Skills that transfer across fields | About 80% of company-running skills | [what-doesnt-kill-you-mutates, NFX 2022] | stable |

## Traps

| Trap | Sign | Fix | Source |
|---|---|---|---|
| Several layoff rounds | Second cut being planned | One deep, early cut. Tell stay team it is the only one | [39-moves-survive-thrive-downturn, PF 2022] |
| Expecting last round's valuation | Raise plan uses old price | Accept lower. Reopen prior round or use a SAFE | [39-moves-survive-thrive-downturn, PF 2022] |
| Optimism in a downturn | Recovery in "a quarter or two" | Multiply estimates 2-3x. Think like seed | [psychology-winning-founders-downturns, JC 2020] |
| Leaky-bucket growth | Paid spend before retention | Find PMF first | [new-rules-growth-profitability, PF 2020] |
| Blitzscaling without network effects | DTC burn, weak cohorts | Blitzscale only with cohort profit, channels, network effects | [new-rules-growth-profitability, PF 2020] |
| Founder-Dictator | Founder writes every roadmap | Control only strategic decisions. Run Slingshots | [reality-distortion-field, PF pre-2019] |
| Invincibility | Rejecting offers by reflex | Forced reality checks, surveys, 2-3 tough advisors | [reality-distortion-field, PF pre-2019] |
| Stereotypical-CEO act | Founder imitates a role | Be authentic. Keep impeccable agreements | [how-ceos-think-mental-models-shift-founder-to-ceo, PF 2020] |
| Delegating your superpower | Founder off key accounts | Keep key customers and product reviews | [how-ceos-think-mental-models-shift-founder-to-ceo, PF 2020] |
| Co-founders skip 1:1s | "We talk all day anyway" | Start 1:1s and reviews from day one | [the-pyramid-of-cofounder-success, PF 2021] |
| Unspoken exit goals | Surprise at an acquisition offer | Impact-money matrix conversation | [the-pyramid-of-cofounder-success, PF 2021] |
| Board victory lap | 90% updates | Flip to 30/70. Send pre-reads | [how-to-run-an-early-stage-board-meeting, PF 2021] |
| Equal-weight goals | Fundraising looks like any milestone with 4 months of runway | Size each goal on the slide by its priority | [how-to-run-board-meetings-early-stage, NFX 2026] |
| Asking the board to decide | Strategic item framed as "what should we do?" | Bring a plan and its reasons | [how-to-run-board-meetings-early-stage, NFX 2026] |
| Board surprises | Sensitive item first raised in the room | Send the deck days ahead; pre-wire 1:1 | [how-to-run-board-meetings-early-stage, NFX 2026] |
| Unnamed director conflict | A vote helps the fund, not common holders | Ask the director to disclose and recuse | [how-to-run-board-meetings-early-stage, NFX 2026] |
| To-do-list life | Only reactive work | Timebox. Book thinking time | [psychology-of-focus, JC 2020, guest: Nir Eyal] |
| Advice paralysis | Waiting for certainty | "13 ways, 11 work". Decide at 70% | [guide-founder-advice, JC 2020] |
| Defense only | Cuts done, no growth meeting on the calendar | Wear the Offense Hat daily; raise the share after the reset | [start-playing-offense, NFX 2020] |
| Offense right after a layoff | New spend announced the week of cuts | Let the team recover; shift them gradually | [start-playing-offense, NFX 2020] |
| Management rabbit hole | Founder runs the cycle, skips people, vision, culture | Ask the 3 daily questions; repeat the "why" | [strong-startup-ceo, NFX pre-2019] |
| Stating your view first | Team never challenges the CEO | Let the team speak first | [strong-startup-ceo, NFX pre-2019] |
| Linear thinking | Founder dismisses a small but accelerating curve | Track the growth rate, not the level | [scientific-approach-to-your-company, NFX 2024] |
| Three disparate programs | Platform team spread over unrelated applications | Pick aligned programs that share tools | [what-doesnt-kill-you-mutates, NFX 2022] |
| Selling under pressure | Founder in personal debt weighs a mediocre offer | Fix founder pay or use a strategic secondary first | [how-much-should-founders-get-paid, NFX 2026] |

## Tensions

**Runway target.** 12 months minimum, 18+ preferred [the-great-reset-reid-hoffman, JC 2020, guest: Reid Hoffman] vs 18-24, "at least 24" [39-moves-survive-thrive-downturn, PF 2022]. When each applies: use 18-24 in a long downturn with a closed funding market. Use 12-18 as the floor in a short shock.

**Planning scenario.** Calculate a zero-revenue runway [39-moves-survive-thrive-downturn, PF 2022] vs do not plan for zero revenue for 6 months [the-great-reset-reid-hoffman, JC 2020, guest: Reid Hoffman]. When each applies: compute zero revenue as a floor. Plan operations on the conservative downgrade or the 60-70% scenario.

**Hiring in a downturn.** Freeze hiring [28-moves-survive-thrive-downturn, PF 2020] vs hire opportunistically [39-moves-survive-thrive-downturn, PF 2022]. When each applies: freeze after a layoff or when cash-constrained. Hire opportunistically with cash and no recent layoff.

**Growth vs efficiency.** Seed-A founders are "tasked with not being profitable" and under-spending is a bad signal [new-rules-growth-profitability, PF 2020] vs a 1-1.5x burn multiple even at Seed/A, and later stages trade growth for efficiency [39-moves-survive-thrive-downturn, PF 2022]. When each applies: grow hard only with fast payback and a burn multiple in range. In tight markets, efficiency wins.

**Delegation vs hands-on.** Delegate and loosen control [reality-distortion-field, PF pre-2019] vs keep your superpower, key customers, and product reviews [how-ceos-think-mental-models-shift-founder-to-ceo, PF 2020]. When each applies: delegate tactics. Keep strategic, mission-critical work and your unique edge.

**Too much money.** Raising $6-8M early is a second-time trap [second-time-founders-win-avoid-common-mistakes, JC 2020] vs a fresh round in a downturn is a weapon [the-great-reset-reid-hoffman, JC 2020, guest: Reid Hoffman]. When each applies: excess capital hurts before culture and process exist. Capital helps when competitors are starved.

**Conviction vs consensus.** You are your own #1 advisor, yet if all advisors agree "the math is against you" [guide-founder-advice, JC 2020] vs contrarian-and-right is the prize [how-contrarians-think-with-keith-rabois, JC 2021, guest: Keith Rabois]. When each applies: defy unanimous advice only with a specific, stated reason. Advice against your values is probably bad.

**Board meeting length and cadence.** Seed meetings every 6-12 weeks, 1-2 hours, updates monthly [how-to-run-an-early-stage-board-meeting, PF 2021] vs never over 60-90 minutes, and a monthly meeting or a 5-hour quarterly marathon is a bad board [how-to-run-board-meetings-early-stage, NFX 2026]. When each applies: send written updates monthly. Hold the meeting itself every 6-12 weeks and keep it within 60-90 minutes.

**Downturn psychology: win or not lose.** Shift from playing to win to playing not to lose; go to the hospital, not the finish line [psychology-winning-founders-downturns, JC 2020] vs play to win, wear the Offense Hat daily, because defense alone rarely builds an iconic company [start-playing-offense, NFX 2020]. When each applies: in the first weeks after the shock, play not to lose. Once the reset is done, shift most founder time to Offense.

**Sell or hold out.** Reconsider offers you reject by reflex, and decide for all shareholders [reality-distortion-field, PF pre-2019] vs VCs need large exits, and second-time founders who hold out for the large outcome are prized [nfx-fundraising-manual, NFX 2021] [how-much-should-founders-get-paid, NFX 2026]. When each applies: hold out when the standalone path compounds faster than the offer prices in. Sell when steps 1-7 of the exit framework show no better standalone path.
