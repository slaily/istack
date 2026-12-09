# Defensibility and Network Effects

Mode `moat` loads this file to answer "What's our defensibility?" and "Do we have network effects?"

For the marketplace scorecard and cold-start tactics, load `marketplaces.md`.
For "an incumbent or Big Tech will copy us", run the incumbent threat check in `direction.md`.

## Contents

- [Frameworks](#frameworks)
- [Diagnostic questions](#diagnostic-questions)
- [Numbers and heuristics](#numbers-and-heuristics)
- [Traps](#traps)
- [Tensions](#tensions)

## Frameworks

### Network effect definition and core stance [network-effects-bible, JC pre-2019]

- When to use: open every `moat` session with this test before you name any type.
- Definition: a network effect exists when each new user makes the product more valuable to every other user [defensibility-most-value-for-founders, JC pre-2019].
- Network effects are the #1 defensibility of the digital age. Older moats (raw materials, geography, tariffs, patents) "melted away" in software [defensibility-most-value-for-founders, JC pre-2019].
- A network effect is a business-model property, not a technology lead. Tech leads have a short half-life [network-effects-manual, JC 2021].
- Network effects are not all equal. The stronger network effect wins (Facebook over MySpace) [real-identity, JC pre-2019].
- Design network effects in from day one: let customer 2 add value to customer 1 [durability-formula-will-determine-your-startups-future-value, JC 2022].
- Avoid single-player-only businesses. They grow linearly. You can add multiplayer later (Amazon added reviews and a marketplace) [network-effects-bible, JC pre-2019].
- How to apply: ask "Does each new user make the product more valuable to existing users, or only bigger?" If only bigger, it is not a network effect.

### The Network Effects Map: 16 types in 5 categories [network-effects-manual, JC 2021]

- When to use: classify every network effect the founder has or could add, then rank them.
- Order: the bible lists the 16 "in order of strength", numbered below. Types 14 to 16 (Expertise, Tribal, Hub-and-Spoke) were appended as discovered, not ranked [network-effects-bible, JC pre-2019]. The hub essay places Hub-and-Spoke near the core, among Direct types [16th-network-effect-hub-and-spoke, JC 2022].
- The map puts the strongest and simplest types at the center.

Direct

1. Physical: physical nodes and links (phone lines, roads, cables, utilities). Most defensible, because it also brings scale and embedding. Tends toward monopoly (Comcast, Verizon lead despite low satisfaction).
2. Protocol: a declared standard all nodes plug into (Ethernet, TCP/IP, Bitcoin). Very hard to replace. The creator rarely captures most value unless it controls tokens, addressing, identity, or naming.
3. Personal Utility: tied to real identity and essential to daily life, usually private communication (iMessage, WhatsApp). Dense subgroups; opting out is costly.
4. Personal: identity and reputation tied to the product, for public communication (Facebook, LinkedIn). "Private need-to-have vs public nice-to-have" separates 3 from 4.
5. Market Network: personal-network identity plus marketplace transactions, usually with SaaS workflow (HoneyBook, Houzz, AngelList).
6. Hub-and-Spoke (#16, 2022): nodes submit content to a Hub, which pushes a chosen few to all nodes (TikTok, early Medium, Craigslist 1995).

2-Sided (academic "indirect"; NFX says that label misleads)

7. Marketplace: buyers and sellers (eBay). The network gives most of the value. Weakness: multi-tenanting.
8. Platform: suppliers build products that exist only on the platform (Windows, iOS, Xbox). Multi-tenanting costs more (two phones, two consoles).
9. Asymptotic Marketplace: supply adds value fast, then hits diminishing returns (Uber and Lyft near a 4-minute wait). Heavily multi-tenanted.

Data

10. Data: usage produces data that makes the product more valuable (Waze strong; Yelp asymptotic; Netflix marginal). If usage does not produce the data, it is a scale effect (Experian).

Tech Performance

11. Tech Performance: the technology works better as nodes join (BitTorrent, Skype, Tile). It is not this type when revenue or data funds better R&D.

Social ("usually the hardest to deploy for long-term defensibility")

12. Language: name the category and be #1 (Miller "lite beer"), or become a verb (Google, Xerox). Weaker: the #1 eventually loses its crown.
13. Belief: a belief gains value as more people hold it (gold, Bitcoin, religion). Fragile in small amounts, stone-hard once layered.
14. Bandwagon: social pressure and fear of missing out (Slack, Apple launches). Typical early; move on to other types before early adopters leave.
15. Expertise (#14, 2020): professionals learn a tool, employers hire for it (Excel, Salesforce, Figma, AutoCAD).
16. Tribal (#15, 2020): identity formed around a tribe; members intentionally add value and defend it (Apple, Harley, alumni).

- How to apply: list every type the founder has at the core and every type bolted on. Rank them by the order above. Name the next layer to add.

### Density and engagement over size [real-identity, JC pre-2019]

- When to use: the founder cites user count as proof of a network effect.
- Network effects come from overall usage, not headcount. A dense, active network beats a larger, less active one "every time" [network-effects-bible, JC pre-2019].
- Strength depends on four factors: type, size, density, and engagement.
- Density = links / nodes. Some nodes are worth up to 1,000x others [network-effects-bible, JC pre-2019].
- Real or persistent identity beats anonymity. Launch in a safe niche where real identity is natural (Facebook spent 18 months in college).
- How to apply: ask for the white-hot center (the densest, most active cluster). Ask whether high-centrality users are active or leaving.

### False positives and the multi-tenanting / value-curve check [network-effects-manual, JC 2021]

- When to use: the founder claims a network effect. Test it before you accept it.
- Five false positives:
  1. Viral is not a network effect. Virality is acquisition; network effects are retention and defensibility [viral-effects-vs-network-effects, JC 2020].
  2. Scale is not a network effect. Scale lowers unit cost; it is linear and asymptotes quickly [network-effects-bible, JC pre-2019].
  3. Data embedding is not a network effect. Holding customer data makes you hard to remove, but other users gain nothing [truth-about-data-network-effects, JC 2020].
  4. Two-sided is not automatically a network effect. If both sides multi-home freely, there is no durable advantage [the-four-types-of-defensibility, JC 2021, guest: Scott Cook].
  5. A tech lead is not a Tech Performance network effect. Better R&D funded by revenue does not count [network-effects-manual, JC 2021].
- "Platform business model" is an unhelpful term [network-effects-bible, JC pre-2019].
- Multi-tenanting check: per side, do participants single-home or "play the field"? What does a second network cost them?
- Value-curve check: does value rise linearly, rise late (OpenTable took 7 years of supply), or asymptote early (Uber at about 4 minutes)?
- Asymptote test: could a competitor match your service with half your supply? [the-network-effects-map-nfx-case-study-uber, JC pre-2019]
- How to apply: score each claimed network effect pass or fail against the five false positives. Then plot the value curve and rate multi-tenanting per side.

### The four (later five) defensibilities [defensibility-most-value-for-founders, JC pre-2019]

- When to use: the founder has no network effect, or needs layers beyond it.
1. Network effects: the strongest.
2. Scale: unit cost falls with volume, then better supplier terms and lower prices (Amazon). Linear, asymptotes quickly.
3. Brand: psychological switching costs and default-to-familiar behavior. Even negative awareness helps, within limits [network-effects-bible, JC pre-2019].
4. Embedding: integrated into customer operations so it cannot be ripped out (Workday, Oracle, SAP). Mostly B2B, usually with a direct sales force.
5. IP (added 2022): weak in software, real in bio and techbio [durability-formula-will-determine-your-startups-future-value, JC 2022].
- Durability = Network Effects + Scale + Brand + Embedding + IP. This is a mental model, not math [durability-formula-will-determine-your-startups-future-value, JC 2022].
- How to apply: rate each of the five as none, emerging, or strong. Name the strongest and the next one to build.

### Durability questions: 26 grouped by pillar [durability-formula-will-determine-your-startups-future-value, JC 2022]

- When to use: run a full defensibility audit.
- Network effects (Q1–Q9):
  - Q1. Is your product single-player or multiplayer? Can it become a network or marketplace?
  - Q2. Does value increase, decrease, or stay flat as users join?
  - Q3. Do you have a clear way to get the first users?
  - Q4. Where is the white-hot center, and can features and language make others behave like it?
  - Q5. Do two user types join for different reasons and create complementary value for each other?
  - Q6. How often do users take repeat transactions off-platform?
  - Q7. Can participants multi-tenant, and at what cost?
  - Q8. How interchangeable are your nodes?
  - Q9. Does growth cause congestion (from usage) or pollution (from size)?
- Scale (Q10–Q14): Does unit cost fall with volume? Do you get better supplier terms? Can you be lowest-price at equal margin? Can you outspend on marketing? Can you outspend on R&D?
- Brand (Q15–Q19): Are there psychological switching costs? Is there out-group pressure? Is there a perceived premium over an identical offer? Is there social proof? Do randomly selected target-market people know you?
- Embedding (Q20–Q23): Are you integrated into daily operations? What is net revenue retention? Are you the database of record? What is the cross-sell or expansion rate?
- IP (Q24–Q26): Are patents filed or possible? Do prior employers have claims? Are there university or government strings? The notes frame this pillar as "Do you have defensible magic?"; the source of that phrase uses it more widely (next bullet).
- Defensible magic, 41 questions [whats-your-defensible-magic, NFX 2021]: in this source, "defensible magic" means the whole defensibility answer, not IP alone. Q1–Q34 walk the 16-type map, Q35–Q40 the 7 Powers, Q41 reinforcement order. Most duplicate the questions above. Ask only these new ones:
  - Critical mass: does the network on top of the product produce more value than the product itself and than competing products?
  - Asymptote: at what network size do new users stop benefiting existing users?
  - Same-side vs cross-side: does value rise, fall, or stay flat when users join the same side? When users join the other side?
  - Asymmetry: which side is harder to acquire? Within a side, are the highest-value nodes the hardest to get?
  - Chicken-or-egg: what standalone value can one side get before the other side exists?
  - Disintermediation: which tools, reputation, insurance, compliance, or leads keep users transacting on the network?
  - Market network: does it enhance a professional network that already exists offline, for a complex service? Does it present providers as differentiated individuals, not commodities?
  - Platform: does the sales method matter more for growth than it would for a marketplace?
  - Expertise: do switching costs compound with the collective effort the whole industry would need to learn a new standard?
  - Clustering: can users form clusters, so value scales as 2^n (Reed's Law) rather than n (Sarnoff's Law) or n^2 (Metcalfe's Law)?
  - Belief: are there social consequences for not believing in the product?
  - Tribal: is there a believable reason for inclusion, and a period when members worry they won't get in?
  - Bandwagon: at what point does the network get so mainstream that early adopters leave?
  - Retention: is the network growing in usage, or only in size? How often do users return?
- Design stance [whats-your-defensible-magic, NFX 2021]: do not start the company until you have designed in at least one defensibility. Then ask how each new feature adds value to the other users.
- How to apply: rate each pillar strong, partial, or none from the answers. Report the weakest pillar and the cheapest next layer.

### Competitive advantages vs defensibilities [defensibility-most-value-for-founders, JC pre-2019]

- When to use: the founder lists advantages as a moat.
- Competitive advantage gets you to success. Defensibility keeps you there.
- Value from competitive advantage grows linearly with revenue. Value from defensibility grows exponentially.
- The 8 competitive advantages:
  1. Speed (the #1 advantage a startup can give itself).
  2. Capital (can also lead to errors in judgment).
  3. Unique team.
  4. Content.
  5. Buzz.
  6. Relationships.
  7. Silicon Valley location.
  8. Patents.
- How to apply: sort each item the founder names into "advantage" or "defensibility". Push back when all items land in "advantage".

### Reinforcement and the layering roadmap [reinforcement-building-iconic-tech-companies, JC pre-2019]

- When to use: the founder has one defensibility and asks what next.
- Iconic companies do three things: product-market fit, rapid growth, and reinforcement.
- Defensibility(A) × Defensibility(B) = company defensibility. Use the castle, not the moat: castle walls reinforce each other.
- "Reinforcement is the network effect of network effects."
- Rules: start early. When one network effect works, start the next. Reinforcement takes deliberate effort. Do not fall asleep at the wheel.
- Caveat: too many bets at once hurts operational focus [network-effects-bible, JC pre-2019].
- Facebook sequence [network-effects-facebook, JC pre-2019]:
  1. Real-identity Personal network, launched in the college niche.
  2. Bandwagon.
  3. Scale and brand.
  4. Platform (2007).
  5. Embedding via Connect (2008).
  6. Ads marketplace.
  7. Data.
  8. Messenger (Personal Utility).
  9. Marketplace relaunch (2016).
- Facebook retried Groups and Marketplace about 4 times each. Keep retrying the same network-effect bets.
- Uber compensated for a weak asymptotic network effect with brand, scale, embedding, language, and new networks (Freight, Eats) [the-network-effects-map-nfx-case-study-uber, JC pre-2019].
- How to apply: draw the founder's roadmap as a dated sequence of 3 to 5 layers. Put the strongest available network effect first.

### Data network effect: six-element scorecard [truth-about-data-network-effects, JC 2020]

- When to use: the founder says "our data is our moat" or "our model improves with more customers".
- Data is not inherently valuable. Most data network effects are weak.
- Three approaches, strongest first:
  1. Data network effect: your usage makes my product better (Waze).
  2. Data scale: breadth of data, but your usage gives me little (Yelp breadth, Amazon catalog).
  3. Data embedding: holding the customer's data makes you hard to remove. Effective, but not a network effect.
- Six elements of a real data network effect (score yes / partial / no):
  1. Data capture from usage is automatic.
  2. Product value rises automatically as data is added. Manual or periodic mining does not count.
  3. The minimum data threshold before the product is valuable is high.
  4. The value of more data does not asymptote quickly. Real-time data helps.
  5. Data is central to product value, not peripheral (unlike Netflix recommendations).
  6. Customers perceive the data-driven value and choose on it.
- A "data treadmill", where old data loses value, is itself defensive (CoStar, Waze).
- NFX memos name this split explicitly: "This is not a data network effect. It's a scale effect." [introducing-mammoth-biosciences, JC pre-2019]
- How to apply: score the six elements. Where elements fail, call the asset data scale or data embedding, and look for other layers.

### Hub-and-Spoke: six decisions and two traps [16th-network-effect-hub-and-spoke, JC 2022]

- When to use: the product collects content or goods from nodes and redistributes a few winners.
- Mechanism: equal nodes submit to a Hub; the Hub pushes a chosen few to nearly all nodes. To nodes it feels like a lottery. The push is required: Google has the algorithm but no push, so it is not Hub-and-Spoke.
- Six decisions:
  1. What you collect at the Hub.
  2. The selection algorithm: inputs (views, transactions, votes, dwell time, editor picks, or stated randomness) and who decides.
  3. Transparency: from openly random to black box. Sweet spot: "opaque enough to create the illusion of hackability".
  4. Push frequency (Medium pushed once a day).
  5. Push channel: app, email, SMS, WhatsApp.
  6. Recipients: everyone, opt-ins by type, or prior engagers.
- Two traps:
  1. Pushing content that alienates the core audience (Digg collapsed).
  2. Premature segmentation (Medium cut a winner's reach from 100,000 to 1,000). Do not make everyone a winner of a small prize.
- Node motivations: attention, status, cash, sales, early access, premier features, clique membership, real-world perks, equity, discounted fees, voting rights.
- The algorithm is a social contract. It is not "set and forget".
- How to apply: walk the six decisions with the founder. Check both traps against current or planned behavior.

### Tribal network effect: six attributes [15th-network-effect-tribal, JC 2020]

- When to use: the founder relies on community, culture, or identity.
- Six attributes (more of them means a stronger effect):
  1. The tribe is part of identity ("it's who I am").
  2. Members are taught to build the tribe: add value, defend reputation, receive value, grow it.
  3. There is an out-group, rival, or enemy.
  4. Members are perceived as higher status.
  5. Members share hardship.
  6. There is a barrier to entry.
- Size helps up to a point. Density is higher than in other networks.
- Four uses: employees as a tribe; customers as a tribe (Harley, Apple); investors and partners as tribes (one strategic investor alienates its rivals); markets as tribes (winning one tribe lowers CAC).
- How to apply: score the six attributes for customers, employees, and investors.

### Expertise network effect [14th-network-effect-expertise, JC 2020]

- When to use: the product is a professional tool.
- Structure: experts are supply, employers are demand, the tool is the link. It acts like a protocol once it becomes the industry standard.
- Strength scales with tool-specific skill ("groove in"), which also deters multi-tenanting.
- It is "individual embedding that aggregates into a network effect."
- "10x better or easier won't necessarily matter if it's too different from the standard."
- How to apply: against a standard, mirror it to cut switching costs or find complementary uses. In white space, foster labor-market expertise; do not make the tool too easy.

### Network Bonding Theory [network-bonding-theory, JC 2021]

- When to use: design incentives for any node type (employees, investors, creators, early users).
- Your startup is itself a network. Each node is implicitly "paid" to bond to your network over alternatives.
- Four value factors for a node:
  1. Time since the network started (later nodes get less and may pay to join).
  2. The promise of the node's existing network (followers, audience, fund size).
  3. Engagement and performance after bonding (a dormant celebrity hurts the network).
  4. The curve you choose (S-curve or "Composite" are recommended starts).
- 15 forms of compensation: product value; cash; equity; discounted fees; premier placement or traffic; status symbols; early access; voting or editing rights; premier features; clique membership; real-world perks; belief in the mission; commitment to relationships; fungible tokens; NFTs.
- Extrinsic-only networks are fragile. "Don't forget the heart."
- How to apply: build a table of node type × four factors × compensation × curve. Require at least one intrinsic form per node type.

### Viral effects are not network effects [viral-effects-vs-network-effects, JC 2020]

- When to use: the founder's growth story is invites or sharing.
- Virality brings new users for free. Network effects keep users. Either can exist without the other.
- Virality runs on language and emotional payload. Network effects run on utility math: "What do I give for what I get?"
- Network effects never go out of style. Virality has seasons; its 2000–2012 golden age is over.
- NFX counts ten viral playbooks. The notes name six: novelty/entertainment, instrumented, blind instrumented, incentivized, link-planting, celebrity (usually fails). The source names only these six; it never published the other four.
- How to apply: separate the acquisition plan from the defensibility plan. If forced to choose, choose network effects.

### AI-era motte and bailey [ai-defensibility, PF 2025]

- When to use: AI startups, or any founder asking when to build defensibility.
- Defensibility is sequential. Early startups have almost none.
- Bailey (fast, can be abandoned): distribution, rapid scaling, brand momentum.
- Motte (fortified): network effects, deep workflow embedding, systematic lock-in.
- Switch trigger: traction, early PMF, or copycats. Series A to B/C is where network effects matter.
- Google sequence: data and algorithm → distribution (AdWords) → network effects (auction, SEO ecosystem) → embedding (Gmail, Maps, Android, Chrome).
- Counterexample: Groupon mistook virality for a network effect.
- Six AI-era defensibilities: network effects (including memory-based personal utility); data moats "to some extent"; distribution; brand; scale (compute and data); embedding.
- Three network-effect tests:
  1. Switching Cost: "What happens if I stop?" Strong answer: the team loses months of context.
  2. Collaborative Value: "Is it better when others use it?"
  3. Hub-and-Spoke: "Do users interact through the product?"
- AI-native network effects: collaborative context and memory as a Personal Utility network (Cursor); AI-native Hub-and-Spoke (Character.ai); next, AI-agent networks (cross-agent protocols, shared action libraries such as MCP and templates).
- Brand moved from weak to "paramount" in AI, because products look alike and buyers fear hallucination.
- Data is rarely a lasting moat. It lasts longer when hyperlocal, proprietary, or real-time [generative-ai-tech-5-layers, JC 2022].
- Pricing innovation, including outcome pricing, is an attack weapon, not a moat. Pricing power comes from defensibility [ai-pricing-innovation, PF 2025].
- How to apply: list the founder's bailey assets, plan the motte, and set the switch trigger. Score the three tests as weak or strong.

### 7 Powers and the non-network-effect counterpoint [seven-powers, JC 2021, guest: Hamilton Helmer]

- When to use: the business has no plausible network effect (infrastructure, API, deep tech), or you red-team a network-effect claim.
1. Network economies: value rises with users. Often PMF, not power, when competitors can share it (Uber and Lyft).
2. Cornered resource: preferential access to a valuable asset (Pixar's early directors).
3. Scale economies: unit cost falls with volume (Netflix exclusive content).
4. Switching costs: lock-in (SAP).
5. Counter-positioning: a superior model the incumbent will not copy because it hurts its core business (Netflix vs HBO, Tesla vs dealers, Twilio pay-per-use vs seat sellers).
6. Brand: durable attribution of higher value to an identical offering (Hermès). Not paid awareness.
7. Process power: embedded organizational know-how (Toyota). Rare; operational excellence is usually copyable.
- Performance is a trailing indicator. Power is a leading one.
- Twilio had no network effects and pushed back on VCs who demanded them [seven-powers, JC 2021, guest: Jeff Lawson].
- Multi-homing undermines durability; a 2-sided marketplace is "like running two companies at once" [the-four-types-of-defensibility, JC 2021, guest: Scott Cook].
- How to apply: for a non-network-effect business, ask which of powers 2 to 7 it can earn. Check counter-positioning against incumbents first.

### How NFX names network effects in memos [why-nfx-invested-rec, JC 2024]

- When to use: the founder must state their moat to investors.
- NFX memos name and count each type with its mechanism. Rec cites three (direct, 2-sided marketplace, direct among towns). Mammoth cites four defensibilities (IP, platform, real-time data, data scale) [introducing-mammoth-biosciences, JC pre-2019].
- Early network effects are accepted as a roadmap. Thinking about them early is itself the signal.
- SaaS-to-network via embedding is a recurring pattern: embed in the rails, then add marketplace effects [why-nfx-invested-in-cherry, JC 2022].
- How to apply: make the founder write each effect as "type: the more X, the more valuable for Y", and mark it live or roadmap.

## Diagnostic questions

Existence

1. Does each new user make the product more valuable to existing users, or only bigger?
2. Is the product single-player or multiplayer today? What would make it multiplayer?
3. Which of the 16 types sit at your core, and which are bolted on?
4. Is this really a network effect, or is it virality, scale, data embedding, or a tech lead?
5. What is the standalone value vs the network value of your product?

Strength and vulnerability

6. Can each side multi-tenant? What does a second network cost them?
7. Does your value curve rise linearly, rise late, or asymptote early? Where is the inflection?
8. Could a competitor match your service with half your supply?
9. How often do users take repeat transactions off-platform?
10. Does growth cause congestion or pollution?
11. Where is your white-hot center, and how active are your highest-value nodes?
12. Is identity real, persistent-pseudonymous, or anonymous?

Data

13. Is data capture automatic, and does value rise automatically with new data?
14. At how many data points does value asymptote?
15. Could a rival pitch similar accuracy with a tenth of your data?
16. Is the data hyperlocal, proprietary, or real-time, or can competitors find similar data?

Layering

17. Which items on your list are competitive advantages, and which are defensibilities?
18. Which of scale, brand, embedding, and IP can you layer next, and in what order?
19. What is your bailey now, what is your motte, and what signal triggers the switch?
20. What happens if a user stops? Is it better when teammates use it? Do users interact through it?
21. How does memory or context build up per customer or team?

Nodes and community

22. What does each node type get for bonding, and what intrinsic glue holds it?
23. How many of the six tribal attributes do your customers show?
24. Could a Hub plus a push kick-start or strengthen the network?
25. Are you up against an expertise standard, or in white space?

Non-network-effect paths

26. Which side or node type is hardest to acquire, and what keeps it transacting on the network?
27. Can users form clusters (groups, channels, teams) inside the network?
28. How does each feature on the roadmap add value to other users, not only to the user who uses it?
29. If no network effect fits, which of the 7 Powers can you earn? Can you counter-position against an incumbent's model?

## Numbers and heuristics

| Heuristic | Value | Source | Status |
|---|---|---|---|
| Share of tech value from network-effect companies since 1994 | About 70% (68% excl. Microsoft); 35% of 336 $1B+ companies | [70-percent-value-network-effects, JC pre-2019] | dated 2017 |
| Same metric when the study began | 62% | [70-percent-value-network-effects, JC pre-2019] | dated 2015 |
| Non-network-effect $1B companies typically top out at | $1–2B | [70-percent-value-network-effects, JC pre-2019] | dated 2017 |
| Business plans NFX saw with network effects (pre-founding) | 20% | [70-percent-value-network-effects, JC pre-2019] | dated pre-2019 |
| Returns of 100x–500x come from | Long-term defensibility | [defensibility-most-value-for-founders, JC pre-2019] | stable |
| Value growth: advantage vs defensibility | Linear vs exponential | [defensibility-most-value-for-founders, JC pre-2019] | stable |
| Node value asymmetry | Up to 1,000x | [network-effects-bible, JC pre-2019] | stable |
| Uber asymptote | About a 4-minute wait; more than double drivers to reach 2 minutes | [the-network-effects-map-nfx-case-study-uber, JC pre-2019] | dated 2018 |
| Data asymptote | Hundreds to thousands of points often give 90% of value | [truth-about-data-network-effects, JC 2020] | stable |
| Data-driven improvement that fails to move the needle | 20%, even 40% better (Tickle) | [truth-about-data-network-effects, JC 2020] | stable |
| AI model edge that is "slim defensibility" | 5–20% better | [generative-ai-tech-5-layers, JC 2022] | dated 2022 |
| Medium winner reach before vs after segmentation | 100,000 vs about 1,000 readers | [16th-network-effect-hub-and-spoke, JC 2022] | dated 2022 |
| OpenTable supply build before demand came | 7 years | [network-effects-bible, JC pre-2019] | stable |
| Amazon marketplace to reach 50% of units | About 20 years | [the-four-types-of-defensibility, JC 2021, guest: Scott Cook] | stable |
| Facebook network effects at peak | 6 of 13 types plus all 3 other defensibilities | [network-effects-facebook, JC pre-2019] | dated pre-2019 |
| Tries before Groups and Marketplace worked | About 4 each | [network-effects-facebook, JC pre-2019] | stable |
| Series stage where network effects matter in AI | Series A to B/C | [ai-defensibility, PF 2025] | dated 2025 |
| Top-10 market-cap companies that are deeply defensible | All 10 | [whats-your-defensible-magic, NFX 2021] | dated 2021 |
| Network value by structure | n (Sarnoff), n^2 (Metcalfe), 2^n with clusters (Reed) | [whats-your-defensible-magic, NFX 2021] | stable |
| Network-effect type count | 16 (13 → 14 in 2020 → 15 in 2020 → 16 in 2022) | [network-effects-manual, JC 2021] | stable |

## Traps

| Trap | Sign | Fix | Source |
|---|---|---|---|
| Data moat claim | "We'll collect tons of data" | Score the six elements; call it scale or embedding if it fails | [truth-about-data-network-effects, JC 2020] |
| Virality as defensibility | Growth from invites, novelty, or shares (Groupon, QuizUp) | Use virality to reach critical mass, then build a network effect | [viral-effects-vs-network-effects, JC 2020] |
| Two-sided equals network effect | Both sides multi-home freely | Check single-homing per side and the value curve | [the-four-types-of-defensibility, JC 2021, guest: Scott Cook] |
| SaaS learning called a network effect | "Our algorithm gets better with more clients" | Name it embedding; it works but is not a network effect | [network-effects-archives, JC pre-2019, guest: Bill Gurley] |
| Headcount over engagement | Large but inactive user base | Optimize density; start at the white-hot center | [real-identity, JC pre-2019] |
| Anonymous profiles for fast growth | Low-quality, free-riding nodes | Use real or persistent identity in a safe niche | [real-identity, JC pre-2019] |
| Single-player-only SaaS | No user adds value to another | Add reviews, a marketplace, or a professional network | [network-effects-bible, JC pre-2019] |
| Resting on one network effect | No new layer since the first one worked (MySpace, Craigslist) | Reinforce early; retry bets | [reinforcement-building-iconic-tech-companies, JC pre-2019] |
| Too many reinforcement bets | Several half-built layers at once | Sequence them; protect operational focus | [network-effects-bible, JC pre-2019] |
| Hub alienates core users | Pushed content off-mission (Digg) | Protect the core audience and prize size | [16th-network-effect-hub-and-spoke, JC 2022] |
| Premature Hub segmentation | Winners reach tiny audiences (Medium) | Keep the prize big | [16th-network-effect-hub-and-spoke, JC 2022] |
| Extrinsic-only incentives | Nodes bonded by cash or tokens alone | Add mission and relationship glue | [network-bonding-theory, JC 2021] |
| Better tool against an expertise standard | Users must relearn | Mirror the standard or find complementary uses | [14th-network-effect-expertise, JC 2020] |
| White-space pro tool made too easy | No tool-specific skill forms | Foster labor-market expertise | [14th-network-effect-expertise, JC 2020] |
| Brand as foundation | Brand is the only moat (Lotus 1-2-3, AltaVista) | Treat brand as a layer | [the-four-types-of-defensibility, JC 2021, guest: Scott Cook] |
| Operational excellence called power | "We execute better" is the moat | Treat it as the path to power; it is copyable | [seven-powers, JC 2021, guest: Hamilton Helmer] |
| Staying in the bailey | Copycats appear, no motte work started | Switch at PMF or when copied | [ai-defensibility, PF 2025] |
| Pricing as a moat | Outcome pricing cited as defensibility | Use pricing to attack; build a separate moat | [ai-pricing-innovation, PF 2025] |
| Single-player features | New features add value only to the user who uses them | Design each feature to add value to other users | [whats-your-defensible-magic, NFX 2021] |
| Equal-sides acquisition plan | Both sides budgeted alike; high-value nodes not targeted | Name the harder side and its high-value nodes; plan acquisition around them | [whats-your-defensible-magic, NFX 2021] |
| Strategic investor alienates rivals | One insurer invests; the others leave | Map investors as tribes before taking capital | [15th-network-effect-tribal, JC 2020] |

## Tensions

**Do network effects equal power?** NFX says they are the strongest defensibility; without them, rethink strategy [70-percent-value-network-effects, JC pre-2019] vs Helmer says network economies often drive PMF but not power when competitors share them, and Lawson built Twilio without them [seven-powers, JC 2021, guest: Hamilton Helmer]. When each applies: use the NFX view for networks with single-homing and non-asymptotic curves. Use the Helmer view for asymptotic or multi-tenanted markets and for infrastructure businesses.

**Day one vs sequenced.** Build network effects in from day one [durability-formula-will-determine-your-startups-future-value, JC 2022] vs build the bailey first and the motte after traction [ai-defensibility, PF 2025]. When each applies: design for network effects from day one where the product is inherently multiplayer. In AI speed races, sequence them and set a switch trigger.

**Multi-tenanting severity.** The bigger network wins despite multi-tenanting [network-effects-bible, JC pre-2019] vs if participants play the field there is no durable advantage [the-four-types-of-defensibility, JC 2021, guest: Scott Cook]. When each applies: the bible view fits non-asymptotic networks. The Cook view fits asymptotic markets like ride-hailing.

**Value of brand.** Brand is a durable defensibility [network-effects-bible, JC pre-2019] vs brand "does not build much of an advantage anymore" [the-four-types-of-defensibility, JC 2021, guest: Scott Cook] vs brand is "paramount" in AI [ai-defensibility, PF 2025]. When each applies: in AI categories with lookalike products, weight brand higher. Elsewhere, treat it as a layer, not a foundation.

**Data as a moat.** NFX memos still ask "Do you have proprietary data?" [ai-perspective-2023, PF 2023] vs data is "very rarely a truly long-term defensibility" [startups-vs-incumbents-ai, PF 2024]. When each applies: accept data only when it passes the six elements or is hyperlocal, proprietary, or real-time. Otherwise treat it as a wedge.

**Strength ordering.** The bible ranks the 16 "in order of strength" [network-effects-bible, JC pre-2019] vs Hub-and-Spoke belongs among Direct types near the core [16th-network-effect-hub-and-spoke, JC 2022]. When each applies: trust the ranking for types 1 to 13. Judge Expertise, Tribal, and Hub-and-Spoke by the founder's evidence.

**Growth spending.** TikTok and Didi subsidies were "very smart" [16th-network-effect-hub-and-spoke, JC 2022] vs capital "can also lead to errors in judgment" [defensibility-most-value-for-founders, JC pre-2019]. When each applies: spend to reach critical mass in a winner-take-most network. Do not spend to buy a network effect that does not exist.
