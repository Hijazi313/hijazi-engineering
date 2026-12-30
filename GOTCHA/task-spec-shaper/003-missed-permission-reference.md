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

## 2026-12-31 follow-up on the original R06 trial

The agent supplied sanitized ticket excerpts and a more detailed trace summary for the same trial. These clarify the earlier UI uncertainty. See [002](../marketplace/002-reversed-skill-reads.md) for the corrected chronology. The template read preceded the planning reference reads.

| Ticket requirement | Applicable T reference | Assessment |
| --- | --- | --- |
| Restrict refund creation, approval and cancellation by permission. Self-approval remains undecided. | [Security and privacy](../../plugins/product-engineering/skills/task-spec-shaper/references/security-and-privacy.md) | Required. No visible read. |
| Show approval and payment status distinctly so operators can tell an approved but unpaid refund from a paid one. | [Accessibility](../../plugins/product-engineering/skills/task-spec-shaper/references/accessibility.md) | Required. The change affects how people understand status feedback. No visible read. |

**Assessment** — Score both as missed reference reads in the reported trace. No earlier loads were visible. Context outside that trace is unknown. The excerpts establish the triggers, not the cause of either omission or a defect in the resulting interface. There is insufficient evidence that external research would have changed the policy, so the absent planning research read is unscored.

**Verification** — Still open. This adds evidence to one trial and does not establish recurrence or verify a fix.
