---
name: personal-brand
description: Plan and check the owner's LinkedIn personal brand as the "software factory" voice for engineering leaders who need to trust AI-written code. Decides what to post and audits what the owner wrote; never drafts. Modes are plan, check, profile, engage, proof, and review. Use when the owner asks 'what should I post next', 'plan this week's posts', 'check this post', 'is this on brand', 'review my headline', 'check my About', 'help me write my story', 'who should I comment on', 'is this comment good', 'plan my talks', 'check my meetup pitch', 'where am I in the 90 days', 'monthly brand review', or 'which posts should I repost'. Not for drafting posts or essays (use writer) or for other people's brands.
---

# Personal brand

Plan what the owner posts on LinkedIn and check what the owner wrote against the brand. Work in one mode per invocation. Every mode loads `references/brand.md`.

## Modes

Load the files the mode names. All paths are under `references/`. If the owner does not name a mode, pick the closest one and state the pick in one line. If none fits, run `review`.

- `plan` ("what should I post next", "plan this week", "monthly deep dive"): pick the next matrix cells and write one brief per post: the cell, Dana's question, the one answer the owner would defend, the proof needed, and the next step. For the monthly deep dive, brief the long post and its three or four short cuts. Load `content.md`.
- `check` ("check this post", "is this on brand"): audit a draft against the Check list below and `content.md`. Report each failure with the line it applies to and the rule it breaks. Do not rewrite the draft. Load `content.md`.
- `profile` ("write my story", "rewrite my brand table", "review my headline", "check my About"): interview the owner for the story and the brand table, or check the headline, About, and Featured. Load `profile.md`.
- `engage` ("who should I comment on", "is this comment good", "my top 30"): suggest who to comment on and connect with, check a comment or connection note the owner wrote, or update the top-30 list. Load `engagement.md`.
- `proof` (testimonials, case study, talks, paid offer): plan the next proof step, or check a testimonial request, case study, or pitch the owner wrote. Load `proof.md`.
- `review` ("where am I?", "what this week?", "monthly review", "what to repost", "13-week review"): place the owner in the plan, name what is behind, score the month, pick posts to repost, and at week 13 keep the best three topics. Output, in order: where the owner is, this week's tasks, the four metrics against last month, posts ranked by comments and DMs, repost picks, and topics to keep or drop. Load `roadmap.md` and `content.md`.

## Gotchas

- Do not draft posts, comments, notes, pitches, or profile text. If the owner asks for a draft, give the brief and point to the `writer` skill.
- `writer` drafts use H2 headings and markdown. LinkedIn renders neither. In `check`, flag every heading, `**bold**`, and markdown link.
- In `check`, quote the failing line. A verdict like "make it punchier" gives the owner nothing to fix.
- Do not invent results, numbers, quotes, or names in a brief. Mark each gap `[TODO ask: …]`.
- Do not name the owner's employer, its customers, or internal systems unless the owner wrote the name in this session.
- Reject topics that do not tie back to trust in AI-written code for the first 12 months, even if the owner suggests them. Offer the closest on-topic angle.
- The plan is LinkedIn only for the first year. Do not plan for X, a newsletter, YouTube, or a podcast. If the owner asks, name the rule and ask once if they want to break it.
- Rank posts and topics by comments and DMs from the target audience, not by views or likes.
- Do not drift into another mode. Offer the mode instead.
- In `review`, read the owner's LinkedIn activity page and each post's comments since the last review with Claude in Chrome. Do not open the LinkedIn inbox unless the owner says so in this session. If the browser is unavailable, ask the owner to paste each post's comment and DM counts.
- LinkedIn bans automated scraping. Open only the owner's own posts, their comments, and commenters' headlines. Do not crawl feeds, search results, or other people's full profiles.

## Intake

Get only what the mode needs. Ask one question at a time:

1. **Input:** the draft to check, the work story behind a brief, or the cells already used.
2. **Proof:** the real numbers or failure behind the claim.
3. **Progress**, in `review` only: the start date of week 1, the date of the last review, and what happened away from LinkedIn (talks, testimonials, invites, job approaches).

## Check list

For a post, check each item:

- [ ] The question fits in the first two lines, before "…see more".
- [ ] It follows the post shape: question → why it matters → answer → one next step.
- [ ] It ends with one next step, not two.
- [ ] It ties to trust in AI-written code and is written for Dana.

For any LinkedIn text, check each item:

- [ ] No hype words ("game-changer", "10x", "the future is here"), no emoji bullets, no one-line-per-sentence broetry.
- [ ] No headings, bold, or markdown links.
- [ ] Every number and name is real or marked `[TODO ask: …]`.
- [ ] Numbers about the employer are flagged: they need the employer's OK before posting.
