# Marketplaces and Market Networks

Loaded by `moat` and `gtm` modes only when the founder's business is a marketplace or market network: classify it, score it, plan cold start, and pick the growth and defense playbook.

## Contents

- [Frameworks](#frameworks)
- [Diagnostic questions](#diagnostic-questions)
- [Numbers and heuristics](#numbers-and-heuristics)
- [Traps](#traps)
- [Tensions](#tensions)

## Frameworks

### Step 0: Marketplace type classification [the-nfx-marketplace-scorecard, JC pre-2019]
- When to use: first, before any scoring or playbook. The type decides which retention mechanics and playbooks apply.
- Network effect type, one of three:
  1. 2-sided marketplace (Craigslist, eBay, Poshmark, Upwork). Includes 1-sided cases where everyone is buyer and seller (Match), and 3-sided cases.
  2. 2-sided asymptotic (Uber, Lyft). Extra supply quickly adds little value, so defensibility is lower.
  3. N-sided, that is, market networks (HoneyBook, Houzz, AngelList). These usually include SaaS.
- Geographic density needed for liquidity: regional (Lyft) or global (eBay). Two 1-sided marketplaces can need different densities (Match vs Poshmark).
- Target customer: B2C buys on convenience. B2B buys on control and price, which is harder to design for.
- Add the unscored attributes: stuff (Poshmark), services (Uber), or labor (Upwork); homogeneous supply (Uber) or heterogeneous supply (Upwork).
- Add the constraint and reach axes from the expansion 2x2 below [marketplace-expansion-framework, PF 2021].
- Rule: two-sided does not by itself mean a network effect. Check single-homing vs multi-homing on each side and the value curve (linear, late-rising like OpenTable, or early-asymptote like Uber) [network-effects-manual, JC 2021; the-four-types-of-defensibility, JC 2021, guest: Scott Cook].
- How to apply: output a type label (for example "2-sided, local, B2C, services, heterogeneous supply, supply-constrained"). Route to the matching vertical framework below.

### NFX Marketplace Scorecard, 23 elements [the-nfx-marketplace-scorecard, JC pre-2019]
- When to use: to audit a marketplace for investability or find its weakest levers. A higher score means higher potential. Founders can also use it to describe the business when fundraising.
- Base rule: at least one side must get an economic advantage (higher price, lower price, or revenue where there was none). If no side does, add one or find another business.
1. Economic advantage for supply.
2. Economic advantage for demand. Square gave merchants a 20–30% revenue bump; Airbnb gives hosts new revenue and guests a lower price than a hotel.
3. High frequency on supply.
4. High frequency on demand. High is a strong signal, medium is OK, low is a red flag. Jobs marketplaces succeed despite low frequency.
5. High ASP. Ask how many sales a $100M business needs. Bands: Low $10–99, Medium $100–600, High $600+ (OpenTable $1, Poshmark $40, Airbnb $300+, Outdoorsy $1,000+, Hired $10,000).
6. Many suppliers would use it.
7. Many buyers would use it. Score the breadth of the potential user base (Craigslist: nearly everyone; B2B chemicals: specialist).
8. Own or control the payment flow. Put up the "payment wall" early, even with no rake.
9. Cost and time to solve chicken-or-egg. Promising companies died because it was too slow or costly.
10. Avoid or block multi-tenanting on supply.
11. Avoid or block multi-tenanting on demand. Fix it by meeting all of the user's needs (#19). Rideshare is the cautionary case.
12. Avoid disintermediation. Real-life labor platforms are most exposed (HomeJoy raised $40M and shut down).
13. Fragmentation on supply.
14. Fragmentation on demand. Look for many hundreds+ suppliers and many thousands+ buyers, with no dominant player.
15. Asymmetries to use for growth. Upwork and LendingClub have surplus supply, so they grow demand; Uber has surplus riders, so it grows supply. Connect the white-hot center of one side to the matching hot spot on the other.
16. New experience for supply.
17. New experience for demand. A fresh UI on an old market can reset the category and drive word of mouth (eBay vs flea markets).
18. Solve the complete needs of supply.
19. Solve the complete needs of demand. Get users on the platform all day (Ivy's designer SaaS put it in the payment flow).
20. TAM. Small markets spill into adjacent ones once the white-hot center is found, so true TAM is often invisible at seed or Series A.
21. Market-expanding properties. The marketplace grows its own TAM 2–4x (Poshmark brought about 4M more women to selling).
22. Affordable, high-volume growth channels for supply.
23. Affordable, high-volume growth channels for demand. You need at least one scalable, affordable channel. Small acquisition pockets wither.
- Unscored considerations (not better or worse, but change the playbook):
  - Rake: 1.4% to 70% can both work.
  - Stuff, services, or labor.
  - Homogeneous or heterogeneous supply.
  - Pollution risk from too many items, and the UI fixes for it.
  - Tiering of products and customers, and how interface and pricing adjust per tier.
- How to apply: score each element red/amber/green with one line of evidence. Name the weakest 3. Map each to a fix from the 19 tactics, the 24 B2B ways, or the fintech ladder.

### Harder side first, white-hot center, and liquidity [19-marketplace-tactics-for-overcoming-the-chicken-or-egg-problem, JC pre-2019; 24-ways-b2b-marketplace, JC 2021]
- When to use: before any cold-start tactic, and whenever growth stalls.
- Liquidity is everything. Craigslist had bad UX but liquidity, so Uber and Lyft recruited early drivers there. "If you can't get matched every time, you go elsewhere" [billion-dollar-marketplace-thumbtack, PF 2019, guest: Marco Zappacosta].
- Find the harder side by testing sales and onboarding on both sides. Put the whole company on it. Once it reaches its boiling point, the other side is 2–10x easier.
- Do not split into supply and demand teams early.
- Find the white-hot center: go broad enough to see where activity is highest, then appeal tightly to that niche. Capture 85%+ of the best nodes' volume before expanding.
- Within a side, nodes differ in value by up to 1,000x [network-effects-manual, JC 2021].
- Cook's rule: solve a large and probably different problem for each side; a 2-sided marketplace is "like running two companies at once" [the-four-types-of-defensibility, JC 2021, guest: Scott Cook].
- Thumbtack lesson: obsess over match quality before building scheduling and payments; sharper focus could have saved 1–2 years [billion-dollar-marketplace-thumbtack, PF 2019, guest: Marco Zappacosta].
- How to apply: ask which side is harder and what evidence proves it. Ask for the white-hot center and the share of its volume captured.

### 19 tactics for the chicken-or-egg problem [19-marketplace-tactics-for-overcoming-the-chicken-or-egg-problem, JC pre-2019]
- When to use: cold start, or opening a new geography or category.
1. Get the hardest side first. Use when one side is scarce; Outdoorsy's RV owners, then demand came 5x faster and cheaper.
2. Appeal tightly to a niche and repeat (white-hot center). Use when the market is broad; eBay with Beanie Babies, Uber with SF black cars.
3. Subsidize the most valuable side or niche. Use when one side's value justifies cash; Uber paid drivers, ClassPass paid gyms upfront.
4. Make supply look bigger with automation. Use when public data exists to aggregate; Yelp, Indeed, Goodreads.
   - 4A, faking activity (Reddit personas, PayPal's eBay bot) risked both companies. Test: would you mind it on the WSJ front page?
5. Build one side as an email list. Craigslist, Threadless.
6. Host meetups and gatherings. Hard to scale, but they show activity and give feedback; Posh Parties, Yelp Elite.
7. Build a SaaS tool for one side. Use when supply has a daily workflow; OpenTable, HoneyBook, StyleSeat.
8. Give software to a third party who brings one side. Android to phone makers; MySpace profiles to bands, who brought fans.
9. Find one giant user. Use when one buyer can mandate supply; Siemens requires vendors to be on Candex to get paid.
10. Make only one side change behavior. Square beat about 10 funded rivals because buyers kept using their cards.
11. Make something free suddenly. Robinhood, Napster, Skype.
12. Make a product first, then open a marketplace. Amazon retail then marketplace (now 50% of transactions); Apple built the first 32 apps.
13. Connect the two sides by hand. Zappos bought shoes at stores; Zenefits.
14. Favor markets where buyers are also sellers. Poshmark, Match.
15. Create exclusive access. Gilt, Gmail. JC: "it almost never works."
16. Set a geographic constraint. Lyft, Yelp, Craigslist.
17. Set a time constraint. Tophatter bidding only 8–9pm PT; HQ Trivia.
18. Set a demand constraint. One reason to show up; Groupon's one deal a day, Fiverr's $5.
19. Pay users with tokens. OpenBazaar, Wemark.
- Add-on: network-independent (single-player) value. Thumbtack gave pros a free profile tool that republished to Craigslist, where they already hunted for customers [billion-dollar-marketplace-thumbtack, PF 2019, guest: Marco Zappacosta].
- Cook's three methods: virality (LinkedIn invites), incentives (PayPal $5 + $5), standalone value (OpenTable software) [the-four-types-of-defensibility, JC 2021, guest: Scott Cook].
- How to apply: pick 3–5 tactics with a one-line rationale each. Run the WSJ test on every tactic that touches perceived activity.

### Theory of change: disruptive marketplaces [disruptive-marketplaces, JC 2021, guest: Scott Duke Kominers]
- When to use: at the idea stage, or when the marketplace only makes existing transactions more efficient.
- "Better" is not enough. Efficiency marketplaces improve existing transactions (Angi). Disruptive marketplaces create transactions for non-participants (Airbnb, Uber, DoorDash, Poshmark, Outschool).
- Find the real non-participants. Food delivery's disruptive potential was restaurants with no delivery, not light consumers.
- Name the source of value loss: trust, communication, or search cost. More supply does not fix a demand-side trust or search problem.
- Signals of a broken market: rules that should never have had to be rules (Al Roth); people going far out of their way to transact.
- Four transaction types that unlock disruption:
  1. Smaller supply unit. Airbnb's spare room turns non-performing assets into rentable ones. Disruption happens at "sucking in," when existing participants want it too.
  2. New supply opportunities. Make entry easy for new suppliers (Amazon Marketplace, Substack, Patreon).
  3. Bundles. Roll up units from many suppliers into a non-cannibalizing bundle (ClassPass, Hotwire). Not good enough to cannibalize the main market at first; worth enough for operators to join.
  4. Trust wrappers. Certification or safe harbor where a trust failure blocks transactions.
- Three design dimensions:
  - Curation: structure which transactions can happen (vetting). Raises average and worst-case quality.
  - Matching: decide which ones happen ("we recommend five"). Cuts search cost.
  - Support: help them happen (payments, contracts, insurance, returns; at the extreme, buy, improve, resell).
- Pick the dimension where you have comparative advantage. If you can vet supply, build narrow and heavily curated. If vetting is hard, go for support.
- Marketplaces ask people to change behavior. Expect about 4 years before anything happens and liftoff in years 7–8.
- How to apply: ask who the non-participants are, which value-loss source dominates, which of the 4 types applies, and which of the 3 dimensions is the founder's edge.

### 24 ways B2B marketplaces win [24-ways-b2b-marketplace, JC 2021]
- When to use: any B2B marketplace, at design and through the 5–8 year build.
- Why now (6 reasons the 2000-era wave failed and no longer applies): buyers expect to buy online; financial infrastructure exists; the internet is far bigger (about 300M online then); mobile and IoT bring supply and data in; founders accept running managed marketplaces; a more digital generation owns businesses. Failed first wave: FreeMarkets, VerticalNet, Chemdex, ChemConnect, E-steel, Quadrem.
- Timing frame: economic impetus, user behavior, enabling technologies.
- Strategy (1–8):
  1. Create a new set of transactions: take non-participants from $0 to $X; incumbents will resist.
  2. Understand B2B buyer psychology: margin, rake worry, quality, certainty, edge, fear of dependence.
  3. Study clever pricing: who carries the rake, whether it sits in the shown price, whether to show price.
  4. Look for the "network interrupt": new economics, new tech, or competitive pressure that breaks industry habits.
  5. Start on the outskirts with marginal nodes, not incumbents at the center.
  6. Talk to customers and build friendships (up to 50% of founder time in some phases).
  7. Avoid markets that are too consolidated.
  8. Be patient through seasons; expect to change pricing, guarantees, geography, incentives, and fintech.
- Brokers (9–10):
  9. Become a broker yourself (tech-enabled brokerage), then automate one or both sides. Discovery alone is not enough in B2B.
  10. Build software for brokers to turn them into advocates (Trulia's XML feed).
- Sales and trust (11–15):
  11. Offer a free or subsidized trial; state future cost; use a limited "Pioneers Club" for urgency.
  12. Script your growth path; B2B networks are dense and everyone talks.
  13. Establish trust with KYC on both sides.
  14. Add consultation services.
  15. Add coordinators (managed marketplace) and price the rake to cover them.
- Product (16–22):
  16. Create SaaS workflow tools for repeat use and against multi-tenanting.
  17. Find the white-hot center; capture 85%+ of the best nodes' volume.
  18. Focus on the harder side.
  19. Become fintech-enabled (insurance, financing) against disintermediation.
  20. Go mobile; find the "can't-live-without" mobile feature.
  21. Use notifications for transparency (consumer-style tracking).
  22. Provide intermediate warehousing: more revenue, more cost and risk.
- GTM (23–24):
  23. Hire the best salespeople and former brokers, with their book of business.
  24. Target new products and services, where margins are higher and incumbents look away.
- Software-leverage test: how much human labor and friction can software replace? Can sales grow without headcount? [3-reasons-why-moov, JC 2021]
- How to apply: ask who is not making money today, what the network interrupt is, and whether to become the broker or equip brokers.

### Enterprise gateway marketplaces (EGM) [enterprise-gateway-marketplaces, JC 2021]
- When to use: a marketplace connecting enterprises (2,000+ employees) with thousands of outside vendors. Combines SaaS embedding with marketplace network effects. Archetype: Candex pays vendors on the enterprise's behalf for purchases under $150K.
- Four attributes:
  1. A gateway: one access point for many buyers.
  2. Approval by IT, legal, finance, HR, and procurement, plus ongoing compliance (tax, payments, security, HIPAA).
  3. Trust in supply built through data.
  4. Vendor help to comply with each enterprise's rules.
- Three demand stakeholders: executive sponsors; gatekeepers (legal, compliance, procurement, security); employee users.
- The "deadly second sale" (adoption after the contract) is often harder than the first, especially with usage-based revenue.
- Upside: one enterprise brings hundreds to tens of thousands of buyers, which can solve chicken-or-egg alone.
- Six tactics:
  1. Generate frequent interactions.
  2. Spread inside the organization (land and expand).
  3. Design for team usage: group actions, referrals, notifications.
  4. Expand enterprise workflow tools.
  5. Be a complete vertical solution to prevent multi-tenanting.
  6. Use consumer-grade design.
- How to apply: name the sponsor, gatekeepers, and users. Ask for the second-sale plan.

### Market networks, 7 attributes [10-years-about-market-networks, JC pre-2019]
- When to use: complex, non-interchangeable services where the provider is a differentiated individual.
- Definition: network elements (profiles, 360° communication) plus marketplace transactions, with SaaS workflow around long projects. More defensible than network, marketplace, or SaaS alone.
- Entry: a SaaS tool for one critical professional task, which then pulls in the professional's offline network of clients and peers (HoneyBook: planners pull florists and photographers into a project).
1. Target complex services judged subjectively and run long (events, remodels), not commodity gigs.
2. People matter; they are not interchangeable.
3. Collaboration happens around a project lasting days or years.
4. Unique profiles capture identity better than elsewhere online.
5. Long-term relationships drive commerce.
6. Referrals flow freely ("referrals are gold").
7. Transaction velocity and satisfaction rise: close rate, payment speed, fewer miscommunications.
- Candidate verticals: law, travel, residential and commercial real estate, media production, architecture, investment banking, interior design, personal finance, construction, consulting.
- Recess advice for software-mediated marketplaces: become the SaaS portal all money flows through, priced "just enough" that users commit [founder-room-jack-shannon-recess, JC pre-2019].
- How to apply: score the 7 attributes yes/no. Ask which single SaaS task is the entry point.

### Media marketplaces, 14 questions [media-marketplaces, JC 2020]
- When to use: the business monetizes attention.
- Structure: content is supply, attention is demand. With ads, the audience becomes supply and advertisers a third side. More sides make the network less durable, because ads steal attention from the core content market. Subscriptions reduce the model to two sides.
- Place yourself on: monetization (ads, subscription, both); production (list third-party, produce own, or evolve like Netflix); curation (open like YouTube or selected like Netflix); utility vs entertainment.
- "Make ads the content": Craigslist, Google search ads, influencers.
- UGC templates without network effects create a "fresh produce" treadmill (Tickle needed 50 staff and 5 PhDs to keep producing quizzes).
1. Two-sided or three-sided?
2. Ads, subscriptions, or a mix?
3. How entertaining or valuable can the ads be?
4. Does your team produce content, or outside suppliers?
5. Could your audience produce content?
6. If so, what are the UGC templates?
7. How open or narrow are the templates?
8. Can you create a direct network effect on the content side?
9. Entertainment or utility?
10. Is there a new media unit or format?
11. Is there new utility content?
12. Is there a new subscription bundle?
13. Can something be unbundled to attract many users?
14. Is there exclusive content?
- How to apply: walk all 14. Flag any 3-sided ad model that adds advertisers before content traffic is durable.

### Labor marketplaces [labor-marketplaces, PF 2020]
- When to use: the supply is people's work.
- Four trends: greater service complexity; verticalization and owning the transaction; tech-enabled labor unlocking supply; reskilling and upskilling on the same platform.
- Complexity spectrum: gig (simple, commoditized, frequent: Uber, TaskRabbit), then the talent-economy sweet spot (standardized, attributable skills such as certifications: RigUp, nurses, construction), then knowledge work (LinkedIn, which verticals complement).
- Monetization: staffing model (ongoing % of salary) or recruiting model (upfront fee). Higher turnover and lower salary favor staffing.
- Side selection: for semi-permanent or permanent jobs, focus on demand (employers transact more often). For short tenures, focus on supply.
- Success comes down to two things: driving liquidity and reducing disintermediation.
- How to apply: place the founder on the spectrum, then pick model and focus side from tenure and turnover.

### New marketplaces in crowded spaces: 3 steps [new-marketplaces-where-others-see-crowds-ateam, NFX 2022]
- When to use: the founder's category already has dominant marketplaces (labor, delivery, transit). Incumbents can hide an unserved supply segment, a locked demand mindset, or an asymptote.
- Two ways to unlock latent supply: technology and automation [labor-marketplaces, PF 2020], or redefine the unit of supply. Fiverr turned freelancers into a SKU catalog; A.Team turned individuals into teams.
- Asymptote signal: each new member adds little value for others, and supply can differentiate only by charging less. One-off solo gig work does this.
1. Find holes on the supply side. Who is not served, and is the gap emotional, financial, a working mode unnatural to the industry, or unexciting work? Find supply that should participate but chooses not to, and ask what would bring it in.
2. Find holes on the demand side. Sell a new product to the same demand before you look for new demand. How does demand value the existing supply? Can you change that? Which executive holds a different mindset (sell to CEOs and product leaders for talent, not to the CFO for cost)? What would demand want that is not available now?
3. Find one actionable, unifying concept that fixes both sides: the core unit of work (teams). On supply it raised each person's value and formed dense subnetworks, which removed the asymptote. On demand it moved contract work from cost-cutting to solving bigger problems faster.
- Validation signal: the energy is visible without marketing acrobatics. A concept that needs propping up is the wrong one.
- Cultural shifts are tailwinds, not the core insight.
- How to apply: run the step 1 and step 2 questions per side. Ask for the unifying concept and how it changes the value curve on each side.

### Fintech-enabled marketplaces [fintech-enabled-marketplaces, PF pre-2019; new-operating-manual-fintech-enabled-marketplaces, PF 2022]
- When to use: money already flows through the marketplace, or financing friction blocks supply or demand.
- Phase ladder (each step improves experience and raises take rate):
  1. Lead gen (horizontal, then vertical): Craigslist, HomeAway; Trulia, Zillow.
  2. Transactional: Airbnb.
  3. Managed: Redfin; tightly managed hospitality.
  4. Fintech-enabled: Opendoor, Ribbon (insurance, financing, banking).
- "The money is in the money." Own the payment flow even at zero rake [the-nfx-marketplace-scorecard, JC pre-2019].
- Catalysts: consumer expectation of immediacy; money already flows through marketplaces; better ML and data for underwriting; new fintech infrastructure plus debt and equity capital (2022 adds Covid).
- Five native advantages:
  1. Capture demand by removing friction (Fair.com, Ribbon).
  2. Unlock latent supply (Airbnb's $1M host insurance, Opendoor's balance sheet).
  3. Reduce multi-tenanting by expanding the relationship (Square).
  4. Subsidize product or marketing via bundling: higher ARPU at the same CAC makes unprofitable channels profitable.
  5. Remove misaligned incentives by having one participant take several roles (2022).
- B2B sweet spot: non-commoditized goods; fragmented market; unlocks new supply; high operational and financing friction.
- Build vs partner (2022, after Zillow Offers): building needs finance and ops DNA, survives near-zero margin, and must not ramp before cohorts mature. Otherwise partner (Amazon with Affirm). Do not overstate cross-sell. A consumer estimate is not a risk-adjusted purchase model.
- How to apply: place the founder on the ladder. Ask which of the 5 advantages a fintech service unlocks, then run the build-vs-partner check.

### Disintermediation and multi-tenanting defenses [the-nfx-marketplace-scorecard, JC pre-2019; labor-marketplaces, PF 2020]
- When to use: trust-heavy or repeat services (babysitting, home improvement, cleaning, tutoring), asymptotic networks, or commoditized supply.
- Core defense: solve one side's complete needs so it never needs to go elsewhere.
- Tactic library:
  1. Mask contact details (Uber, Lyft phone masking).
  2. Declining rake: Tutor.com took 50% on the first transaction, less on each after.
  3. Reveal incentive: Hired sent a $150 champagne bottle so the candidate named the employer, which then got the $10K invoice.
  4. SaaS workflow lock-in for repeat use [24-ways-b2b-marketplace, JC 2021].
  5. Payment wall plus fintech services (insurance, financing) [24-ways-b2b-marketplace, JC 2021].
  6. Tools, reputation, insurance, compliance, and leads that exist only on-platform [network-effects-bible, JC pre-2019].
  7. Become the primary income channel for your best suppliers [marketplace-expansion-framework, PF 2021].
  8. Split rake: 15–25% on deals you source, about 1–2% on deals the supplier brings [founder-room-jack-shannon-recess, JC pre-2019].
- Stack network effects over commoditized supply: Trulia layered marketplace, then protocol (XML feed competitors adopted), then data (Q&A), then market network [the-nfx-of-trulia-building-a-3-5-billion-marketplace, PF pre-2019].
- Asymptotic networks (rideshare plateaus at about 3–4 min pickup) defend weakly by scale. Add adjacent features with stronger network effects, such as commuter networks [lyft-uber-battle-ridesharing-dominance, PF pre-2019].
- Trulia lesson: sell to those closest to the transaction (individual agents), not distant franchisors, who cancelled in 2008.
- How to apply: ask what stops users from going around the platform after the first match and from using a rival in parallel. Require at least one tactic per exposed side.

### Expansion 2x2 and replication rules [marketplace-expansion-framework, PF 2021]
- When to use: choosing the growth playbook, a new geography, or a new category. The binding constraint changes over time, by segment, and by geography, so re-run it.
- Axis A, constraint. Heuristic: which side worries you mid-term, and where will time and money go long-term?
  - Supply-constrained (Uber, Airbnb, StockX, DoorDash, OpenTable, Hipcamp): innovate to unlock supply; turn occasional suppliers into power sellers; push demand to the best suppliers to become their primary channel; study supply LTV before subsidizing; supply tools first.
  - Demand-constrained (Amazon, Zillow, Expedia, Booking): find cheap, scalable demand channels; capture more demand with the same supply (new geographies), then adjacent categories; expect supplier multi-tenanting; use product innovation and personalization (Prime).
- Axis B, reach:
  - Global (Airbnb, eBay, Etsy): blitzscale, because the prize is bigger and turf is harder to defend; still localize. A global marketplace that expands too slowly loses supply to rivals.
  - Local (Uber, DoorDash, Grubhub, Thumbtack): do not expand early, because it drains core liquidity. Many local networks together can act like a national one.
  - Most mix both (Uber riders use it about 90% in their hometown).
- Replication rules:
  1. Reach #1 or #2 on the constrained side before replicating, then replicate fast.
  2. Consider contrarian geographies: DoorDash went suburbs-first; rural rideshare trial was 19% vs 39% overall [lyft-uber-battle-ridesharing-dominance, PF pre-2019].
  3. Do not overfit another marketplace's playbook (Uber's city-GM model).
  4. New categories must benefit the core or benefit from it; otherwise you are "just doing new startups" [rise-of-reality-entrepreneurs, JC 2021].
- Trulia lesson: launched in one state, national within a year [the-nfx-of-trulia-building-a-3-5-billion-marketplace, PF pre-2019].
- How to apply: place the founder in one of the four cells and read back that cell's playbook.

### Growth model for network-effect businesses [reid-hoffman-network-effects-interview-james-currier, JC pre-2019, guest: Reid Hoffman]
- When to use: setting the growth plan after liquidity exists in the core.
- Minimize 2 growth limiters: product/market fit and operational scalability.
- Maximize 4 growth factors: TAM, distribution, high gross margins, network effects.
- Distribution can matter as much as product. Network-effect businesses cannot grow slowly.
- App stores offer little discovery, so use existing networks as a "booster rocket," then virality.
- Poshmark lesson: when growth outran ops, payments, and unit economics in 2013, it cut marketing 80–90%, fixed infrastructure (Posh Post, Posh Pay), then re-accelerated [iconic-marketplace-poshmark-story, JC pre-2019, guest: Manish Chandra].
- Thumbtack lesson: invest early in compounding channels (PR, brand); retention must eventually outweigh any borrowed channel [billion-dollar-marketplace-thumbtack, PF 2019, guest: Marco Zappacosta].
- How to apply: name the weaker limiter and the strongest factor. Ask whether ops, payments, and unit economics hold at the next growth step.

### Demand shocks [demand-shocks, PF 2021]
- When to use: an abnormal event creates a supply and demand imbalance in the founder's category.
- Fast startups build liquidity faster than incumbents can evolve (2008 plus mobile gave Uber, Lyft, Airbnb, DoorDash, Instacart).
- When demand surges, innovate on supply: unlock new supply through technology or automation; create radical substitutes, not alternatives; move 100%-offline behavior online.
- A temporary surge can serve as a wedge (Airbnb during event-driven hotel shortages).
- Basics checklist: large or growing demand; high fragmentation; non-commoditized offering; strong margins; low disintermediation; repeat usage.
- Latent or new supply is a recurring NFX timing pattern (car roofs, homes as workspaces) [3-reasons-why-nfx-is-investing-in-firefly, JC pre-2019; 3-reasons-why-nfx-invested-in-codi, JC 2020].
- How to apply: ask what shock exists, which supply innovation answers it, and run the 6-item checklist.

### AI-first marketplace [ai-first-marketplace, PF 2023]
- When to use: any marketplace built or rebuilt after 2023, or one whose supply AI can automate.
- Four architectural levers:
  1. Automation-unlocked supply: copilot, then autopilot, then agents as supply ("infinite supply"). Race-to-the-bottom risk; move monetization up or downstream. The harder supply is to unlock, the bigger the moat (Moov).
  2. Better demand-side embedding: a breakthrough AI tool attracts demand, then monetize downstream (Tailorbird: drawings, then bids). "Demand will come for your AI services. They'll stay for your marketplace."
  3. Reimagine the search box: capture awareness and consideration, not only intent and purchase. Move from pull to push subtly; no "arranged marriage."
  4. Internal efficiency on demand and supply costs (Smith.ai), which lets new players undercut incumbents on take rate.
- Buying cycle: awareness, consideration, intent, purchase, repurchase. Most marketplaces capture only consideration and intent.
- Five-level deployment spectrum:
  1. AI Enhanced: internal efficiency; the minimum.
  2. AI Product Extension: a lock-in feature (Triple Whale's ad generator).
  3. AI-Enabled: an algorithm at the core (Lev's matching).
  4. AI is the Product: powerful but fragile; must deliver a complete one-click outcome (EvenUp's demand letters).
  5. AI-First: could not exist before; AI-to-AI platforms.
- Three opportunity areas: native AI marketplaces (GPUs, data, labeling, then agent marketplaces; the 2026 update adds agents transacting with agents); leapfrogging digital laggards (legal, construction, manufacturing, govtech, health); unlocked supply plus better demand experience in niches incumbents neglect.
- Incumbents are more aware than in the mobile era. Go orthogonal and niche; do not attack Amazon head-on.
- How to apply: place the founder on the 5 levels. Ask which of the 4 levers applies, and how hard their supply is to unlock.

## Diagnostic questions

Type and fundamentals
1. Which network effect: 2-sided, asymptotic, or N-sided? Does value keep rising with scale, or plateau? [the-nfx-marketplace-scorecard, JC pre-2019]
2. How much geographic density does liquidity need? Local, regional, or global? [marketplace-expansion-framework, PF 2021]
3. What economic advantage does each side get: higher price, lower price, or new revenue? [the-nfx-marketplace-scorecard, JC pre-2019]
4. How many transactions does a $100M business need at your ASP and frequency? [the-nfx-marketplace-scorecard, JC pre-2019]
5. How fragmented is each side? Could one player's exit cripple you? [24-ways-b2b-marketplace, JC 2021]
6. Do you own the payment flow? What would a payment wall at zero rake take? [the-nfx-marketplace-scorecard, JC pre-2019]

Theory of change
7. Are you building for existing participants or non-participants? Which side are the non-participants on? [disruptive-marketplaces, JC 2021, guest: Scott Duke Kominers]
8. Is the main value loss trust, communication, or search cost? What is your special edge in fixing it? [disruptive-marketplaces, JC 2021, guest: Scott Duke Kominers]
9. Where do people go far out of their way to transact today? [disruptive-marketplaces, JC 2021, guest: Scott Duke Kominers]
10. Is your edge curation, matching, or support? [disruptive-marketplaces, JC 2021, guest: Scott Duke Kominers]

Cold start
11. Which side is harder, and how did sales and onboarding tests prove it? Is the whole company on it? [19-marketplace-tactics-for-overcoming-the-chicken-or-egg-problem, JC pre-2019]
12. What is your white-hot center, and what share of its volume do you capture? [24-ways-b2b-marketplace, JC 2021]
13. What single-player value can one side get before the network exists? Where do suppliers already hunt for customers? [billion-dollar-marketplace-thumbtack, PF 2019, guest: Marco Zappacosta]
14. Can you make only one side change behavior? Is there one giant user who could mandate the other side? [19-marketplace-tactics-for-overcoming-the-chicken-or-egg-problem, JC pre-2019]

Defense
15. What stops users from going around you after the first match, or using a rival in parallel? [the-nfx-marketplace-scorecard, JC pre-2019]
16. Are you the primary income channel for your best suppliers? [marketplace-expansion-framework, PF 2021]
17. Is your supply commoditized? Which network effect could you stack on top? [the-nfx-of-trulia-building-a-3-5-billion-marketplace, PF pre-2019]

Growth and expansion
18. Mid-term, which side worries you more? Has that changed by segment or geography? [marketplace-expansion-framework, PF 2021]
19. For a local network: are you #1 or #2 on the constrained side before replicating? [marketplace-expansion-framework, PF 2021]
20. Are you copying another marketplace's playbook without checking your own constraint and reach? [marketplace-expansion-framework, PF 2021]
21. Is growth outrunning ops, payments, or unit economics? Should you brake? [iconic-marketplace-poshmark-story, JC pre-2019, guest: Manish Chandra]
22. What is your one affordable, high-volume channel per side? [the-nfx-marketplace-scorecard, JC pre-2019]

Business model and verticals
23. Where are you on the ladder (lead gen, transactional, managed, fintech)? Build or partner for the next step? [new-operating-manual-fintech-enabled-marketplaces, PF 2022]
24. Are you solving your problem (wanting commission) or your customer's most painful step? [billion-dollar-marketplace-thumbtack, PF 2019, guest: Marco Zappacosta]
25. B2B: who is not making money today? What is the network interrupt? Become the broker or equip brokers? [24-ways-b2b-marketplace, JC 2021]
26. B2B: how much labor and friction can software replace? Can sales grow without headcount? [3-reasons-why-moov, JC 2021]
27. EGM: who are your sponsor, gatekeepers, and users? What is your second-sale plan? [enterprise-gateway-marketplaces, JC 2021]
28. Labor: are skills standardized and attributable? Do tenure and turnover call for staffing or recruiting? [labor-marketplaces, PF 2020]
29. AI: can agents become supply? How hard is your supply to unlock against a race to the bottom? [ai-first-marketplace, PF 2023]
30. Is there a demand shock in your category, and what supply innovation meets it? [demand-shocks, PF 2021]
31. Crowded category: which supply chooses not to join the incumbents, and why? Which buyer inside demand sees that supply differently? [new-marketplaces-where-others-see-crowds-ateam, NFX 2022]

## Numbers and heuristics

| Heuristic | Value | Source | Status |
|---|---|---|---|
| Other side gets easier after the harder side boils | 2–10x | [19-marketplace-tactics-for-overcoming-the-chicken-or-egg-problem, JC pre-2019] | stable |
| Outdoorsy demand after winning RV owners | 5x faster and cheaper | [19-marketplace-tactics-for-overcoming-the-chicken-or-egg-problem, JC pre-2019] | dated pre-2019 |
| ASP bands | Low $10–99, Medium $100–600, High $600+ | [the-nfx-marketplace-scorecard, JC pre-2019] | stable |
| ASP sanity check | Units needed for $100M revenue | [the-nfx-marketplace-scorecard, JC pre-2019] | stable |
| Fragmentation target | Many hundreds+ suppliers, many thousands+ buyers, no dominant player | [the-nfx-marketplace-scorecard, JC pre-2019] | stable |
| Workable rake range | 1.4% to 70% | [the-nfx-marketplace-scorecard, JC pre-2019] | stable |
| Market-expanding marketplace grows own TAM | 2–4x | [the-nfx-marketplace-scorecard, JC pre-2019] | stable |
| OpenTable time to open supply to demand | 7 years | [the-nfx-marketplace-scorecard, JC pre-2019] | dated pre-2019 |
| Marketplace timeline | ~4 years before traction; liftoff years 7–8 | [disruptive-marketplaces, JC 2021, guest: Scott Duke Kominers] | stable |
| B2B marketplace build time | 5–8 years | [24-ways-b2b-marketplace, JC 2021] | stable |
| White-hot center capture before expanding | 85%+ of best nodes' volume | [24-ways-b2b-marketplace, JC 2021] | stable |
| Founder time talking to users (B2B phases) | up to 50% | [24-ways-b2b-marketplace, JC 2021] | stable |
| Split rake | 15–25% on sourced deals; ~1–2% on supplier-brought deals | [founder-room-jack-shannon-recess, JC pre-2019] | stable |
| SaaS price floor for commitment | $10 / $50 / $250 per month | [founder-room-jack-shannon-recess, JC pre-2019] | dated pre-2019 |
| Declining-rake defense | 50% on first transaction, then lower | [the-nfx-marketplace-scorecard, JC pre-2019] | dated pre-2019 |
| EGM enterprise size; Candex payment cap | 2,000+ employees; under $150K | [enterprise-gateway-marketplaces, JC 2021] | dated 2021 |
| Rideshare asymptote | ~3–4 min pickup; 10,000 drivers not much better than 1,000 | [lyft-uber-battle-ridesharing-dominance, PF pre-2019] | dated pre-2019 |
| Cut pickup from 4 to 2 min | More than double drivers | [the-network-effects-map-nfx-case-study-uber, JC pre-2019] | stable |
| Lyft US share via brand and culture | 25% to 39% in ~2 years | [lyft-uber-battle-ridesharing-dominance, PF pre-2019] | dated pre-2019 |
| Local replication gate | #1 or #2 on constrained side | [marketplace-expansion-framework, PF 2021] | stable |
| Uber hometown use | ~90% | [marketplace-expansion-framework, PF 2021] | dated 2021 |
| Amazon third-party share of transactions | 50% (took ~20 years) | [the-four-types-of-defensibility, JC 2021, guest: Scott Cook] | dated 2021 |
| Poshmark brake when ops broke | Marketing cut 80–90% | [iconic-marketplace-poshmark-story, JC pre-2019, guest: Manish Chandra] | dated pre-2019 |
| Thumbtack: word of mouth share of category GMV | 90–95%+ | [billion-dollar-marketplace-thumbtack, PF 2019, guest: Marco Zappacosta] | dated 2019 |
| Zillow iBuying exposure | ~5,000 homes/quarter; 1% valuation error loses thousands per home | [new-operating-manual-fintech-enabled-marketplaces, PF 2022] | dated 2022 |
| Team-based supply example | 20 engineers rebuilt a client's software in 45 days | [new-marketplaces-where-others-see-crowds-ateam, NFX 2022] | dated 2022 |
| Network effects share of tech value created | ~70% | [reid-hoffman-network-effects-interview-james-currier, JC pre-2019] | dated pre-2019 |

## Traps

| Trap | Sign | Fix | Source |
|---|---|---|---|
| Subsidizing the wrong non-participants | Discount-driven demand churns when prices normalize | Find the side whose non-participants have structural reasons to join; build for them | [disruptive-marketplaces, JC 2021, guest: Scott Duke Kominers] |
| Recruiting supply when the block is demand trust or search cost | Supply grows, conversion does not | Diagnose the value-loss source first | [disruptive-marketplaces, JC 2021, guest: Scott Duke Kominers] |
| Splitting into supply and demand teams early | Two half-staffed growth teams | Put everyone on the harder side | [24-ways-b2b-marketplace, JC 2021] |
| Attacking the incumbent center first | Sales cycles stall with the biggest players | Start on the outskirts with marginal nodes | [24-ways-b2b-marketplace, JC 2021] |
| Entering a consolidated market | A few players control most volume | Favor fragmentation on both sides | [the-nfx-marketplace-scorecard, JC pre-2019] |
| Not owning payments | Transactions close off-platform | Put up the payment wall early, even at zero rake | [the-nfx-marketplace-scorecard, JC pre-2019] |
| Ignoring disintermediation in trust-heavy repeat services | Repeat bookings vanish after the first match | Mask contacts, declining rake, on-platform-only value | [the-nfx-marketplace-scorecard, JC pre-2019] |
| Giving the SaaS tool away fully free | Signups without daily usage | Charge a small fee so users commit | [founder-room-jack-shannon-recess, JC pre-2019] |
| Overfitting another marketplace's playbook | "Uber for X" one-click flow on a nuanced service | Re-derive from constraint and reach axes | [marketplace-expansion-framework, PF 2021] |
| Expanding a local marketplace too early | Fill rate drops in the home market | Lead on the constrained side, then replicate fast | [marketplace-expansion-framework, PF 2021] |
| Building end-to-end before nailing matching | Scheduling and payments shipped; match rate flat | Obsess over matching first | [billion-dollar-marketplace-thumbtack, PF 2019, guest: Marco Zappacosta] |
| Going transactional for your own sake | Commission model chosen for GMV optics | Ask whose problem it solves | [billion-dollar-marketplace-thumbtack, PF 2019, guest: Marco Zappacosta] |
| Growing faster than the system | Shipping, payment, or unit-economics failures | Brake, fix infrastructure, re-accelerate | [iconic-marketplace-poshmark-story, JC pre-2019, guest: Manish Chandra] |
| Selling to buyers far from the transaction | Franchisor-level deals cancel in a downturn | Sell to those closest to the transaction | [the-nfx-of-trulia-building-a-3-5-billion-marketplace, PF pre-2019] |
| Relying on commoditized, multi-tenanted supply | Same listings on every rival | Stack protocol, data, and market-network effects | [the-nfx-of-trulia-building-a-3-5-billion-marketplace, PF pre-2019] |
| Asset-heavy fintech line without finance DNA | Ramp before cohorts mature; near-zero margin | Partner instead; watch late-cohort losses | [new-operating-manual-fintech-enabled-marketplaces, PF 2022] |
| Adding an ad side too early (media) | Content traffic decays before ads sell | Publish where all 3 sides exist, or use subscription | [media-marketplaces, JC 2020] |
| "Fresh produce" content treadmill | Viral spikes, no retention | Open UGC templates; direct network effects among creators | [media-marketplaces, JC 2020] |
| Optimizing short-term metrics over match quality | Conversion up, retention down | Track long-term retention metrics | [billion-dollar-marketplace-thumbtack, PF 2019, guest: Marco Zappacosta] |
| AI workflow that is easy to copy | Rivals ship the same tool in weeks | Sell a complete outcome, or monetize up or downstream | [ai-first-marketplace, PF 2023] |
| Faking marketplace activity | Bots or personas posing as users | Aggregate real data; apply the WSJ test | [19-marketplace-tactics-for-overcoming-the-chicken-or-egg-problem, JC pre-2019] |
| Exclusivity as the growth engine | Waitlist hype, no liquidity | Use exclusivity only as bootstrap framing | [19-marketplace-tactics-for-overcoming-the-chicken-or-egg-problem, JC pre-2019] |
| Assuming two-sided means network effect | Both sides multi-home freely | Check single- vs multi-homing and the value curve | [the-four-types-of-defensibility, JC 2021, guest: Scott Cook] |
| Seeing only crowds | "Upwork and Fiverr already do this" ends the analysis | Look for unserved supply, a locked demand mindset, or an asymptote | [new-marketplaces-where-others-see-crowds-ateam, NFX 2022] |
| Price-only supply differentiation | Supply competes on the same low-lift tasks by charging less | Redefine the unit of supply so each new member adds value | [new-marketplaces-where-others-see-crowds-ateam, NFX 2022] |
| Spending on commodity tech others will offer | Capital into rideshare-style autonomy | Invest in the customer relationship and stronger network effects | [lyft-uber-battle-ridesharing-dominance, PF pre-2019] |

## Tensions

**Own the transaction vs remove the key friction.** Push toward transactional, managed, and fintech-enabled models [fintech-enabled-marketplaces, PF pre-2019; 24-ways-b2b-marketplace, JC 2021] vs remove the key friction and keep a contact-based model; managed verticals with contracted labor "have not been seen to work" [billion-dollar-marketplace-thumbtack, PF 2019, guest: Marco Zappacosta]. When each applies: own the transaction when money or financing is the friction (rideshare, real estate, B2B). Keep it light when finding and trusting the right pro is the friction (local services).

**Vertical vs horizontal.** Vertical focus is key, and verticals pick off monetizable Craigslist categories [labor-marketplaces, PF 2020] vs horizontal scale gives better liquidity, with no evidence that vertical-first-then-expand works [billion-dollar-marketplace-thumbtack, PF 2019, guest: Marco Zappacosta]. When each applies: go vertical where complexity, compliance, or attributable skills create value; go horizontal where liquidity across categories is the product.

**Free vs paid SaaS tool.** Free or nearly free SaaS, monetized on transactions [24-ways-b2b-marketplace, JC 2021] vs a fully free tool goes unused, so charge $10–250/month [founder-room-jack-shannon-recess, JC pre-2019]. When each applies: free works as a supply hook tied to an existing destination (Thumbtack and Craigslist). A small price works when the tool must become daily workflow.

**Payment ownership.** Always own the payment flow [the-nfx-marketplace-scorecard, JC pre-2019] vs payment is not the first concern for local services, though it is key for rideshare [billion-dollar-marketplace-thumbtack, PF 2019, guest: Marco Zappacosta]. When each applies: decide by category and by whether payment is part of the customer's pain.

**Which side to focus on.** Pick the harder side [19-marketplace-tactics-for-overcoming-the-chicken-or-egg-problem, JC pre-2019] vs the constraint shifts by segment, geography, and time [marketplace-expansion-framework, PF 2021] vs job tenure decides the side [labor-marketplaces, PF 2020] vs follow the non-participants [disruptive-marketplaces, JC 2021, guest: Scott Duke Kominers]. When each applies: use harder side at cold start; re-run the constraint test at each new segment or geography; use tenure for labor.

**Frequency vs non-participants.** Score high frequency and power users [the-nfx-marketplace-scorecard, JC pre-2019] vs power-user focus is the efficiency play; disruption comes from non-participants [disruptive-marketplaces, JC 2021, guest: Scott Duke Kominers]. When each applies: frequency for retention economics; non-participants for market expansion and the theory of change.

**Speed vs brakes.** Network-effect businesses cannot grow slowly [reid-hoffman-network-effects-interview-james-currier, JC pre-2019, guest: Reid Hoffman]; global marketplaces must blitzscale [marketplace-expansion-framework, PF 2021] vs cut marketing 80–90% when ops break [iconic-marketplace-poshmark-story, JC pre-2019, guest: Manish Chandra]. When each applies: blitzscale global network effects once the system holds; brake when ops or unit economics fail; hold local networks until #1 or #2.

**Exclusivity.** Exclusive access "almost never works" [19-marketplace-tactics-for-overcoming-the-chicken-or-egg-problem, JC pre-2019] vs a limited "Pioneers Club" justifies trial pricing [24-ways-b2b-marketplace, JC 2021] and status bootstraps a community [rise-of-reality-entrepreneurs, JC 2021]. When each applies: use exclusivity as a bootstrap and framing device, never as the growth engine.

**Number of sides.** More sides make media networks less durable [media-marketplaces, JC 2020] vs N-sided market networks are among the most defensible [10-years-about-market-networks, JC pre-2019]. When each applies: an extra side that steals from the core exchange (advertisers) weakens it; sides that collaborate on one project inside SaaS strengthen it.

**Fintech: build vs partner.** "The money is in the money"; move up the ladder [fintech-enabled-marketplaces, PF pre-2019] vs after Zillow Offers, partner unless you have finance DNA, and do not overstate cross-sell [new-operating-manual-fintech-enabled-marketplaces, PF 2022]. When each applies: build when the fintech service is core to unlocking supply and you can underwrite risk; partner otherwise.

**Multi-tenanting severity.** The bigger network wins despite multi-tenanting [network-effects-bible, JC pre-2019] vs if participants play the field there is no durable advantage [the-four-types-of-defensibility, JC 2021, guest: Scott Cook]. When each applies: Cook's view holds for asymptotic markets such as rideshare; the bible's view holds where value keeps rising with scale.

**Fixing an asymptote.** Add adjacent features with stronger network effects [lyft-uber-battle-ridesharing-dominance, PF pre-2019] vs redefine the unit of supply so members form dense subnetworks [new-marketplaces-where-others-see-crowds-ateam, NFX 2022]. When each applies: add features when supply is homogeneous (drivers); redefine the unit when supply is heterogeneous and can combine (knowledge workers into teams).

**Incumbent vulnerability to platform shifts.** Startups build liquidity faster than incumbents adapt [demand-shocks, PF 2021] vs incumbents are far more aware in the AI shift than in mobile [ai-first-marketplace, PF 2023]. When each applies: attack head-on during a demand shock with new supply; in AI, go orthogonal and niche.
