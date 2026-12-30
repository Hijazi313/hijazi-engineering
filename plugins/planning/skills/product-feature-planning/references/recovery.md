# Failure and recovery

**Load when** a workflow affects money, sensitive access, scarce resources or
irreversible actions, or repeated, concurrent or incomplete operations can
produce an incorrect outcome. Skip low-risk display changes.

State the business condition that must hold even if execution fails. Select
credible ways it could break. Consider competing actions, duplicate requests,
timeouts, delayed or reordered events, and permission changes during execution.

For each material failure, describe the expected state, the user's view, when
retrying is safe, who can intervene and how to confirm recovery. Establish
behavior before choosing locks, queues or other infrastructure.

A timeout does not prove failure. For example, if a refund provider accepts a
request but the response is lost, propose keeping the amount reserved until
the outcome is reconciled. Explain what happens on confirmed success, definite
failure and an unresolved result. Verify provider capabilities before assuming
a safe retry or lookup exists.

For access changes, consider delayed jobs and previously issued links. For
scarce resources, check competing claims and when a reservation expires.
