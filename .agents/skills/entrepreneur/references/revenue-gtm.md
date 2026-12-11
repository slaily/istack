# Revenue and Go-to-Market

Load in mode `gtm` always: how to charge, willingness to pay, AI pricing, the go-to-market playbook, naming, and launch. Founder-led B2B selling, sales stages, the first sales hire, and price structure are in `sales-pricing.md`.

## Questions

1. What is your positioning statement? Premium or value?
2. What unit do customers perceive as value? Is your charge metric that unit?
3. When did you last test willingness to pay? What happened when you doubled the test price?
4. At your price, how many customers make $100M ARR? Is that plausible?
5. Where are you on autonomy × attribution? What does each extra user cost you in inference?
6. Is your pilot paid, with an ROI metric the buyer co-wrote? How much revenue is pilot budget vs workflow budget?
7. Do you sell a tool to the people doing the work, or the outcome of the work?
8. Where does your ICP already gather? Can a user try and buy with a card, without boss approval?
9. Is the output shareable by design? Is the product broken unless people share?
10. How should someone feel on first hearing the name? Can a stranger recall it 3 days later and spell it after hearing it?
11. What are your 1–2 attention goals for the next 6 and 12 months? What are your 3 words for each audience?
12. Which two milestones will your next announcement stack?

## How to charge before how much

- Settle positioning before price: For (target customer) / Who (need) / (Product) is a (category) / That (key benefit) / Unlike (alternative) / (Product) (primary differentiation). Then run a willingness-to-pay test, then pick the charge metric and model. How you charge matters more than how much.
- Have the pricing conversation before building; test with wireframes. Revisit pricing as ongoing work, not a one-time project.
- Describe benefits, not features; rewording value alone can lift revenue by double digits.
- Pick the model from the value unit: subscription (find the value metric; per device beat per user in one case), dynamic, auction, usage (uncaps monetization), or freemium (a model, not a strategy; needs a land-and-expand path). Use paid membership when one or a few universal pains disappear; use points programs in competitive markets. Promotions train customers to wait.
- Diagnose the failure type: feature shock (over-featured, overpriced → versions), minivation (no courage to charge → test higher), hidden gem (withheld for fear of cannibalization → ship it at an inflection), undead (answer nobody wants → re-test the problem).
- Sales-led B2B charges now and tests the ceiling. A bottom-up product with a strong engine uses registration until usage repeats. See `sales-pricing.md`.
- Revenue check: WTP tested; charge metric aligned; matrix quadrant known; paid pilots with ROI; a self-serve path exists. Work the weakest item first.
- In a demand spike, do not raise price (reads as gouging). Gain share, add premium lines (rush delivery), land and expand.
- In a demand drop (typically −10% to −20%), do not cut price. Offer 3 non-price concessions first: more product at the same price, flexible terms, risk/reward deals, bundles or white-glove service, a de-featured entry offer. Switching to usage-based terms is another option.
- Avoid: a discount proposed when demand drops → require three concessions from the list first.
- Avoid: price set after build → test WTP before building.
- Avoid: per-user-per-month by default → test per device, per use, or per outcome.
- Avoid: a free tier that holds the 20% of features carrying 80% of value → restrict usage or design the expansion path.

## Willingness-to-pay test

- Doubling: pitch the value, ask "Would you pay X?" and "Why not?" Double X in later tests until people react strongly.
- Relative anchoring: "If [incumbent] = 100 on value, where are we? On price?" Use when buyers know an incumbent.
- Three bands: acceptable (low-friction growth), expensive (value-priced), prohibitive (rejected). Plot many answers to find demand-curve cliffs.
- Van Westendorp: ask (1) too expensive to consider, (2) so cheap quality is doubtful, (3) getting expensive but still possible, (4) a bargain. Premium positioning prices at the median of Q3; value positioning at Q4.
- Breakeven preference: offer equivalent structures (e.g., 3% vs 30¢ + 1.5% vs 15¢ flat on a $10 sale) and pick the one customers prefer, not the one that looks best on paper.
- Gut-check: $1B valuation at 10x run rate = $100M ARR = 300K subscribers at $30 a month. Scale the math to your price.
- Use round prices for premium products; endings in 9 signal a bargain.
- Pass: buyers push back at your price and some still buy. Fail: an instant "yes" (too cheap) or no one at the expensive band.

## AI pricing matrix: autonomy × attribution

- Score autonomy and attribution separately, low or high, then read the quadrant:

| | Low attribution | High attribution |
|---|---|---|
| Low autonomy | Seat-based | Copilot: hybrid or attribution-linked |
| High autonomy | Usage-based infrastructure | Outcome-based |

- Most early AI products sit on the high-attribution side: attribution is measurable, autonomy is still growing. Pricing moves toward outcomes over time.
- Check inference cost per user against price; AI marginal cost is not near zero.
- Use outcome pricing to win deals. Count it as a moat only if rivals on the same models cannot match it; build defensibility separately (`defensibility.md`).
- Price against the labor budget when the product does a job people are paid for; labor budgets dwarf software budgets. Sell the service that replaces the contractor team, not a tool for the contractors. AI workers win first where work is simple, repetitive, and high-volume; labor is expensive or hard to hire; fault tolerance is high; training data is plentiful; or 24/7 speed and personalization add value.
- Avoid: a flat price with rising inference bills → price for unit economics.
- Avoid: "outcome pricing is our defensibility" → use pricing to attack; build a moat elsewhere.

## Paid pilots and workflow budget

- For each pilot, name the champion, pick the value story, co-write the ROI metric in the buyer's terms, set paid terms, and define the trigger that moves it to workflow budget.
- Match the value story to the buyer: top-line growth → revenue leaders; cost savings → CFO; opportunity cost → CEO.
- Count revenue as durable only once it moves from pilot (experimental) budget to workflow budget.
- Avoid: free or technical-only pilots with no business metric → paid pilot, named champion, co-created ROI model.
- Avoid: pilot revenue mistaken for PMF → track the move to workflow budget and usage per customer.

## Stacking revenue

- Start with one product that brings most revenue, then stack layers. Keep a layer only if it uses existing capabilities, adds a value stream, raises retention, and lowers the cost of adding services; reject it if it fails two or more.
- Price disruption opens best where the incumbent is generic, the service is commoditized, or the labor pool is too small. Follow it with upstream monetization (marketplace, embedded fintech), bundling, performance fees, or usage.
- Quality innovation (same price, far better experience) fits high-price complex services. Win on gross margin and reinvest in marketing; follow with data products or a cheaper DIY tier.
- Avoid: competitors matching your low price → pair disruption with a second layer; prefer scarce-labor markets.

## Go-to-market playbook and motion diagnosis

- Name the current motion: pull (SEO and PR), on-platform push (product-led virality, best for small-group collaboration), or off-platform push (build where users already gather: Discord, Reddit, TikTok, X, LinkedIn, Slack).
- Ground rules: make the product multiplayer (ICP as a node, shareable output, low friction) and make the GTM authentic.
- Pick tactics by ICP: prosumer → self-serve card checkout with no boss approval, prosumer first and enterprise layered later; developer → open source, community first, then sales if needed; any ICP → community where it already gathers, influencer programs that make creators look smart, building in public centered on the customer.
- Lead with self-serve and community for prosumer and developer products. Sell for enterprise AI with pilots and champions (`sales-pricing.md`).
- Use rented platforms for reach and community; keep the core product loop and the customer relationship on your own surface.
- Avoid: SEO and PR pull as the main channel → off-platform push where users already are.
- Avoid: founder posts about the founder's wins → center the customer; share useful data.
- Avoid: "book a demo" as the only path for an AI tool → self-serve checkout, prosumer first.
- Avoid: features added while usage stays flat → ask deeper questions about daily use.

## Naming playbook

- Name the core feeling: on first hearing, while using, when telling a friend. A name evokes a feeling; it does not describe the product.
- Generate 15–100 options; ask friends for ideas, not votes. Test the shortlist with people who speak for the customer.
- Decide within 10 days. Enforce the deadline.
- Test each finalist: recalled without cues 3 days later; spellable after hearing it; no bad sound-alikes; usable as a verb; friendly. A name may "hit 10% wrong".
- Run one brand name; a startup cannot carry two.
- Rename without fear: under 1% of your future audience knows the name now. About 40% of seed companies rename after funding.
- Avoid: a descriptive or faddish name → evocative, friendly, spellable.
- Avoid: a name chosen by family vote → test with customer voices and people with language skill.
- Avoid: weeks without a decision → 10-day deadline.

## Launch: attention plan

- Set 1–2 attention goals for 6 and 12 months tied to customers or the next raise (first 10/50/100 customers). "A couple of stories a month" is a tactic, not a goal.
- Write positioning in 3 words per audience (press, customers, investors, hires); the words set your valuation comps. Use "X for Y" only if X would never enter your business.
- Write the launch article 8–9 months early; it can kill bad ideas. Write the press release with 3–4 points, customer, audience, and price before building.
- Map about 300 power nodes (investors, creators, analysts, authors, reporters), not just the few journalists. Punch up by pitching writers who cover the incumbent.
- Coverage beyond funding news: innovation (a dramatic step up; ~1 in 10 software stories), contrarian thought leadership, or trend stories from your data. Press rarely covers revenue claims.
- Top-tier funding coverage clusters at Series A. Before that, target trade outlets customers read, plus a press release, investor post, and social push. Announce a round within 12 months.
- Hold news and stack two milestones into one headline: funding + launch; stealth exit + named customers; key hire + regulatory milestone. Lead with the problem in the world, not the feature.
- Write the PR plan at least 2 months out: news, date, goals, key message, audience, media strategy, amplification. Prepare owned posts for the company, founders, employees, and investors.
- Skip PR with no real story. Hire a PR firm only with a real story, at least $5M raised, and enough announcements to fill its 4-month minimum (~$15K a month); use a consultant for one story.
- Do not launch a high-bug-surface product; onboard instead: founder runs 5–6+ onboardings a week (first ~200 users) until retention is strong, then hand off in phases. Do a traditional launch when you urgently need capital, candidates, or customers. Before any launch, whiteboard how someone could steal money or cause harm with the product.
- Avoid: coverage count as the goal → tie PR to customer or raise goals.
- Avoid: "can you get me into TechCrunch?" at seed → pick the story to own; trade outlets and owned channels.
- Avoid: milestones announced one by one → stack two into one headline.
- Avoid: the same pitch to press and customers → 3 words per audience.
- Avoid: generic AI-written posts → uncomfortable, from-the-heart thought leadership.

## Sharing loop

- Sharing value = benefit to sharer or recipient (utility or status) − friction of sharing. Widen the gap on every share action.
- Name the motivation each share action triggers: status, identity, being helpful, safety, order, novelty (~50 pieces per hit), validation, voyeurism. Pithy utility language can 10x word of mouth.
- Write copy about the user's self-interest, not about you; people worry how sharing makes them look.
- Remove friction on the share action; keep positive friction and proof of work on the status-earning action.
- Use status scarcity only after a proof of work exists; until then, use scarcity on discounts or tickets. Shift from status to utility at scale. Give every challenge a sense of progression, or users churn.
- Write the language before the feature. Measure everything (up to half of engineering), but find big swings in motivation and language, not A/B tweaks; at 10% monthly growth, look for 40%.
- Avoid: copy that says "we" more than "you" → rewrite around the user.
- Avoid: a waitlist for an unknown product → build status first.
- Avoid: "what one tactic gets 10M users?" → a growth habit sustained for years.
