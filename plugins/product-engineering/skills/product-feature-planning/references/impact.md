# System impact and rollout

**Load when** current implementation constrains the decision, or a change
could affect stored records, APIs, integrations, downstream behavior or rollout.
Skip conceptual discussion that makes no claims about an existing system.

Trace the relevant path from entry point through authorization, validation,
writes and consumers. Check available code, tests, configuration and product
documentation. Cite useful files or symbols. Names, UI controls and schemas
alone cannot establish runtime behavior. Flag contradictory or missing evidence.

Identify the source of truth and propose the smallest compatible change.
Cover defaults, existing records, historical accuracy, server-side enforcement
across entry points, ownership and tenant boundaries where relevant.
Prefer existing patterns. Defer technical design that depends on unsettled policy.

Follow affected values into reports, jobs, notifications, integrations and
delayed events such as renewals. Name the assumption each affected consumer
makes and what would break. Avoid listing unrelated dependencies.

Explain how to detect a bad rollout and correct it. Distinguish reverting code
from repairing data or external effects. Require migration, reconciliation,
coexistence, flags or staged deployment only when justified by a concrete risk.
