# Marketplaces

Load in modes `moat` and `gtm` only when the business is a marketplace or market network. For network effect types and false positives, see `defensibility.md`.

## Questions

1. Which type is it: 2-sided, asymptotic (value plateaus as supply grows), or N-sided?
2. What economic advantage does each side get: a higher price, a lower price, or new revenue?
3. How many transactions does $100M revenue need at your ASP and frequency?
4. Which side is harder, and which sales and onboarding tests prove it?
5. What is your white-hot center, and what share of its volume do you capture?
6. What value can one side get before the network exists? Where do suppliers already hunt for customers?
7. Do you serve existing participants or people who could not transact before? Is the main loss trust, communication, or search cost?
8. Do you own the payment flow?
9. What stops users from going around you after the first match, or using a rival in parallel?
10. Which side worries you mid-term? Has that changed by segment or geography?
11. What is your one affordable, high-volume channel per side?
12. Is growth outrunning ops, payments, or unit economics?

## Classify first

- Classify before scoring; the type decides the playbook. Output one label, such as "2-sided, local, B2C, services, heterogeneous supply, supply-constrained".
- Density: local, regional, or global liquidity. Type: 2-sided (includes everyone-buys-and-sells and 3-sided); 2-sided asymptotic (extra supply soon adds little, weak defense); N-sided market network (usually includes SaaS).
- Customer: B2C buys on convenience; B2B buys on control and price. Supply: stuff, services, or labor; homogeneous or heterogeneous.
- Value curve: linear, late-rising (supply builds for years before demand comes), or early asymptote. Asymptote test: could a rival match you with half your supply?
- Check single- vs multi-homing per side. In asymptotic markets, multi-homing removes the durable advantage. Where value keeps rising with scale, the bigger network still wins despite it.
- Avoid: "two-sided, so we have a network effect" while both sides multi-home freely → check homing per side and the value curve.

## Marketplace scorecard

Score each element red/amber/green with one line of evidence. Name the weakest three and map each to a fix in this file.

| # | Element (S = supply, D = demand) | Green signal |
|---|---|---|
| 1–2 | Economic advantage (S, D) | At least one side gains a higher price, lower price, or new revenue. If none does, add one or drop the idea |
| 3–4 | Frequency (S, D) | High is strong, medium OK, low a red flag (jobs marketplaces are the exception) |
| 5 | ASP | Low $10–99, medium $100–600, high $600+ |
| 6–7 | Breadth of potential users (S, D) | Nearly everyone, not a specialist niche |
| 8 | Payment flow | Owned or controlled, even at zero rake |
| 9 | Cost and time of cold start | Low; slow or costly cold starts kill promising companies |
| 10–11 | Multi-tenanting blocked (S, D) | Users meet all their needs on-platform |
| 12 | Disintermediation risk | Low; in-person labor platforms are most exposed |
| 13–14 | Fragmentation (S, D) | Many hundreds+ suppliers, many thousands+ buyers, no dominant player |
| 15 | Asymmetry | Surplus on one side; grow the other side |
| 16–17 | New experience (S, D) | A fresh UI that resets the category and drives word of mouth |
| 18–19 | Complete needs solved (S, D) | Users live in the product all day (SaaS in the payment flow) |
| 20–21 | TAM and market expansion | Adjacent markets open after the white-hot center; the marketplace grows its own TAM 2–4x |
| 22–23 | Affordable, high-volume channel (S, D) | At least one scalable channel; small pockets wither |

Unscored, but they change the playbook: rake (1.4%–70% both work), stuff vs services vs labor, homogeneous vs heterogeneous supply, pollution from too many items, and tiering of products and customers.

## Harder side and liquidity

- Treat liquidity as the product: users who cannot get matched every time leave.
- Find the harder side by testing sales and onboarding on both sides. Put the whole company on it; once it boils, the other side is 2–10x easier.
- Solve a large and probably different problem for each side.
- Go broad enough to see where activity peaks, then appeal tightly to that white-hot center. Capture 85%+ of the best nodes' volume before expanding.
- Use the harder side at cold start. Re-run the constraint test (see Expansion) at each new segment or geography. For labor, pick the side by job tenure.
- Avoid: separate supply and demand teams early → everyone on the harder side.
- Avoid: scheduling and payments shipped while match rate stays flat → fix match quality first.
- Avoid: conversion up, retention down → track long-term retention.

## Cold-start tactics

Pick 3–5, with one line of rationale each. Run the front-page test on anything that touches perceived activity: would you mind it on a national newspaper's front page?

1. Focus: hardest side first when one side is scarce; one tight niche, then repeat; subsidize the most valuable side or niche.
2. Make supply visible: aggregate public data; build one side as an email list; host meetups; connect the sides by hand.
3. Single-player value: a SaaS tool for one side's daily workflow, pushed into channels suppliers already use; software for a third party who brings one side; build the product first, then open the marketplace.
4. Lower the switch: make only one side change behavior; make something suddenly free; favor markets where buyers are also sellers; land one giant user who can mandate the other side.
5. Constrain: geography; a time window (one bidding hour a day); one reason to show up (one deal a day); exclusive access as framing only; pay users with tokens.

- Avoid: bots or personas posing as users → aggregate real data; apply the front-page test.
- Avoid: waitlist hype with no liquidity → exclusivity only as framing, never as the growth engine.
- Avoid: signups without daily use of a free tool → charge $10–250/month when it must become daily workflow; keep it free only when it hooks into a destination suppliers already use.

## Theory of change

- Create transactions for people who could not transact before (restaurants with no delivery, not light consumers). Making existing transactions more efficient is not enough.
- Expect about 4 years before traction and liftoff in years 7–8; B2B takes 5–8 years.
- Name the main loss: trust, communication, or search cost. Signs of a broken market: rules that should never have been needed; people going far out of their way to transact.
- Pick the unlock: a smaller supply unit (a spare room); easy entry for new suppliers; a bundle across suppliers that does not cannibalize them; a trust wrapper (certification, safe harbor).
- Pick the edge: curation (vetting), matching (cutting search cost), or support (payments, contracts, insurance). Strong at vetting → narrow and curated; vetting is hard → support.
- Avoid: discount-driven demand that churns when prices normalize → build for non-participants with structural reasons to join.
- Avoid: supply grows, conversion does not → diagnose the loss source first; more supply does not fix demand-side trust or search.

## Disintermediation and multi-tenanting

- Solve one side's complete needs so it never needs to leave. Require at least one defense per exposed side: mask contact details; declining rake (50% on the first transaction, less after); reward users for reporting an off-platform deal; SaaS workflow lock-in; payment wall plus insurance or financing; tools, reputation, compliance, and leads that exist only on-platform; become the best suppliers' main income channel; split rake (15–25% on deals you source, 1–2% on deals the supplier brings).
- Fix an asymptote with homogeneous supply by adding adjacent features with stronger network effects. With heterogeneous supply that can combine, redefine the unit of supply (individuals into teams) so members form dense subnetworks.
- Avoid: repeat bookings vanish after the first match → mask contacts, declining rake, on-platform-only value.
- Avoid: transactions close off-platform → put up the payment wall early, even at zero rake.
- Avoid: the same commoditized listings on every rival → stack a protocol rivals adopt (a listing feed), then data, then a market network.
- Avoid: supply that competes only by charging less → redefine the unit of supply.
- Avoid: franchisor-level deals that cancel in a downturn → sell to the people closest to the transaction.
- Avoid: capital into commodity tech rivals will also get → invest in the customer relationship and stronger network effects.

## Expansion and growth

- Place the company on two axes, constraint and reach, and use that playbook. Re-run it per segment, geography, and over time.
- Supply-constrained: unlock new supply; turn occasional suppliers into power sellers; route demand to the best suppliers; study supply LTV before subsidizing.
- Demand-constrained: find cheap, scalable demand channels; serve more demand with the same supply, then add adjacent categories; expect supplier multi-tenanting.
- Global: blitzscale once ops, payments, and unit economics hold; slow expansion loses supply to rivals. Local: reach #1 or #2 on the constrained side before replicating, then replicate fast; consider contrarian geographies (suburbs first).
- Add a category only if it helps the core or the core helps it.
- When ops, payments, or unit economics break, cut marketing 80–90%, fix infrastructure, then re-accelerate.
- Invest early in compounding channels (PR, brand, word of mouth). Retention must outweigh any borrowed channel.
- Avoid: an "Uber for X" one-click flow on a nuanced service → re-derive the playbook from constraint and reach.
- Avoid: home-market fill rate drops after expansion → lead on the constrained side first.
- Avoid: sales cycles stalled with the biggest players → start with marginal players on the outskirts.
- Avoid: a few players control most volume → favor markets fragmented on both sides.

## Transaction depth and fintech

- Ladder: lead gen → transactional → managed → fintech-enabled (insurance, financing, banking). Each step can raise take rate. Own the transaction and payments when money or financing is the friction (rideshare, real estate, B2B). Keep a lighter contact model when finding and trusting the right pro is the friction (local services).
- Build fintech only when it is core to unlocking supply and the team can underwrite risk at near-zero margin. Otherwise partner. Do not count on cross-sell.
- Go vertical where complexity, compliance, or attributable skills create value; go horizontal where liquidity across categories is the product.
- Avoid: a commission model chosen for GMV optics → solve the customer's most painful step.
- Avoid: an asset-heavy fintech line ramped before cohorts mature → partner; watch late-cohort losses.

## Market networks

- Use for complex, long-running services where providers are differentiated individuals: profiles plus transactions plus SaaS workflow.
- Enter with SaaS for one critical professional task that pulls in the pro's offline network of clients and peers. Become the portal all money flows through, priced just high enough that users commit.
- Score yes/no: (1) complex, subjective, long-running service; (2) people not interchangeable; (3) collaboration around a project lasting days to years; (4) profiles capture identity better than elsewhere; (5) long-term relationships drive commerce; (6) referrals flow freely; (7) close rate, payment speed, and satisfaction rise.
- Add sides that collaborate on one project inside the SaaS. Sides that steal attention from the core exchange (advertisers) weaken the network.

## Vertical checks

- B2B: ask who is not making money today and what breaks industry habits (new economics, tech, or competitive pressure). Become a tech-enabled broker and automate, or arm brokers with software. Use KYC on both sides. Price the rake to cover human coordinators. Test whether sales can grow without headcount.
- Enterprise gateway (2,000+ employee buyers, thousands of vendors): name the sponsor, gatekeepers, and users. Plan the second sale (adoption after the contract), often harder than the first.
- Labor: aim for standardized, attributable skills. Long tenures → focus on demand; short tenures → supply. High turnover and low salary → staffing fee; otherwise an upfront recruiting fee.
- AI: agents and automation can become supply; the harder supply is to unlock, the bigger the moat. Attract demand with an AI tool, keep it with the marketplace. Go orthogonal and niche.
- Crowded category: find supply that chooses not to join incumbents and why; sell to a different buyer (CEO for talent, not CFO for cost); find one concept that fixes both sides. If it needs marketing acrobatics, it is the wrong concept.
- Demand shock: attack with new supply. Check: growing demand, fragmentation, non-commodity offer, strong margins, low disintermediation, repeat use.
- Avoid: "the incumbents already do this" ends the analysis → look for unserved supply, a locked buyer mindset, or an asymptote.
- Avoid: a media ad side added before content traffic is durable → subscriptions, or wait for durable traffic.
- Avoid: viral content spikes with no retention → open UGC templates and creator network effects.
- Avoid: rivals copy your AI tool in weeks → sell a complete outcome, or monetize up or downstream.
