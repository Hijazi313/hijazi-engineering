---
name: spec-driven-delivery
description: >-
  Turn agreed requirements into a phased delivery spec, assess readiness to
  start, resume a phase, or verify completion and prepare a handoff. Use when
  someone asks what can ship from a spec, what remains before the next phase,
  or how to coordinate work against acceptance criteria. Skip policy decisions
  alone, ticket drafting or splitting alone, factual code lookups and isolated fixes.
metadata:
  version: "0.1.0"
  author: "Codex (AI-assisted; requested by project owner)"
  created_at: "2026-10-11"
  updated_at: "2026-12-31"
  repository: "https://github.com/Hijazi313/hijazi-engineering"
  tags: "delivery, specifications, acceptance-criteria, verification, handoff"
---

# Spec-Driven Delivery

Identify the requested outcome and the smallest useful phase. A readiness
question needs a verdict and reasons. A handoff needs enough context for
someone else to continue. Neither authorizes edits, delegation or release.

## Establish scope

- Follow local instructions. Find the owning spec, decision or issue and any
  existing progress record. Reuse them. If the request is self-contained,
  work from it without creating files or requiring a tracker.
- Read the relevant criteria, constraints and dependencies. Check current
  work against them. Flag conflicts between decisions, documentation and
  implementation. A link or checkbox alone proves no behavior.
- If asked to recommend policy, use product-feature-planning when available.
  For requested ticket drafts or splits, use task-spec-shaper. Preserve open
  decisions and proposed status across handoffs. Drafts do not establish approval.

## Load guidance on demand

| Reference | Load when |
| --- | --- |
| [Phase planning](references/phases.md) | Define a delivery spec, assess start readiness, resume work or coordinate assignments. |
| [Verification](references/verification.md) | Evaluate completion, check release claims or hand work over. |

Use both when moving from one phase to the next. For a narrow question,
answer only the part requested.

## Act within scope

For authorized execution, inspect existing changes, preserve unrelated work
and run checks tied to the affected criteria. Pause only work that depends on
a missing decision. Continue independent authorized work. Ask a focused
question only if available evidence cannot resolve a consequential choice.

Lead with the verdict or next action. Identify the usable outcome, what
remains uncertain and the smallest check or decision that would change
the verdict. Update the owning record only within the granted scope.
