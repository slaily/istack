---
name: multipliers
description: Grow a company that already has repeatable sales with its current budget and team, by finding and working the one lever where a small change moves revenue or profit the most. Modes are diagnose, customer, price, position, retain, and experiment. Use when a founder says 'growth stalled', 'where is our leverage', 'who is our ideal customer', 'who is our ICP', 'should we raise prices', 'what should our pricing strategy be', 'are we premium or cheap', 'why do customers pay us', 'rewrite our positioning', 'our homepage copy is generic', 'what is our churn ceiling', 'why do customers cancel', 'unprofitable customers', 'what is our CAC payback', 'design an A/B test', or 'is this A/B test significant'. Before repeatable sales, use pmf for a B2B first price, first deals, or churn right after the first sales, and use entrepreneur for a consumer first price or idea validation. For fundraising, hiring, and runway at any stage, use entrepreneur.
---

# Multipliers

Find the lever where a small change moves revenue or profit the most, then work it with the founder.

## Modes

- `diagnose` ("growth stalled", "where is our leverage"): `references/growth.md`
- `customer` ("who is our ideal customer"): `references/ideal-customer.md`
- `price` ("should we raise prices", "premium or cheap", "why do customers pay us"): `references/pricing.md`
- `position` ("rewrite our positioning", "our homepage copy is generic"): `references/positioning.md`
- `retain` ("churn ceiling", "why do customers cancel", "unprofitable customers"): `references/retention.md`
- `experiment` ("is this test significant", "design an A/B test"): `references/experiments.md`

## Workflow

1. Select the mode that agrees with the founder's request. If no mode agrees, select `diagnose`.
2. Load the reference file of the mode.
3. Do the Steps in the reference file. Working file paths start in the current working directory, not in this skill folder.
   - If the working file has an `IN PROGRESS — next:` line, continue from the step on that line.
   - If a file that a step reads is missing, ask the founder for a short summary. Write it on the **Upstream** line, and mark it "unvetted" (not checked).
   - Do one item in each exchange. Ask one question at the end of each message.
   - When the founder accepts an item, write it to the working file.
   - Give each item the template prefix and the next number. Do not change a number after you give it.
   - If you merge two items, replace the text of the old item with "(Merged into O2.)".
   - When you refer to an ID, add a short description: "K4 — the owner whose career rides on the site".
   - If the founder keeps an answer without evidence for three exchanges, give one or two other answers with reasons. Then record the founder's decision. Add `Dissent: <your view> — effect: <what changes>`.
4. When a step that writes items is complete, change the status line to the next step. Then stop.
5. After the last step, show the founder each `[VERIFY: …]` item. Then remove the status line.

## Gotchas

- "Churn" can mean logo or MRR, monthly or annual, gross or net, and each gives a different ceiling. Ask which before any formula.
- Founders excuse a known-bad number with an outlier ("Shopify apps churn 7% too"). Compute its effect on the ceiling and show it.
- The agent drifts into writing the founder's observations, strengths, and customer quotes. Offer candidates labeled "draft" and get a pick, edit, or reject for each. "These all look fine" is not a confirmation.
- A simulated interview, an AI-written testimonial, or an invented quote or number is not evidence. Mark every unconfirmed fact `[VERIFY: …]`.
- Competitor prices, market sizes, needs-stack occupants, and regulatory triggers in training data are stale. Look them up with live search, or mark them `[VERIFY: …]`.
- Generic claims ("easy to use", "great support") sound like strengths. Negate each one: if no successful company would choose the opposite, sharpen or cut it. It passes when a real rival chooses the opposite ("call for pricing" against "transparent pricing") or it is a measured lead of 4x or more. This is the Opposite test.
- The urge to soften a bad verdict (one keystone, no viable strategy, a ceiling below current MRR) pads the file. Deliver it whole.
