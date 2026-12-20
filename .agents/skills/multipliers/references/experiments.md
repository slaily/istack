# Experiments

## Steps

1. Write the customer theory that the test must check.
2. If the founder has no result, design the test.
3. If the founder has a result, read the result.
4. Give the answer in the chat. Do not write a file.

## Design

- Write the customer theory first: what the test will teach about positioning, usability, or segment behavior.
- Make the B variant large enough to produce a double-digit change: a different message, value proposition, layout, or audience, not different wording. Small tweaks stall at a local optimum.
- Before launch, write what a positive, neutral, and negative result will mean and what the founder will do next.
- Use equal traffic per variant. `N` is total conversions across both variants; `D` is half the difference between them. A result is significant only if `D² > N` (about 95%); `D² > 2N` is past 99%.
- Set `L` as the smallest relative lift worth shipping: 0.1 means B converts 10% more than A.
- Fix the sample size before launch: total conversions `N ≈ 8(2 + L)² / L²`. A real lift of `L` then passes `D² > N` 4 times in 5. `L` = 0.1 gives about 3,500.
- Divide `N` by the baseline conversion rate to get total visitors.
- Avoid: "let's test button colors" → write the customer theory first; random variants teach nothing.

## Reading results

- Compute `D² > N` from the final counts by hand.
- Example: 31 vs 19 gives N = 50, D = 6, D² = 36: not significant. 62 vs 38 gives N = 100, D = 12, D² = 144: significant.
- At N = 100 the winner must beat the loser by more than 50%.
- Rerun each positive result with a more extreme variant of the same theory. If the effect holds, extend the theory. If it vanishes, it was noise.
- After a negative result, make the variant more extreme or better built. When the more extreme variants also fail, discard the theory.
- Recheck each winner within a year. Short-term lifts fade.
- Avoid: stopping a test early because it looks conclusive → run it to the planned sample.
- Avoid: the testing tool's significance badge → compute `D² > N`.
- Avoid: extending an inconclusive test past its planned sample → stop it and test a bigger change.
