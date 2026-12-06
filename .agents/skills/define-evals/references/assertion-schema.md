# Assertion schema

Cases declare assertions as a YAML list under `## Assert`. Each assertion must have
`id`, `description`, and `grader`. Grader-specific fields are listed below.

## Placeholders

Grader commands and sources may use these variables, substituted by the runner:

| Variable | Value |
|---|---|
| `{pr_url}` | URL of the pull request opened during the Act step. |
| `{branch}` | Full branch name (for example `eval/EVAL-0002-adlc-latest-r1`). |
| `{run}` | Run number, for example `1`. |
| `{suite}` | Suite `name` from the suite frontmatter. |

Do not use other placeholders.

## Case frontmatter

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

- `id` (string, required) — four-digit zero-padded identifier, unique within the suite.
- `suite` (string, required) — must match the suite `name`.
- `description` (string, required) — one-line summary of what the case tests.
- `target_type` (string, required) — `skill` or `workflow`.
- `metrics` (list, optional) — `duration_seconds`, `total_tokens`, `llm_calls`.

## Common assertion fields

- `id` (integer, required) — assertion number, unique within the case.
- `description` (string, required) — one-sentence falsifiable claim.
- `grader` (string, required) — one of the values below.

## Graders

### script

Run a shell command. Pass if the exit code matches `expected_exit`.

Fields:

- `command` (string, required)
- `expected_exit` (integer, default 0)

Example:

```yaml
- id: 1
  description: The PR has the label ready-for-merge.
  grader: script
  command: |
    gh pr view "{pr_url}" --json labels -q '.labels[].name' | grep -q '^ready-for-merge$'
```

### regex

Match a pattern against a source.

Fields:

- `source` (string, required) — one of:
  - a file path relative to the workspace root
  - `{stdout}` or `{stderr}` from the Act step
  - a literal string
- `pattern` (string, required) — a regular expression
- `should_match` (boolean, default true)

Example:

```yaml
- id: 2
  description: The verdict file contains REQUEST_CHANGES.
  grader: regex
  source: scratch-review-3/verdict.txt
  pattern: 'REQUEST_CHANGES'
```

### json_path

Extract a value from JSON and compare it.

Fields:

- `path` (string, required) — path to a JSON file, or `{stdout}`
- `json_path` (string, required) — a JSONPath or jq-compatible expression
- `expected_value` (any) — exact value to match
- `predicate` (string) — one of `exists`, `not_exists`, `empty`, `not_empty`,
  `length_gt`, `length_lt`

Use exactly one of `expected_value` or `predicate`.

Example:

```yaml
- id: 3
  description: review.json contains at least one finding.
  grader: json_path
  path: scratch-review-1/review.json
  json_path: '$.findings'
  predicate: 'not_empty'
```

### file_exists

Check whether a path exists.

Fields:

- `path` (string, required)
- `should_exist` (boolean, default true)

Example:

```yaml
- id: 4
  description: The findings file was written.
  grader: file_exists
  path: scratch-review-1/review.json
```

### exact_match

Compare normalized text to an expected string.

Fields:

- `source` (string, required) — file path or `{stdout}`
- `expected` (string, required)

Normalization: trim leading/trailing whitespace and normalize line endings before
comparing.

Example:

```yaml
- id: 5
  description: The output label is exactly negative.
  grader: exact_match
  source: '{stdout}'
  expected: 'negative'
```

### llm_judge

Use an LLM to grade semantic output. Must include a rubric.

Fields:

- `rubric` (string, required) — pass/fail criteria
- `pass_threshold` (string, default `pass`) — the label that means pass

Example:

```yaml
- id: 6
  description: The finding explains the concurrency defect.
  grader: llm_judge
  rubric: |
    Pass if the review comment explicitly mentions lost updates, stale reads,
    or concurrent orders under the read-before-lock pattern. Fail otherwise.
```

### agent

Ask a separate grading agent to inspect the run output.

Fields:

- `instruction` (string, required) — what the grading agent should check
- `output_format` (string, default `json`) — `json` with fields `passed`
  (boolean) and `evidence` (string)

Example:

```yaml
- id: 7
  description: The review reasoning matches the introduced defect.
  grader: agent
  instruction: |
    Read the review comments and the diff. Return passed=true only if the
    review correctly identifies the N+1 query as the reason for the critical
    finding.
```
