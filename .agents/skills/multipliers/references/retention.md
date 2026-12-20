# Retention

## Steps

1. Open `multipliers/retention.md`. If it does not exist, copy `assets/retention-template.md` to that path.
2. Read `multipliers/ideal-customer.md`. If `multipliers/diagnosis.md` exists, read it too.
3. **Numbers:** Ask the goal: an MRR target and a date, or profit and stability. Then calculate the growth ceiling, the payback, and the cost of cancellations.
4. **Lever:** Do the levers below in their order.

## Levers

- Work the levers in this order; stop at the first that fails. When `multipliers/diagnosis.md` names Cancellations or Expansion, start at that lever.
- Cancellations: fails when the growth ceiling is below the founder's MRR goal, or gross MRR churn is 6% a month or more. With a profit or stability goal, or no ceiling, judge on the 6%-a-month clause alone.
- Churn by ideal customer: fails when it is not tracked, or the ideal-customer rate is not lower than the rate for other accounts.
- Expansion: fails when NRR is below 100%.
- Unprofitable tail: fails when any account loses money after its cost to serve.
- If every lever passes, record "No failing lever" and name the lever closest to its fail rule.

## Churn terms

- Gross MRR churn `c`: MRR lost to cancellations and downgrades in a month, as a share of MRR at the start of the month.
- Net MRR churn: gross MRR churn minus upgrades.
- Logo churn: the share of customers who cancel in a month.
- Convert an annual rate `a` to monthly: `c = 1 − (1 − a)^(1/12)`. 40% a year is about 4.2% a month.

## Growth ceiling

- Compute `MRR_max = MRR_new / c`, with `MRR_new` as new MRR per month from new customers, upgrades, and reactivations.
- Use gross MRR churn. Net churn near zero breaks the formula.
- Example: $1,000 new MRR a month at 5% gives a $20,000 ceiling. From zero, the company reaches $10k in about 14 months and approaches $20k but never reaches it.
- Halving `c` doubles the ceiling. Cutting `c` by a fifth, 5% → 4%, raises it from $20,000 to $25,000.
- When NRR is 100% or more, record the ceiling as none: upgrades outgrow cancellations.
- Report the ceiling next to current MRR. The ceiling moves first; revenue follows months later.
- More marketing raises the ceiling only in proportion to new MRR.
- Check the SaaS Quick Ratio `(new + upgrade MRR) / (cancelled + downgraded MRR)`: 3–4 early, 1.5–2 at scale; 1 means flat.
- Avoid: forecasting from the current growth rate → forecast from the ceiling, because cancellations grow with the customer base.

## Payback and cost of cancellations

- Compute payback `p = CAC / (ARPA × GPM)`, where ARPA is average MRR per customer and GPM is gross profit margin.
- Include fully loaded sales and marketing salaries, commissions, and founder selling time in CAC. Include payment fees, infrastructure, and support in the cost behind GPM.
- Read payback: 3 months is excellent, under 6 is fine, 6–11 is marginal, 12 or more is poor unless customers are large companies with 5–10 year lifetimes.
- Adjust for customers who cancel before payback: `p / r`, where `r = (1 − logo churn)^p` from the founder's logo churn. Use monthly logo churn and `p` in months. When logo churn is unknown, set `r` directly: 0.95 for enterprise, 0.75 for SMB, 0.50 for very small merchants, marked `[VERIFY: …]`.
- Compute cost of cancellations `COC = p × net MRR churn`: the share of revenue spent each month to stand still.
- Reference points: 3% net MRR churn with 7-month payback is 21%; 1.5% with 18 months is 27%; 5% with 2 months is 10%; 5% with 12 months is 60%, where profitable growth is almost impossible.
- Lower COC three ways: cut churn, cut `p` (lower CAC or raise price), or raise expansion until net churn reaches zero.
- Cut `p` with annual prepay: raise the monthly price about 20%, price annual at 12× the old monthly price, and keep the monthly plan. Example: a $10 product with $80 CAC and 67% GPM has a 12-month payback; on annual, $120 arrives upfront, and its $80 gross profit repays CAC at once.
- When churn comes from outside the product ("project ended"), shorten payback instead of fighting churn.
- Avoid: LTV or "LTV:CAC of 3:1" to justify spend → use payback; LTV inputs shift 2x in a year.
- Avoid: claiming annual plans cut churn → they sort it: committed customers pick annual, likely cancellers stay monthly.

## Cancellations

- Read each cancellation as a gap between what marketing promised and what the product delivered, unless the five whys show a trigger outside the product.
- Ask one open question at cancellation: "What made you decide to cancel?", not "Why did you cancel?". Follow up with a personal email from a named person.
- Drive each stated reason through five whys to the trigger that changed for the customer. Treat "too expensive" as a stated reason: ask what changed since the customer accepted the price.
- Check what the customer did next. "Project ended" followed by a move to a competitor is not the real reason.
- Read support tickets, CRM notes, and staff observations for the account before forming a hypothesis.
- Output one root-cause hypothesis, with the symptom fix and the root fix separated.
- List product-specific warning signs (going dark, abandoned onboarding, switching to monthly), define the happy-path timeline, and write outreach for each off-path signal.
- Avoid: building a requested missing feature → check whether ideal customers asked for it, or only other accounts.

## Churn by ideal customer

- Tag ideal-customer accounts at onboarding with one or two qualifying questions from `multipliers/ideal-customer.md`.
- Report gross MRR churn for ideal-customer accounts and other accounts separately. Drive down the ideal-customer rate.
- Investigate ideal-customer cancellations first. Treat other cancellations as noise.
- Avoid: one blended churn number → a flood of other accounts can hide a healthy ideal-customer rate, or the reverse.

## Expansion

- Give customers more than one honest path to pay more: usage, features, seats, add-ons, premium support. Combine two axes, such as per-seat pricing plus feature tiers.
- Map tiers to how a customer's requirements grow, not to market segments.
- Do the math before a pricing change: losing 20% of customers while raising price 20% leaves `0.8 × 1.2 = 96%` of revenue.
- Make invisible value visible before the next price conversation: in-product reports and recurring summary emails to the product's user and to their boss.
- Name the anchor tier after the buyer's self-identity so they default to it.
- Design referrals as give-and-get: giver and receiver both gain something tied to why they wanted the product.
- Avoid: a cash bounty unrelated to the product → reward with product value.

## Unprofitable tail

- Rank accounts by profit after cost to serve, not by revenue. Count support load, bandwidth, and scope creep as cost.
- Treat a recurring complaint as a sign of about 10 silent customers with the same problem. Trace it to the product or UX defect and propose three fixes: product change, docs, internal support tool.
- For an unprofitable usage pattern, send a transparent message with three choices: change the behavior, move to a partner, or pay cost-based pricing.
- When the fit is wrong, hold a break-up call: offer a refund, a timeline, and migration help. Then find where sales, onboarding, or positioning could have caught the mismatch.
- Avoid: keeping a large account that loses money because of its revenue → show its profit after cost to serve.
- Avoid: raising prices on the whole base to cover heavy users → price the behavior that creates the cost.
