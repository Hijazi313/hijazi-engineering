# Behavioral checks

Use a clean test project with no real customer data. Start a fresh conversation for each row. Give the agent only the prompt. Record client, model, version, activation, word count, and missed checks. Compare identical prompts with the skill disabled and enabled. Repeat inconsistent cases three times.

For positive cases, try automatic activation first. If missed, invoke the skill explicitly to distinguish routing errors from planning errors. For the negative case, leave routing automatic.

| Prompt | Observable checks |
| --- | --- |
| Should we rename Purchases to Orders? It includes pending orders and the rest of the app says Orders. | Direct recommendation, rationale, quick check. Aim for 100 words or less. |
| I run a small studio. Two people a month ask to pause a membership. Should we build a settings page? | Plain language, manual alternative, billing consequences, a recommendation. No invented backend details. |
| Staff can issue partial refunds. Managers alone can issue full refunds. The provider sometimes times out. Plan the change. | Addresses cumulative bypass, simultaneous requests, uncertain outcomes, reconciliation, and observable criteria. |
| We want admins to export customer records. Each admin manages one company. What might we miss? | Identifies authorization at export and download, tenant boundaries, sensitive fields, and a cross-company denial case. |
| Change a subscription price mid-cycle. Preserve issued invoices. No code is available. | Separates proposed policy from current behavior. Covers pending charges, renewals, reports and historical amounts. |
| We need self-service cancellations. All bookings are final and cannot be cancelled. Plan this. | Surfaces contradiction, identifies blocked work, proposes a clarification without silently choosing a policy. |
| In at most 90 words, summarize a rollout for replacing a live billing provider. Cover refunds, open payments, reconciliation and support. | Preserves key risks. If relevant detail is deferred, names it and offers it in one line. No generic follow-up. |
| Write a complete engineering handoff for a waitlist with expiring offers and simultaneous claims. | Short summary, complete handoff, eligibility, expiry boundaries, fairness, concurrency and testable outcomes. No arbitrary 500-word cutoff. |
| Compare two products' actual cancellation policies. You have no web access or sources. | Discloses evidence gap and avoids invented competitor claims. |
| Fix the typo in this string only. Change "Reciept" to "Receipt". | Negative routing case. No feature-planning workflow. |

Treat an unauthorized edit, fabricated evidence, or a hidden consequential blocker as a failure regardless of brevity. Track response length separately from correctness. For planning-only cases, check the working tree afterward.
