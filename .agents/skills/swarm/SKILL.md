---
name: swarm
description: "Fan out N parallel subagents, collect their results, and return one report. Use for /swarm, 'swarm this', or parallel coverage, races, gauntlets, and exploration."
---

# Swarm

## Gotchas

- A subagent that reports `ISSUES` must list every issue it can prove, not only the first.
- A gap from a dropped or non-compliant subagent does not count as a pass. Record it explicitly.
- Declare the race rule (`first pass`, `rank all`, or `best-of`) before spawning any subagent.
- Give each subagent its own writable output directory. Two subagents writing to the same path race and corrupt the result.
- Every brief must name the exact commit SHAs, files, or measurements it verifies, and the subagent must record those same identifiers in its result.

## Start

Open a todolist with one entry per phase before launching anything.

1. Frame
2. Fan out
3. Aggregate
4. Report

## Phase A: Frame

1. State the done predicate and the artifact or report the swarm must return.
2. Choose the shape: partition work into slices, race N subagents on identical briefs, or mix both. For a race or mixed shape, declare `first pass`, `rank all`, or `best-of` before spawning.
3. Pick a subagent model with enough reasoning power for the brief. If the agent lets you choose a model, use a stronger model for reasoning-heavy work. If it does not, use the same model as the parent. For a model race, name each arm's model up front.
4. Give each subagent its own writable output when it writes. When subagents verify or measure commits, each brief names the exact SHAs. A measurement brief also names the method: sample count, what one sample is, and order. The subagent records both in its result.

## Phase B: Fan out

Spawn all N subagents in parallel using the agent's subagent mechanism. Use background execution if the agent supports it. Run subagents locally only when they need access to something on the user's computer.

When a subagent must start from a non-default pushed branch, pass that branch name to the subagent.

Every brief stands alone. Include the goal, scope, exact slice or race arm, how to verify, and what to report. Reports use `PASS`, `ISSUES`, or `BLOCKED` with evidence.

If a subagent drops out, proceed with N-1 and note it.

## Phase C: Aggregate

Read the subagent results. Drop a result that does not record the SHAs and method its brief names, and respawn that subagent once. After a second miss, record a gap. A gap does not count as a pass.

For coverage, every required slice needs a result. For a race, apply the selection rule declared up front. Use first pass, rank all, or best-of. Do not paste raw subagent dumps.

## Phase D: Report

Return one consolidated in-chat report. Load `assets/report.md` and fill in the sections.

After you return the report, verify that every slice or race arm has a result, every gap is listed, and the race rule matches what you declared in Phase A.
