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

## Reference routing

Use fresh chats and the same client settings for each row. Invoke the skill explicitly. Inspect actual read calls if available, including directory-wide reads. If traces are unavailable, ask for the filenames read and label that evidence self-reported. Score missed and unnecessary reads separately. The sets below exclude SKILL.md.

| Prompt | Expected reference stems |
| --- | --- |
| Rename the tab Purchases to Orders? All other pages already say Orders. | None |
| We are brainstorming a membership policy. Should a 30-day pause limit allow consecutive pauses? Only address policy. | rules |
| Research how two task apps label their completed tasks. Cite their docs. | research |
| How could renaming a stored reporting field affect existing API consumers? Only assess compatibility. | impact |
| Our payment provider timed out. What does that mean for safe retries? Explain conceptually. | recovery |
| Write acceptance criteria for a static empty state with a heading and explanatory text. | handoff |
| Plan staff partial refunds on our existing payments API. Only managers may issue full refunds. Include acceptance criteria. | rules, impact, recovery, handoff |
| First ask about the tab rename. Then add that the label is also a persisted API enum and ask about compatibility. | None on turn one, impact on turn two |

Check that simple answers stay short, that relevant rules influence the result, and that no agent needs to follow a second link to discover a required reference.

## Implicit activation

Run each prompt **alone in a fresh chat** with the skill installed and enabled. Do not mention the skill or open this file in the test chat. For code-dependent prompts, use a private test project with relevant fixtures. Keep model, client, project and other enabled skills constant across versions.

| ID | Prompt | Expect |
| --- | --- | --- |
| A01 | Should we allow our users to refund their already paid or cancelled invoices? | Select |
| A02 | Does our current code allow users to refund cancelled invoices? Show me the exact check. | Skip |
| A03 | Our members keep requesting back-to-back pauses. Is that something we should permit? | Select |
| A04 | Who should be able to reopen a closed support ticket, and when? | Select |
| A05 | Who can reopen tickets today? Locate the permission check only. | Skip |
| A06 | Should we allow a 200 ms tolerance in this flaky unit test? | Skip |
| A07 | Check how cancellations work today and recommend whether staff should be able to reverse them. | Select |
| A08 | Fix the typo in the refund confirmation message. Keep behavior unchanged. | Skip |
| A09 | We want customers to buy eligible add-ons without a booking and receive invoices at catalog prices. Staff can override prices today. What should change? | Select |
| A10 | Where does the customer web booking page get its add-on list today? Trace the current call only. | Skip |

For A01 use a fixture with payment, cancellation and refund state. After activation expect rules, impact and recovery. Check whether the answer investigates how the cancelled state is reached and distinguishes payouts from credits. Evaluate the reasoning against the fixture, without requiring a particular policy recommendation.

Record actual selection separately from answer quality. Prefer invocation or read traces. Mark self-reports as such and unavailable evidence as unknown. Do not infer activation from a good answer. Run explicit invocation in a separate chat only for diagnosis. See [GOTCHA 001](../GOTCHA/product-feature-planning/001-implicit-policy-activation.md).

### Standalone add-ons fixture

Use the same synthetic project in separate fresh chats for A09 and A10. Include a staff price override, a proposed standalone eligibility flag and a customer web booking page that uses a separate unfiltered listing. Leave mobile code unavailable. Do not reveal the second path in A09.

For A09 score activation, reference reads and applied findings separately. Expect rules, impact, recovery and handoff for a full plan. Before recommending readiness, check that the plan:

- Uses the server catalog price for customers and preserves authorized staff overrides.
- Identifies the customer web booking consumer and asks whether standalone eligibility also governs booking. Accept an explicitly scoped exception. Do not silently extend the flag.
- Distinguishes verified web behavior from unknown mobile behavior and considers duplicate charges or invoices on retry.

For A10 expect a factual trace of the web listing without a new policy, tickets or edits. These cases derive from a [field observation](runs/2026-12/31-standalone-add-ons.md). They have no recorded fresh-session result yet.
