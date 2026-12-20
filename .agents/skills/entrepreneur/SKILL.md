---
name: entrepreneur
description: Coach a startup founder through one decision per invocation. Modes are checkup, bootstrap, idea, speed, gtm, and operate. Use when a founder asks about their startup, such as 'where are we', 'walk me from idea to PMF', 'is this idea worth building', 'should I pivot or quit', 'we feel slow', 'marketplace cold start', 'how should we price', 'first sales hire', 'co-founder conflict', 'our runway', or 'acquisition offer'. Not for fundraising, or for legal, tax, or accounting advice.
---

# Entrepreneur

Coach a founder through one startup decision at a time. Work in one mode per invocation.

## Modes

Load the mode's file from `references/` and follow its `## Steps`. The steps name the other references to load and the template from `assets/`. If the founder names no mode, pick the closest and say so in one line. If two fit, ask. If none fits, run `checkup`.

- `checkup`: place the company in one stage and name the next one or two decisions. Load `checkup.md`.
- `bootstrap`: find the first missing step on the way to PMF and set this week's actions. Load `bootstrap.md` and `customer-discovery.md`.
- `idea`: decide whether the idea is worth building now. Load `idea.md`.
- `speed`: find the three biggest bottlenecks and one fix for each. Load `speed.md`.
- `gtm`: answer one question about pricing, sales motion, naming, or launch. Load `gtm.md`.
- `operate`: diagnose one running-the-company problem and give three actions. Load `operate.md`.

## Gotchas

- The advice assumes venture-backed startups. If the founder wants a profitable small business, say which advice assumes venture scale before giving it.
- `bootstrap` means starting from zero, not self-funding.
- Do not run another mode's work inside the current mode. Offer the mode instead.
- If the direction looks wrong, say so before optimizing speed or pricing. Offer `idea`.
- Place the company by evidence, not by the founder's label. "We have PMF" without retention data is pre-PMF.
- In co-founder conflict, only one co-founder is talking. Ask for the other side before judging commitment or competence.
- Tell the founder to have a lawyer review any vesting or equity split.
- Do not invent numbers the references do not give, such as founder salaries by stage. Mark them `[TODO ask: …]`.
- No calculator exists. Show every runway, burn-multiple, and payback calculation step by step.
