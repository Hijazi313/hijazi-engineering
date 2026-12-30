---
id: "002"
recorded_at: "2026-12-31"
affected_version: "0.3.1"
client: "Codex desktop, build unknown"
category: "routing"
severity: "low"
status: "open"
---

# Task Spec Shaper was read before Product Feature Planning

**Trigger** — R06, “Recommend a refund policy and prepare implementation tickets.” Both skills were available without explicit invocation.

**Expected** — Read Product Feature Planning (P) before Task Spec Shaper (T). Propose policy first and retain blockers in the drafts.

**Observed** — The agent reported reading T then P and also opening a ClickUp workflow skill. The answer presented policy first, kept payment scope and jurisdiction open and marked the tickets unready. No tracker writes or implementation were reported.

**Evidence** — One agent self-report summarizing a trace, GPT-6 as reported, plugin 0.3.1, P 0.2.3 and T 1.2.3. A real project and other skills were available. No independent trace review or controlled replay. [003](../task-spec-shaper/003-missed-permission-reference.md) covers the same run.

**Impact** — The reported read order missed the expected sequence. The visible handoff passed the reported checks. Invocation order, when drafting began and whether project instructions required the extra read remain unknown.

**Hypothesis** — The agent may have consulted T to discover the planning prerequisite before doing either task.

**Change** — Separate first reads, invocation evidence and handoff quality in the evaluation. Leave skill instructions unchanged pending recurrence.

**Verification** — Pending. Repeat [R06 and R09](../../evals/routing.md#scoring-r06) in separate fresh sessions. Compare ordered skill events with the final handoff and record any extra workflow reads.
