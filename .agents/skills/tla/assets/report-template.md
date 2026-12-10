# TLA+ check: <name>

## Model

- **System:** <what was modeled, one sentence>
- **Spec:** `<path>/<Name>.tla`, configs `<Name>.cfg`, `<Name>_live.cfg`
- **Abstractions:** <what the spec leaves out and why>
- **Bounds:** <constants, constraints, symmetry>

## Results

| Property | Kind | Result | Distinct states |
|---|---|---|---|
| TypeOK | invariant | pass / fail | <M> |
| <Invariant> | invariant | pass / fail | <M> |
| <Property> | liveness | pass / fail | <M> |

## Vacuity checks

| Check | Expected | Result |
|---|---|---|
| Mutation: <weakened guard> | violation of <Invariant> | caught / missed |
| Reachability: <state> | trace to state | reached / unreachable |

## Counterexamples

### <Invariant or property>

1. <state 1 in system terms>
2. <state 2: action, change>
3. <state where it breaks>

**Verdict:** design bug / spec bug fixed

## Not checked

- <bounds not covered, properties not modeled, simulation-only results>

## Next steps

- <design fixes>
- <regression tests to add, one per counterexample>
