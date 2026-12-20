# Content

Load in `plan` and `check`.

## Post shape

- Every post has four parts in order: Dana's question → why it matters → the owner's answer → one next step.
- The question fits in the first two lines, before "…see more".
- The next step is either "follow for more on building a software factory" or "comment with your case". Pick one.
- Avoid: a post that opens with "I'm excited to share" → open with Dana's question.
- Avoid: a list of tips with no point of view → state the answer the owner would defend.
- Avoid: a post that only reports a success → add what broke first.

## Content matrix

Rows are topics and columns are styles. Each cell is one post.

- Repo readiness
  - Step-by-step: 5 checks before letting an agent touch a repo.
  - Contrarian take: your model isn't the problem; your repo is.
  - My mistake: we pointed agents at our messiest service first.
  - X vs Y: agent-ready repo vs human-ready repo.
- Merge gates
  - Step-by-step: how to set an auto-merge threshold.
  - Contrarian take: human review of every AI PR doesn't scale.
  - My mistake: we trusted the green checkmark too early.
  - X vs Y: blast-radius gate vs code-owner gate.
- Measuring ROI
  - Step-by-step: 4 metrics to show your CTO.
  - Contrarian take: lines of AI code is a vanity metric.
  - My mistake: we reported adoption, not outcomes.
  - X vs Y: cycle time vs throughput.
- Team adoption
  - Step-by-step: rolling out agents team by team.
  - Contrarian take: mandates kill adoption.
  - My mistake: I underestimated the fear of being replaced.
  - X vs Y: early adopters vs skeptics.

- Add a new cell only if it fits one of the four rows.
- Avoid: a "my mistake" post with no concrete failure → ask the owner what broke.

## Plan

1. Ask which cells the owner already used and what happened at work this week.
2. Pick unused cells. In a batch of four, use four different rows and at least three styles.
3. Write one brief per post: the cell, Dana's question, the answer the owner would defend, the proof needed, and the next step.
4. Once a month, plan a deep dive instead: one long post or carousel on one row, plus three or four short cuts. Each cut stands alone and uses the post shape.

- Avoid: two posts from the same row in one week → spread across rows.
- Avoid: short cuts that say "see my carousel" → each one makes its own point.

## Check

Report every failed item with the quoted line.

- [ ] The question fits in the first two lines.
- [ ] The four parts appear in order.
- [ ] It ends with one next step, not two.
- [ ] It ties to trust in AI-written code and is written for Dana.
- [ ] It names a concrete failure, number, or scene from the owner's work.
