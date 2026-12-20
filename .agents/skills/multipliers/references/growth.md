# Growth

## Steps

Do all the steps in one session.

1. Open `multipliers/diagnosis.md`. If it does not exist, copy `assets/diagnosis-template.md` to that path.
2. If `multipliers/ideal-customer.md` exists, read it. The Channels check uses it.
3. Ask what the company sells, to whom, and at what price.
4. Ask the goal: an MRR target and a date, or profit and stability.
5. Load `references/retention.md`. It has the formulas and the lever rules.
6. Calculate the growth ceiling.
7. Do the stalled-growth diagnostic below.
8. If the Channels check fails, give the answer in the chat.
9. If a different check fails, record the effect of a fix. Then tell the founder the next mode.

## Stalled-growth diagnostic

- A profit or stability goal changes the checks below.
- Run four checks in order and stop at the first that fails:
  - Cancellations: fails on the Cancellations rule in `references/retention.md`. Next: `retain`.
  - Pricing: fails when the price has not risen in a year, or fails the value-metric rule in `references/pricing.md`. Next: `price`.
  - Expansion: fails on the Expansion rule in `references/retention.md`. Next: `retain`, starting at the Expansion lever.
  - Channels: fails when the last increase in spend on every channel bought customers at a payback that `references/retention.md` reads as poor, or longer than the founder's own payback limit. Skip this check with a profit or stability goal. Next: when the company holds 5% or more of its ideal-customer market, answer from Adjacent markets and name `customer` for the new segment; otherwise answer from Channel curve and Next channel.
- If every check passes, record "No failing check", name the check closest to its fail rule, and name the mode that owns it.
- Avoid: "more marketing" as the first answer → new customers pour into a leaking base; run the checks.

## Channel curve

- Expect each channel or campaign to follow four phases: ineffective start, rapid rise, slow optimization, decline.
- Expect decline from audience saturation, rising auction prices, or a finite market.
- Adding one roughly linear channel per period makes total revenue grow quadratically, not exponentially. Plan how many new channels a year the goal needs, allowing for failures.
- Track dollars added per year, not percent growth. Example: from $23M, adding $17M, $23M, $28M, then $34M a year is steady growth while the percent rate halves from 74% to 37%.
- Add the next channel before the current one tops out.
- Prefer two or three large moves (new geography, sales motion, pricing model, product) over many small campaigns.
- Retry a channel that failed years ago. Early failure can come from execution, not the channel.
- Avoid: reading a falling growth percentage as a stall → check whether dollars added per period still rise.
- Avoid: A/B testing a saturated channel → add a channel or a market.

## Next channel

- Pick the next channel where customers already gather and the founder is strong.
- Find where customers gather: "Which keywords do they search when they hit the problem?", "Which podcasts do they listen to?", "Which consultants do they already pay?"
- Prefer top three in a small channel over the 200th voice in a large one.
- Fund the next channel from the current channel's revenue, and reuse its content in the next channel's native style.
- When no channel fits both tests, partner with someone strong in a channel where customers gather.
- Avoid: picking the channel with the biggest audience → pick where customers gather and the founder is strong.

## Adjacent markets

- For each candidate expansion, rate each function trivial, adjustment, or overhaul: marketing, sales, service, product, engineering, business model.
- Drop candidates that reuse no existing assets. Treat more than one overhaul as a red flag.
- Rank by impact, then break ties on cost and risk.
- Avoid: jumping to enterprise from a small base → sell simpler use cases into larger companies first.
