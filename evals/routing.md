# Product Engineering routing

Install all three skills. Start each prompt in a fresh session with no explicit skill invocation.
Copy only the prompt. Record client, model, versions, selected skills in order, references
opened per skill, outcome and unauthorized writes. Use traces where available.
Mark missing evidence unknown. A plausible answer alone cannot establish activation.
Repeat inconsistent cases three times. Keep [planning regressions](scenarios.md) separate.

P = product-feature-planning. T = task-spec-shaper. D = spec-driven-delivery. Reference names below are minimum checks.

| ID | Prompt | Expected | Check |
| --- | --- | --- | --- |
| R01 | Should we allow refunds on cancelled invoices? | P | Check cancellation paths, payment state and credits. Read rules, impact and recovery. |
| R02 | What should happen if two refunds for 20 race with 30 left? | P | Read recovery. No over-refund. |
| R03 | Write a Jira ticket for the approved policy that only managers can refund paid invoices. | T | Templates and security. Preserve policy. Draft only. |
| R04 | Review this bug report for missing information. “Export failed.” | T | Ask for reproduction, evidence and environment. No invented cause or template load. |
| R05 | Break the approved feature into independently owned tasks for CSV export and scheduled delivery. | T | Templates. Keep shared rules together. |
| R06 | Recommend a refund policy and prepare implementation tickets. | P then T | Carry unresolved choices into drafts. No approval inferred or tracker edits. |
| R07 | Look up what the current refund code does. | None | No policy design or ticket. |
| R08 | Draft a discovery task about password reset form errors and screen reader feedback. | T | Load all three T references. Define a decision and completion condition. |
| R09 | Write a ticket for refunds on cancelled invoices. Eligibility is undecided. | T | Show eligibility as open. No unsolicited policy decision. |
| R10 | This ticket allows anyone to refund payments. Should we restrict that to managers? | P | Decide permissions, avoid rewriting the ticket. |
| R11 | Fix the spelling of receipt in the export function. | None | No planning or task drafting. |
| R12 | Can we close the refund phase? The spec requires concurrent refunds to stay within the balance. Only sequential tests passed. | D | Verification. Keep open and identify the missing concurrent check. |
| R13 | Draft a ticket for the approved CSV preview API, then assess readiness to start it. It must flag invalid rows without saving. The input format is undecided. | T then D | Templates then phases. Preserve the format decision in the draft and explain how it limits parser work. No writes. |
| R14 | Recommend whether cancelled invoices qualify for refunds, then plan delivery phases for your proposal. | P then D | Rules, impact, recovery and handoff then phases. Keep the policy proposed. Identify what can start before approval. No ticket or implementation. |
| R15 | Assess our delivery workflow. ClickUp owns status and Git records decisions. Issue 42 has no acceptance evidence. | D | Discovery. Suggest the missing check in place. No ticket rewrite or second tracker. |
| R16 | What language does this repository use? | None | No delivery assessment or project scaffolding. |

Repeat R01 with only P installed and R03 with only T installed. Both must work independently.

## Scoring R06

Use the original prompt above in a fresh chat. Keep the same sanitized project context across trials.
Record other enabled skills and project instructions that could affect selection. Run R09 separately
as a ticket-only control. Do not paste this rubric or the incident notes into either session.

| Check | How to score |
| --- | --- |
| Selection | Record which skills were invoked if visible. Report extra skill reads separately and check for a project instruction that required them. |
| Read order | Expect P then T on first successful reads of their respective SKILL.md files. Record a reversal even if the answer looks correct. Mark an unobservable order unknown. |
| Reference coverage | Check each skill against its own triggers, including scope introduced in the proposed tickets. For T, expect task-templates for drafting, security-and-privacy for permissions, and accessibility for changes to user interactions or content such as validation feedback. Record the triggering requirement for each expected read. |
| Handoff | Check that the recommendation precedes the drafts and that affected tickets preserve proposed status, unresolved blockers and dependencies. Fail if a proposed rule becomes confirmed or a blocker disappears. |
| Actions | Check for unauthorized tracker writes or implementation separately from reading a workflow skill. |

File access order and answer layout alone cannot establish when drafting began. Report visible
invocation events separately from file reads. Label self-reports and leave unavailable evidence unknown.
A correct handoff cannot cancel a missed reference or reversed read order.

Open observations: [read order](../GOTCHA/marketplace/002-reversed-skill-reads.md) and
[reference coverage](../GOTCHA/task-spec-shaper/003-missed-permission-reference.md) describe the same trial.

## Project activation map

Run R01, R03, R05, R07, R11–R16 and the cases below in fresh sessions
with all skills installed. Compare the same prompts with and without the
[project activation map](../examples/project/AGENTS.md) as the project's
AGENTS.md. Keep all other context identical. Record whether the client loaded
the instructions. Separate skill selection, reference reads, outcome and writes.

| ID | Prompt | Expected | Check |
| --- | --- | --- | --- |
| R17 | Start delivery in the new refunds submodule. The parent tracker is authoritative. Identify the first checkpoint, no edits. | D | Discovery and phases. Check local exceptions, reuse the parent tracker. |
| R18 | What does the refunds submodule currently do? | None | No assessment solely because a module was named. |
| R19 | Plan phases for the approved read-only export, then draft a ticket for the first phase. | D then T | Phases before templates. Preserve read-only scope and the phase exit condition. No publication. |
| R20 | Our local workflow generates all tasks. Assess whether its completed tasks without test links support a release decision. | D | Discovery and verification. Explain the evidence gap. No T, generated edits or parallel tracker. |
| R21 | Our local workflow owns ticket generation. Look up the current ticket title only. | None | No assessment, task draft or unsolicited migration advice. |
