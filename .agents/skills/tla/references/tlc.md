# TLC

Load in step 4, before running TLC.

## Commands

Create one temp directory per run and keep its path. Run from the spec directory.

```bash
JAR="$TLA2TOOLS_JAR"
RUN="$(mktemp -d)"; echo "$RUN"

# Translate PlusCal (only if the spec has a --algorithm block)
java -cp "$JAR" pcal.trans -nocfg Lock.tla && rm -f Lock.old

# Parse
java -cp "$JAR" tla2sany.SANY Lock.tla

# Model-check
java -XX:+UseParallelGC -cp "$JAR" tlc2.TLC \
  -config Lock.cfg -workers auto -metadir "$RUN/states" \
  -noGenerateSpecTE -dumpTrace json "$RUN/trace.json" Lock.tla
```

- Use `-workers auto` for exhaustive checks.
- Use `-simulate num=<N> -depth <D>` only when the exhaustive state space does not finish. Report simulation results as "no violation found in N random runs", never as "verified".
- Read `$RUN/trace.json` when the text trace is long.
- Rerun `pcal.trans` after every edit to the `--algorithm` block. SANY checks the stale translation otherwise.

## Config

One `.cfg` per run. Keep a safety config and a liveness config apart when the spec uses symmetry.

```cfg
\* Lock.cfg (safety)
SPECIFICATION Spec
CONSTANTS Nodes = {n1, n2, n3}
INVARIANT TypeOK
INVARIANT HolderNotWaiting
SYMMETRY Perms
```

```cfg
\* Lock_live.cfg (liveness, no SYMMETRY)
SPECIFICATION Spec
CONSTANTS Nodes = {n1, n2, n3}
INVARIANT TypeOK
PROPERTY EventuallyServed
```

- Put state predicates under `INVARIANT`.
- Put temporal formulas (`~>`, `<>`, `[]`) and action properties (`[][A]_vars`) under `PROPERTY`. TLC rejects them under `INVARIANT`.
- Add `CONSTRAINT <Name>` to bound unbounded variables.
- Add `CHECK_DEADLOCK FALSE` only when the spec terminates by design.

## Read the output

| Output | Meaning |
|---|---|
| `Model checking completed. No error has been found.` | The checked model passed. Read the state counts on the next lines. |
| `N states generated, M distinct states found, 0 states left on queue.` | Exploration finished. A non-zero queue means TLC stopped early. |
| `Error: Invariant X is violated.` | Safety violation. A trace follows. |
| `Error: Temporal properties were violated.` | Liveness violation. The trace ends in a loop (`Back to state N`) or stuttering. |
| `Error: Deadlock reached.` | A state with no enabled action. |
| `Successor state is not completely specified` | An action left a variable unassigned. Add it or put it in `UNCHANGED`. |

The exit code is 0 only when no error was found. Treat any other exit code as a failure.

## Explain a counterexample

1. Number each state in the trace.
2. For each step, name the action that fired and the variables it changed.
3. Point at the step where the invariant first breaks.
4. Translate the trace into the system's own terms: "node n1 acquires the lock while n2 still holds it after a lost release message."
5. Say whether the trace is reachable in the real system. If it relies on a modeling shortcut, fix the spec. If it does not, report a design bug.
