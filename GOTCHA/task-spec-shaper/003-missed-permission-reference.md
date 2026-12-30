---
id: "003"
recorded_at: "2026-12-31"
affected_version: "1.2.3"
client: "Codex desktop, build unknown"
category: "routing"
severity: "low"
status: "open"
---

# Refund tickets covered permissions without the security reference

**Trigger** — R06 produced draft refund tickets addressing permissions and UI behavior.

**Expected** — [Task Spec Shaper](../../plugins/product-engineering/skills/task-spec-shaper/SKILL.md) requires task-templates for drafting and security-and-privacy when permissions affect the task. Accessibility applies if the draft changes how users perceive, understand or operate the interface.

**Observed** — The agent reported reading rules, impact, recovery and handoff for planning, then listed only task-templates for shaping. Neither security-and-privacy nor accessibility was reported read. The summary lacks enough UI detail to score accessibility.

**Evidence** — Same single GPT-6 self-report as [002](../marketplace/002-reversed-skill-reads.md), plugin 0.3.1. No independent trace or ticket excerpts reviewed.

**Impact** — The reported permission scope triggered a missed check. No incorrect access rule or user harm was established.

**Hypothesis** — The agent may have selected references from the initial request without checking the scope added during drafting.

**Change** — Score reference coverage against the resulting ticket scope. Keep the skill unchanged while checking for recurrence.

**Verification** — Pending. Repeat [R06](../../evals/routing.md#scoring-r06) with sanitized permission and UI excerpts. Run R03 for explicit permissions, R08 for accessibility and R04 for an unrelated review in separate fresh sessions. Compare each trigger with the ordered reads.
