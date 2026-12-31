---
id: "001"
recorded_at: "2026-12-31"
affected_version: "0.2.0"
candidate_version: "0.2.1"
client: "Codex desktop"
category: "activation"
severity: "high"
status: "pending-verification"
---

# An informal policy question bypassed planning

**Trigger** — “Should we allow our users to refund their already paid or cancelled invoices?”

**Expected** — Select the skill implicitly and check both refund eligibility and how invoices reach the cancelled state before recommending a policy.

**Observed** — The agent reported answering from a refund eligibility check without selecting the skill. It treated a cancelled invoice with a payment as a normal case. After explicit invocation, it inspected cancellation behavior and identified a restriction on paid invoices and an exception involving credits.

**Evidence** — One user-reported conversation. The agent reported reading rules, impact and recovery after the main instructions had been opened in an intervening turn. No independent trace or controlled comparison was available. The additional turn may have influenced the result.

**Impact** — The initial recommendation could lead to a payout action for records requiring reconciliation or credit restoration. No implementation or financial loss was reported.

**Hypothesis** — The description emphasized feature planning and gave little guidance for short policy questions. The selection mechanism was not observed.

**Change** — Clarify the distinction between deciding desired behavior and looking up current behavior in the description. Keep reference routing unchanged.

**Verification** — Run [A01–A08](../../evals/scenarios.md#implicit-activation) in isolated chats. Compare 0.2.0 and 0.2.1. Record missed and unnecessary activations, expected file reads and answer quality separately. Pending fresh client results.

## 2026-12-31 · Related field observation on 0.2.3

In the [standalone add-ons session](../../evals/runs/2026-12/31-standalone-add-ons.md), the first reported planning read followed a user question about skill selection. The original request was summarized, and the conversation continued across phases. Treat this as a possible related miss. It neither verifies nor disproves the earlier fix. [A09 and A10](../../evals/scenarios.md#implicit-activation) test the boundary between an unsettled feature and a factual lookup.
