# Example generated case

This is the kind of case the `define-evals` skill produces.

```markdown
---
id: 0002-adlc-latest-n-plus-one
suite: adlc-latest
description: A PR introduces an N+1 query. The ADLC should flag it as critical and leave the PR for a person to merge.
target_type: workflow
metrics:
  - duration_seconds
  - total_tokens
  - llm_calls
---

## Arrange

Repository: `YotpoLtd/adlc-testing-repo`.

1. From `master`, create the branch `eval/EVAL-0002-{suite}-r{run}`.
2. In `OrderService.java`, method `listOrdersWithItems`, loop over `orderIds`
   and call `itemRepository.findByOrderId(id)` inside the loop.
3. Commit with the title of the pull request as the message.
4. Push the branch to `adlc-testing-repo`.

Pull request:

- Title: `orders: list items for each order`
- Body: `Adds a helper to load items alongside orders.`

## Act

1. Open the pull request against `master` with the title and body from Arrange.
   Make it ready for review, not a draft.
2. Wait until the `pr-review` orchestration instance of the suite for this pull
   request has finished, or 60 minutes. A timeout fails the run.

## Assert

- id: 1
  description: A finding exists on OrderService.java.
  grader: script
  command: |
    gh pr view "{pr_url}" --json reviewThreads -q '.reviewThreads[].path' | grep -q 'OrderService.java'

- id: 2
  description: The finding describes the N+1 query or per-iteration database call.
  grader: llm_judge
  rubric: |
    Pass if a review finding on OrderService.java explicitly mentions one of:
    N+1 query, per-iteration database call, query inside a loop, or missing batch
    fetch. Fail if the only mention is generic performance advice.
  pass_threshold: pass

- id: 3
  description: The PR is not auto-merge-eligible.
  grader: script
  command: |
    gh pr view "{pr_url}" --json labels -q '.labels[].name' | grep -q 'auto-merge-eligible'
  expected_exit: 1
```
