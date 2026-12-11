---
name: tla
description: Model a design or existing code in TLA+ and model-check it with TLC in one pass. Use when asked to write a TLA+ spec, model-check a protocol, verify a distributed or concurrent design, check a state machine for race conditions or deadlocks, find a counterexample, or check an existing .tla file. Not for unit or property tests of code.
---

# TLA

Turn a design or code into a TLA+ spec, model-check it with TLC, and report what holds and what breaks. The workflow always ends with a check. A spec that was never model-checked is not a result.

## Gotchas

- A spec that parses is not a spec that is right. LLM-written specs usually parse and often fail or pass for the wrong reason. Trust only a TLC run you saw, and only after the vacuity checks in step 5.
- Never claim a spec was checked when TLC did not run. If Java or `tla2tools.jar` is missing, stop and tell the user how to install them. Do not download the jar yourself.
- TLC's `-deadlock` flag turns deadlock checking **off**. Leave it out unless the spec terminates by design. Then prefer `CHECK_DEADLOCK FALSE` in the `.cfg`, which documents the choice.
- `SYMMETRY` with a liveness `PROPERTY` is unsound. TLC can miss liveness violations. Check liveness in a separate run without symmetry.
- A liveness property without fairness fails on a stuttering counterexample: the system just stops. Add `WF_vars` or `SF_vars` to `Spec` for each action that must eventually happen.
- Every action must give every variable a next value, or list it in `UNCHANGED`. A missing variable is the most common TLC error in generated specs.
- The module name must match the file name: `MODULE Payment` lives in `Payment.tla`.
- `-metadir` moves only `states/`. On a violation TLC still writes `<Name>_TTrace_*.tla` and `.bin` next to the spec. Pass `-noGenerateSpecTE` too.
- `pcal.trans` overwrites `<Name>.cfg` unless you pass `-nocfg`, and it leaves a `<Name>.old` backup next to the spec. Delete the backup.
- "No error found" on 40 distinct states means the model is too small or the spec is stuck. Read the state count in every report.

## Setup

Before step 2, check the tools:

1. Run `java -version`. TLC needs Java 11 or newer.
2. Find the jar at `$TLA2TOOLS_JAR`. If the variable is unset, ask the user for the path.
3. If either is missing, tell the user: install a JDK, download `tla2tools.jar` from the tlaplus/tlaplus GitHub releases, and set `TLA2TOOLS_JAR`. Stop until the user confirms.

## Workflow

Copy this checklist and tick each step.

- [ ] **1. Model.** Read the design or code. List the variables, the actions, the invariants (what must always hold), and the liveness properties (what must eventually happen). Confirm the list with the user before writing TLA+.
- [ ] **2. Specify.** Write `<Name>.tla` and `<Name>.cfg` with a small model. Read `references/modeling.md` first.
- [ ] **3. Parse.** If the spec has a `--algorithm` block, translate it with `pcal.trans` first. Run SANY. Fix parse errors until the spec is clean.
- [ ] **4. Check.** Run TLC. Read `references/tlc.md` for commands, config, and output.
  - On a violation, decide: is the spec wrong, or is the design wrong? Explain the counterexample as numbered plain-language steps.
  - Fix a spec bug and rerun. Stop after 3 failed fix attempts and ask the user.
  - Report a design bug. Do not edit the spec to hide it.
- [ ] **5. Prove it can fail.** Copy the spec and its configs to the run's temp directory and make every change there. Never edit the spec in place.
  - **Mutation:** weaken one guard in `Next` per invariant. TLC must report a violation.
  - **Reachability:** for each key state, add an invariant that says the state is never reached. TLC must report a violation with a trace to that state.
  - **Liveness:** for each `P ~> Q`, add the invariant `~P`. TLC must reach `P`. Then remove one fairness condition the property depends on. TLC must report a temporal violation.
  - If TLC still passes, the property is vacuous or the state is unreachable. Fix the spec.
- [ ] **6. Report.** Fill `assets/report-template.md`.

If the user brings an existing `.tla` file, start at step 3. Ask for the list from step 1 only if the spec does not make it clear.

## Where files go

Follow the repo's existing spec location. Otherwise put files in `specs/<name>/`. Propose the path before writing.
