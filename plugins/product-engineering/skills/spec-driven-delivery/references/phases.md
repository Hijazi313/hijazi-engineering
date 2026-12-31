# Plan, enter and resume a phase

**Load when** scoping a spec, planning phases, assessing start readiness, entering a phase or
resuming work. Skip a completion check alone.

## Define the increment

1. Describe who performs the action, what changes and what must remain true.
   Trace each requirement to a decision, obligation or explicit assumption.
   Check existing capabilities before proposing new ones.
2. Challenge scope. What fails if this waits? Could a smaller change meet the
   same need? Separate essentials for this phase from later product needs.
3. Connect each essential rule to an observable acceptance example, a task and
   a suitable check. Reuse stable IDs or links. Include relevant failure cases.
4. Split only at useful checkpoints. Name the usable result, what remains
   unavailable and what the next phase can rely on.

Choose boundaries from the work. A library may need a compatibility check
against a caller. A queued workflow may need proof that replay is safe.
A screen may need a rendered recovery path. Use actual consumers and failure
modes to choose checks. Avoid prescribing a stack or an architectural layer
per phase.

## Decide what can start

Check authorization, unresolved choices, dependencies, access and a feasible
verification path. Separate readiness to implement from readiness to verify.
For example, previewing invalid rows can start while duplicate handling for
saving is undecided, provided preview does not classify duplicates.

## Resume and transition

Locate the last checkpoint and assignment, including any relevant review trigger.
Compare applicable instructions, ownership and dependencies with the last
known state. If a material difference emerges, reassess that scope before
relying on prior conclusions. Otherwise continue from the checkpoint. Read the linked criteria, decisions
and affected invariants. Inspect current changes and compare them with the
recorded revision. Identify superseded assumptions, stale evidence and unfinished
work. State the next safe action before continuing within scope.

At a transition preserve the closed phase's history. Carry forward unmet items
with their original links. Record changed scope against the decision that
changed it. Do not silently promote a future task into the current phase.
