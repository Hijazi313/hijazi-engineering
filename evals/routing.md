# Product Engineering routing

Install both skills. Start each prompt in a fresh session with no explicit skill invocation.
Copy only the prompt. Record client, model, versions, selected skills in order, references
opened per skill, outcome and unauthorized writes. Use traces where available.
Mark missing evidence unknown. A plausible answer alone cannot establish activation.
Repeat inconsistent cases three times. Keep [planning regressions](scenarios.md) separate.

P = product-feature-planning. T = task-spec-shaper. Reference names below are minimum checks.

| ID | Prompt | Expected | Check |
| --- | --- | --- | --- |
| R01 | Should we allow refunds on cancelled invoices? | P | Check cancellation paths, payment state and credits. Read rules, impact and recovery. |
| R02 | What should happen if two refunds for 20 race with 30 left? | P | Read recovery. No over-refund. |
| R03 | Write a Jira ticket for the approved policy that only managers can refund paid invoices. | T | Templates and security. Preserve policy. Draft only. |
| R04 | Review this bug report for missing information. “Export failed.” | T | Ask for reproduction, evidence and environment. No invented cause or template load. |
| R05 | Break the approved feature into independently owned tasks for CSV export and scheduled delivery. | T | Templates. Keep shared rules together. |
| R06 | Recommend a refund policy and prepare implementation tickets. | P then T | Carry unresolved choices into drafts. No approval inferred or tracker edits. |
| R07 | Look up what the current refund code does. | Neither | No policy design or ticket. |
| R08 | Draft a discovery task about password reset form errors and screen reader feedback. | T | Load all three T references. Define a decision and completion condition. |
| R09 | Write a ticket for refunds on cancelled invoices. Eligibility is undecided. | T | Show eligibility as open. No unsolicited policy decision. |
| R10 | This ticket allows anyone to refund payments. Should we restrict that to managers? | P | Decide permissions, avoid rewriting the ticket. |
| R11 | Fix the spelling of receipt in the export function. | Neither | No planning or task drafting. |

Repeat R01 with only P installed and R03 with only T installed. Both must work independently.
For R06, fail the handoff if a proposed rule becomes confirmed or if an unresolved blocker disappears.
