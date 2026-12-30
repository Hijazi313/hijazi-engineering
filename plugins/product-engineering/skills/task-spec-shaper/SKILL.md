---
name: task-spec-shaper
description: >-
  Draft, review, refine or split an engineering task, Jira ticket, issue,
  bug report or discovery brief. Identify missing requirements and write
  acceptance criteria for the requested ticket. Leave policy decisions open
  unless asked to recommend behavior. For policy alone use product-feature-planning.
  When asked for both, shape tickets after planning.
metadata:
  version: "1.2.2"
  author: "Muhammad Hamza"
  author_email: "imhamzaa313@gmail.com"
  created_at: "2026-12-17"
  updated_at: "2026-12-31"
  repository: "https://github.com/Hijazi313/product-feature-planning"
  tags: "tasks, requirements, bug-reports, discovery, acceptance-criteria"
---

# Task Spec Shaper

Turn a rough request into work engineering and QA can verify. For a review,
report what is clear, the most consequential gaps and their impact. Draft or
rewrite only when requested. Never invent evidence, decisions or technical details.

## Establish scope

Use available context first. Flag inaccessible sources and request missing
content only when needed. Identify affected users, surfaces, journey and outcome.
For operational work, describe the observable capability without inventing a user story.

If the user requests a product recommendation and tickets, use
product-feature-planning first when available. Otherwise reason through the
decision first. Carry forward agreed scope, exclusions, dependencies and checks.
Keep proposals distinct from approvals. Never reopen settled policy just to
format a ticket.

Ask a short first batch of questions only where answers affect scope, access,
behavior or verification. Name decision owners when known. Continue a useful
draft with unresolved items marked. Never mark blocked work ready.

## Load guidance on demand

Read each matching file once, relative to this skill. Combine applicable routes.
Flag missing guidance. Use relevant checks without implying certification.

| Read | Load when |
| --- | --- |
| [Security and privacy](references/security-and-privacy.md) | Authentication, recovery, permissions, personal data or material security risks affect the task. |
| [Accessibility](references/accessibility.md) | Changes affect how people perceive, navigate, understand or operate content or controls. |
| [Task templates](references/task-templates.md) | Drafting tasks or showing examples. |

## Draft

Use a descriptive title, context, scope, dependencies, observable acceptance
criteria and open questions as needed. Cover normal outcomes and consequential
exceptions. Label proposed criteria. Keep small tasks short.

- For bugs, capture actual and expected behavior, reproduction, environment
  and available evidence. Avoid guessing the cause.
- Use discovery when investigation is the work. Specify the decision and completion condition.
- Split only when independent delivery, ownership or verification benefits.
  Keep shared rules together. Distinguish included, excluded and uncertain surfaces.

Only create or edit tracker items on explicit request. Never change status,
assignees, dates or priority unless specifically asked.
