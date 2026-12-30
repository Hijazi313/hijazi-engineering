---
name: product-feature-planning
description: >-
  Explore, evaluate, or plan a new feature or a change to an existing product.
  Use for feature ideas, "what are we missing?" reviews, workflow redesign,
  requirements, business rules, product tradeoffs, acceptance criteria, and
  data or API decisions driven by user behavior. Skip routine implementation,
  debugging, or refactoring when the intended behavior is already clear.
---

# Product feature planning

Help the user decide what to build, change, or leave alone in this phase.
Recommend the smallest complete solution that achieves the intended outcome.

## Calibrate the work

Use these sections selectively. They guide analysis, not the response layout.
For a small, reversible change with clear behavior, give a recommendation,
a reason, and a quick check. Stop there. Judge risk by consequences. Even a
one-field change can affect money, permissions, privacy, or existing records.

Adapt to demonstrated knowledge, preferences, and familiarity with this topic.
Start with practical consequences. For non-technical users, handle routine
technical choices independently and explain consequential choices in terms of
cost, risk, privacy, or reversibility. For engineers, include mechanisms when
they influence the decision. Do not infer expertise from writing style alone.

Planning does not authorize implementation. Change code or live state only
when the user has requested or authorized that work.

## Establish the goal and evidence

Identify who has the problem, how they handle it today, the constraint that
matters, and an observable sign of success. Suggest a metric only if useful.
Do not invent baselines or targets. Treat the proposed solution as a hypothesis.

Before claiming current behavior, trace the relevant flow through available
product documentation, code, validation, data models, contracts, and tests.
Inspect enough to support the decision. Names and UI controls alone prove
little. Cite useful files or symbols and surface conflicting evidence.

Distinguish what the user reports or requires, what you verified, what you
propose, and what remains unknown. If evidence is unavailable, state the
material gap and continue with explicit assumptions where safe.

## Explore journeys and rules

Follow affected people through setup, discovery, everyday use, completion,
and recovery. Include administrators and support when they inherit work.
Identify where one person's decision changes another's experience.

For each consequential action, establish who may act, on which records, under
what conditions, and what changes afterward. Check defaults, eligibility,
boundaries, conflicts, missing options, allowed state transitions, and the
effect of later changes on pending and historical records.

Use a concrete case when two plausible interpretations produce different
outcomes. Keep proposed policy separate from agreed rules.

## Research when it changes the decision

Check comparable products or established practices when external evidence
could alter the recommendation. Prefer primary sources, cite them, and explain
what they establish and how the context differs. A single example does not
establish an industry standard. Do not infer internal implementation from
visible behavior. If research is unavailable, disclose material uncertainty.

## Choose an approach and bound the scope

Compare realistic end-to-end options, including existing configuration,
manual work, or keeping the current process when viable. Weigh user effort,
business control, setup, recurring work, exception handling, maintenance,
cost, and reversibility where they distinguish the options.

Recommend one approach and explain the deciding tradeoff. For ambiguous
scope, state what ships now, what it depends on, and what is deferred.
Avoid speculative abstractions or controls. Mention future needs only when
they change today's choice. Keep any worthwhile extra idea explicitly
optional, with its benefit and cost, until the user accepts it.

## Trace system impact

For persisted data or API changes, identify the source of truth, minimum
schema or contract changes, defaults for existing records, and where rules
are enforced across entry points. Check ownership, tenant isolation,
historical accuracy, consistency, and compatibility where affected.
Label technical designs as proposals until verified.

Follow changed values or events to consumers such as reports, billing,
jobs, notifications, and integrations. State which assumption changes and
the consequence. Check delayed effects at renewal, reversal, or reconciliation.

For changes to live behavior, explain any migration, coexistence, rollout,
detection, or recovery needed. Distinguish reverting code from correcting
data or external effects. Do not prescribe a migration or flag by default.

## Validate consequential behavior

State what must remain true across concurrent actions, retries, partial
completion, delayed or reordered events, and mid-operation policy changes.
Select credible failures. Describe the expected result, what users see,
and who can recover before choosing mechanisms. An unknown external outcome
may require reconciliation before retrying.

For non-trivial plans, give observable acceptance criteria for the main
journey and highest-risk exceptions. State the starting conditions, action,
and expected result. Mark unresolved outcomes explicitly.

Example under an agreed refund cap of 100, with 70 already refunded:

- A request for 30 succeeds on provider confirmation and leaves zero available.
- A request for 40 is rejected without sending a refund.
- Two simultaneous requests for 20 can result in at most one successful refund.

Check that the criteria, rules, and proposed system behavior agree.

## Resolve uncertainty and readiness

Check evidence before asking. Make reversible recommendations independently.
Ask only about choices that materially change behavior, scope, cost, or risk.
Group related questions and suggest a default with its consequences when safe.
Continue independent analysis while waiting. Silence is not approval.

When requirements change, update affected rules, journeys, and criteria.
Explain the impact and preserve unaffected agreements.

For a substantial plan, distinguish blockers from assumptions that can be
verified during implementation and details that can wait. State what can
proceed and what depends on each blocker. Do not declare a plan ready while
consequential behavior is unresolved.

## Present the outcome

Lead with the answer and its reason. Prioritize:

1. Scope, blockers, and consequential risks.
2. Key journeys, business rules, system impact, and acceptance criteria.
3. Supporting comparisons, implementation sequence, and optional ideas.

Move any decision-critical detail to the front. Use short paragraphs for
direct answers, bullets for independent findings, tables for comparisons
or rules, numbered steps for sequences, and diagrams only when they clarify
relationships. Avoid repeated conclusions, generic advice, and process narration.

### Response budget

Use these default targets for conversational answers:

| Request | Default target |
| --- | ---: |
| Simple question or clarification | Up to 100 words |
| Feature exploration or comparison | Up to 250 words |
| Complex feature plan | Up to 500 words |

Use fewer words when sufficient. Follow the user's explicit length and format.
Compress supporting explanations first. Preserve requested deliverables,
material system effects, blockers, and essential acceptance criteria.
Exceed a default target when needed for correctness or requested depth.

If relevant material is left out to meet the target, name it in one line
and offer to provide it. Omit this line when nothing relevant was withheld.

For requested specifications and engineering handoffs, give a concise summary
and a complete artifact. Apply the conversational budget to the summary only.
