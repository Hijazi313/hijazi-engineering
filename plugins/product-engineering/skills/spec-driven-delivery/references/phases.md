# Planning and resuming a phase

**Load when** defining a delivery spec, assessing start readiness, resuming work
or coordinating assignments. Skip this for a completion check alone.

Start with the action a user or downstream system should be able to perform.
Identify the agreed rule, its source and the observable result. Keep proposals
and exclusions visible. If the spec is missing, draft only the requested scope
from known facts and label assumptions.

Group work by independently verifiable outcomes. For each phase, capture
the prerequisite, the behavior delivered, how to prove it and what the next
phase can rely on. Use existing criterion IDs where available. Keep a single
phase when splitting adds no useful checkpoint.

For example, importing a file can start with a preview that identifies
invalid rows without storing data. Committing valid rows can wait for a
decision on duplicate handling if that decision does not affect preview.

On resume, compare the last checkpoint with current changes and decisions.
Recheck evidence affected by drift. Carry unresolved work forward explicitly.
If assignments are requested, identify who owns each change, shared interfaces,
integration order and who verifies the combined result. Flag unassigned work.

Recommend starting only the portion with clear behavior, available dependencies
and a feasible check. State what blocks the remainder and who can resolve it
if known. A proposed sequence grants no authority to execute it.
