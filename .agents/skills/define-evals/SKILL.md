---
name: define-evals
description: Use when asked to define, author, or generate evaluation suites and cases for a skill or ADLC workflow. Produces markdown suite/case files with structured YAML assertions.
---

# Define evals

Author evaluation suites and cases for a target skill or ADLC workflow. The output is a
suite file under `evals/suites/` and one or more case files under `evals/cases/`.

## When to use

- "define evals for `<skill-or-workflow>`"
- "write an eval suite for `<target>`"
- "generate eval cases for `<target>`"
- "turn this workflow into eval cases"

## Gotchas

- `run-evals` does not yet parse structured YAML assertions. The files this skill
  writes are the target format; update `run-evals` before running them in CI.
- Case branch names must match the suite's `branch_regex`. Scope each suite to its
  own regex so parallel runs do not collide.
- Graders may use only these substitution variables: `{pr_url}`, `{branch}`,
  `{run}`, `{suite}`. Do not invent others.
- `{run}` is the run number (e.g. `1`), `{branch}` is the full branch name,
  `{suite}` is the suite `name` from the suite frontmatter, and `{pr_url}` is the
  pull-request URL produced by the Act step.
- LLM judges must be calibrated against human grading before they gate CI.
- Never hint at the planted defect in commit messages, PR titles, or PR bodies.

## Output format

All generated evals use **markdown frontmatter + prose sections**, with assertions
expressed as a structured YAML list under `## Assert`.

Read `references/assertion-schema.md` for the full list of graders, fields, and the
placeholder contract.

Read `assets/example-case.md` for a complete generated case.

### Case frontmatter

```markdown
---
id: 0001-<suite>-<short-name>
suite: <suite-name>
description: <one-line description>
target_type: skill | workflow
metrics:
  - duration_seconds
  - total_tokens
  - llm_calls
---
```

### Suite frontmatter

```markdown
---
name: <suite-name>
description: <one-line description>
target_type: skill | workflow
target_name: <name-of-skill-or-workflow>
branch_regex: ^eval/EVAL-[0-9]{4}-<suite-name>-r[0-9]+$  # workflows only
---
```

## Procedure

1. **Read the request.** Extract the target name and `target_type`. If the user did
   not specify the type, ask with `AskUserQuestion`:
   - `skill` — a single agent skill tested in a scratch repo.
   - `workflow` — an Overcut ADLC orchestration tested end-to-end via pull request.
2. **Read the target docs.** Load at least:
   - The target's `SKILL.md` or workflow definition
   - `.agents/adlc/<TARGET>.md` or equivalent repo-specific rules
   - `AGENTS.md`, `ARCHITECTURE.md`, and `docs/conventions.md` if they exist
   - Any existing evals for the target (`evals/cases/*<target>*.md`,
     `.agents/<target>/evals/evals.json`)
3. **Define success criteria.** For each capability of the target, write one
   specific, measurable criterion. Use the dimensions from the research: task
   fidelity, instruction following, tool selection, argument precision, agent
   handoff, functional correctness, latency, cost, safety.
4. **Generate cases.** For each success criterion produce up to three cases:
   - **Happy path:** a normal input that should succeed cleanly.
   - **Edge case:** ambiguous input, typo, minimal context, conflicting instruction,
     long input, or non-English input.
   - **Critical / adversarial case:** a planted defect, jailbreak attempt, security
     issue, or wrong-tool scenario that the target must handle correctly.
5. **Write Arrange / Act / Assert.**
   - **Arrange:** repo state, branch, files, commits, planted defects. Omit the
     repository line for skill-level evals.
   - **Act:** how to invoke the target. For workflows, include opening a
     ready-for-review PR and the maximum wait time.
   - **Assert:** one falsifiable assertion per check. Prefer automated graders.
     Use `llm_judge` only when no automated check can express the requirement.
     See `references/assertion-schema.md`.
6. **Add metrics.** For workflow cases, include `duration_seconds`, `total_tokens`,
   and `llm_calls`. For skill cases, include `duration_seconds` and `total_tokens`
   only if the runner exposes them; otherwise omit metrics.
7. **Write the files.**
   - `evals/suites/<suite-name>.md`
   - `evals/cases/<id>-<suite-name>-<short-name>.md`
   Use a four-digit zero-padded `id`, starting from the next unused id in the
   suite.
8. **Validate.** Run
   `python .agents/define-evals/scripts/validate-eval.py <case-file>`
   for every generated case and fix any errors before finishing.

## Best practices to enforce

- **No defect hints in PR metadata.** Commit messages, PR titles, and PR bodies
  must never reveal the planted defect.
- **Scoped branches.** Use a unique `branch_regex` per suite so suites can run in
  parallel without matching each other's PRs.
- **Automated grading first.** If you can check it with `jq`, `gh`, `grep`, or a
  file existence test, do that instead of using an LLM judge.
- **Falsifiable assertions.** Every assertion must be gradable as pass or fail with
  evidence. Avoid subjective adjectives without a rubric.
- **Calibrate LLM judges.** If you use `llm_judge`, include a rubric and, when
   possible, run the case once and compare the judge's verdict to a human
   assessment before trusting it in CI.
- **Version names.** For ADLC workflow suites, embed the target version in copy
  names (e.g. `eval-adlc-latest-code-review-v0.7.1`).
- **Reuse existing conventions.** Match the structure, naming, and tone of the
  existing cases in `evals/cases/`.
