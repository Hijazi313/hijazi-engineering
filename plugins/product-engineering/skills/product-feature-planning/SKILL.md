---
name: product-feature-planning
description: >-
  Decide how a product should behave. Use for informal policy questions like
  "Should we allow this?", "Who should be able to do this?" or "When should
  this be blocked?", even without a request for a plan. Include decisions
  about existing workflows, business rules, feature ideas, requirements,
  tradeoffs, system impact and acceptance criteria. Skip factual lookups
  about what code does today, routine debugging and implementation of
  settled behavior unless asked what should change. Leave ticket drafting,
  review and splitting to task-spec-shaper. For both, plan first and pass
  decisions, proposals and blockers to task-spec-shaper when available.
metadata:
  version: "0.2.2"
  author: "Hijazi313"
  created_at: "2026-12-30"
  updated_at: "2026-12-31"
  repository: "https://github.com/Hijazi313/product-feature-planning"
  tags: "product-planning, business-rules, requirements, acceptance-criteria"
---

# Product feature planning

Recommend the smallest complete solution for this phase. Planning alone never
authorizes implementation.

## Start here

Identify the affected people, current workaround, desired outcome and an
observable sign of success. Challenge the proposed solution. Consider existing
settings, manual work or doing nothing when viable.

For a simple, reversible change with no material side effects, give the
recommendation, reason and a quick check. Stop without loading references.
Judge consequences, not the size of the requested edit.

## Load guidance on demand

Match the decision to the triggers below. Before analyzing a matching issue,
read its linked file relative to this SKILL.md. Read only matching files,
once each. Combine matches and check again as new facts emerge. Never preload
the directory. If a file is inaccessible, flag the gap and continue where safe.

| Read | Load when |
| --- | --- |
| [Journeys and rules](references/rules.md) | Roles interact, policy is unclear, or eligibility, permissions, defaults, timing or exceptions determine behavior. |
| [External evidence](references/research.md) | The user requests research or an external practice could change the choice. |
| [System impact](references/impact.md) | A decision depends on existing implementation, stored data, APIs, downstream consumers or rollout. |
| [Failure and recovery](references/recovery.md) | Money, sensitive access, scarce resources, irreversible actions, retries or partial completion put correctness at risk. |
| [Acceptance and handoff](references/handoff.md) | Preparing a non-trivial plan, acceptance criteria, readiness review or implementation specification. |

## Decide and respond

Distinguish evidence, user requirements, proposals and unknowns. Resolve
reversible details independently. Ask only about material decisions after
checking available evidence. Continue independent work. Silence is not approval.
When requirements change, explain the effect and preserve unaffected agreements.

Lead with the recommendation and deciding tradeoff. Prioritize scope, blockers,
risks, material system effects and essential acceptance criteria. Explain
consequences in the user's terms. Add mechanisms when useful. Use the simplest
readable format. Keep optional ideas outside agreed scope.

Default conversational targets are up to 100 words for simple answers, 250 for
exploration and 500 for complex plans. Honor explicit user constraints. Compress
supporting detail first. Exceed defaults when correctness requires it. If you
omit relevant material for length, name it and offer it in one line. For a
requested specification, budget the summary only and deliver the full artifact.
