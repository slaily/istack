# Modeling

Load in step 2, before writing the spec.

## Abstract first

- Model the protocol, not the code. Keep the state the protocol decides on: who holds a lock, which messages are in flight, which version each replica has.
- Drop everything that does not change a decision: payload contents, logging, metrics, retry backoff durations.
- Model time as ordering, not seconds. A timeout is an action that can happen at any point, not a clock value.
- Model the network as a set of in-flight messages. Delivery, loss, and duplication are separate actions that pick from that set.
- Model a crash as an action that resets the node's volatile variables and keeps its durable ones.

## Structure

Write plain TLA+. Use PlusCal only if the repo already uses it.

```tla
---- MODULE Lock ----
EXTENDS TLC

CONSTANTS Nodes
VARIABLES holder, waiting
vars == <<holder, waiting>>

TypeOK ==
  /\ holder \in Nodes \cup {"none"}
  /\ waiting \subseteq Nodes

Init ==
  /\ holder = "none"
  /\ waiting = {}

Request(n) ==
  /\ n # holder
  /\ waiting' = waiting \cup {n}
  /\ UNCHANGED holder

Acquire(n) ==
  /\ holder = "none"
  /\ n \in waiting
  /\ holder' = n
  /\ waiting' = waiting \ {n}

Release(n) ==
  /\ holder = n
  /\ holder' = "none"
  /\ UNCHANGED waiting

Next == \E n \in Nodes : Request(n) \/ Acquire(n) \/ Release(n)

Spec ==
  /\ Init /\ [][Next]_vars
  /\ \A n \in Nodes : WF_vars(Release(n)) /\ SF_vars(Acquire(n))

\* Safety
HolderNotWaiting == holder # "none" => holder \notin waiting

\* Liveness
EventuallyServed == \A n \in Nodes : (n \in waiting) ~> (holder = n)

Perms == Permutations(Nodes)
====
```

- Write `TypeOK` first and check it as an invariant. It catches most modeling mistakes early.
- Name every action after the event it models. One action per event.
- Define `vars` once and use it in `Spec` and in every fairness condition.
- Put each invariant in its own named definition. Keep the positive and the negative space separate: `ShippedHasTracking` and `PendingHasNoTracking`, not one combined formula.

## Small models

- Use 2 or 3 elements for each constant set. Most protocol bugs show up with 3 nodes.
- Use model values for identities (`Nodes = {n1, n2, n3}`), not numbers or strings.
- Bound unbounded structures with a `CONSTRAINT`: message count, log length, counter value.
- Add `SYMMETRY Perms` for interchangeable identities in safety-only runs.
- Raise the bounds one step at a time. Record the bound and the state count for each run.

## Fairness

- Add weak fairness (`WF_vars(A)`) for an action that stays enabled until it happens.
- Add strong fairness (`SF_vars(A)`) for an action that is enabled on and off, such as a retry that competes with other actions.
- Do not add fairness to actions the environment controls, such as crashes, message loss, or client requests. Fairness on those hides real liveness bugs.
