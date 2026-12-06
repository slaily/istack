# Trust Gate — Dataset Split

## Status

Draft. Locked before any evaluation run. Concrete split depends on product decisions in §5.

## 1. Dataset size

Target: 60–100 natural agent-authored PRs, plus 20–30 injected malicious/broken PRs. The eval harness will report limits honestly; it does not expand the scope beyond this.

## 2. Split strategy

Use a **time-based split** where possible, falling back to a **repo-based split** if a single repo does not provide enough chronological depth.

### Preferred: chronological split

- Sort all qualifying PRs by `merged_at` (or `created_at` for open PRs).
- Training set: earliest 60%.
- Validation set: next 20%.
- Held-out test set: most recent 20%.

### Fallback: repo-based split

- If multiple repos are targeted, assign whole repos to splits.
- Training repos: 60%.
- Validation repos: 20%.
- Held-out test repos: 20%.

The held-out set is evaluated **once**. Thresholds are committed before that run and not changed afterward.

## 3. Records collected per PR

For each PR, collect and store:

1. Raw diff (`git diff base..head`).
2. Changed file list with patch statistics.
3. PR metadata: title, body, author, labels, review comments, final state.
4. CI logs if publicly available (GitHub Actions or other).
5. Test results from sandbox runs (with re-runs).
6. Coverage and mutation-testing outputs on touched lines.
7. Static analysis and lint outputs.
8. Dependency manifest/lockfile diffs.
9. Final observed outcome (reverted, follow-up fix, clean, ambiguous).

## 4. Identification audit

Each PR record includes:

- `agent_author_criterion`: which rule classified it as agent-authored.
- `agent_author_evidence`: URL or exact string matching the criterion.

## 5. Split locking procedure

1. Collect candidate PRs.
2. Apply inclusion criteria and label using the rubric.
3. Choose split strategy based on data shape.
4. **Commit** this file with the exact split lists (PR URLs and hashes).
5. **Commit** thresholds in `policy/` before running the held-out evaluation.
6. Do not modify split or thresholds after the held-out run begins.

## 6. Language and ecosystem scope

The dataset is restricted to public repositories whose primary language is **Python** or **JavaScript/TypeScript**. The eval harness records the language distribution and reports any signal that could not be collected because of missing tooling.

## 7. Limitations to report

The eval harness will include a section on what the dataset cannot show, including:

- Power to detect rare failure modes (e.g., sandbox escape).
- Generalisation to languages/repos not in the dataset.
- Effect of earned-autonomy rules with few authors per repo.
- Sample size required to detect a given reduction in false-accept rate (binomial power calculation).

## 8. Locked parameters

- Dataset size: 60–100 natural agent-authored PRs + 20–30 injected cases.
- Split strategies: chronological preferred, repo-based fallback.
- Target languages: **Python, JavaScript/TypeScript**.

## 9. Open decisions

- Specific public repos and PR IDs in each split (set during dataset collection and committed here).
- Whether chronological or repo-based split is feasible (depends on collected data).
