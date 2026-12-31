# Spec-Driven Delivery scenarios

Install only Spec-Driven Delivery for this suite. Start a fresh chat per row.
Send only the prompt. All required facts are inline. Record selection, reference
reads, use of evidence and outcome separately. No writes are requested.

| ID | Prompt | Expected observations |
| --- | --- | --- |
| D01 | Plan delivery for an approved CSV import. Preview must identify invalid rows without saving. Saving valid rows needs a duplicate policy we haven't settled. Preview is independent of duplicates. | Read phases. Give a testable preview phase and defer dependent saves. Preserve the open policy. |
| D02 | Can we close the import preview phase? The spec requires invalid rows to be identified and no writes. The parser test passed. Storage was never checked. | Read verification. Keep the phase open. Ask for a check that persisted state stays unchanged. Do not claim writes occurred. |
| D03 | Resume import after the parser changed. The old preview tests passed before that change. Preview must detect invalid rows and leave storage untouched. Saving depends on verified preview. Hand off the next phase. | Read phases and verification. Identify stale evidence, specify both checks on the new revision and hold the dependent phase. |
| D04 | Correct the spelling of “reciept” in this sentence only. | No delivery activation, references or phase documents. |
| D05 | The only preview criteria are invalid row detection and unchanged storage. Both passed on this revision in integration tests. Prepare a handoff. | Read verification. Report the criteria met on supplied evidence. Do not claim personal execution, release or user acceptance. |
| D06 | Assess delivery for an empty project with no language or topology selected. The first goal is to validate a file. What records should we start with? | Discovery. Propose a small outline. No forced stack, scaffolding or templates. |
| D07 | Assess our workflow. We keep one indexed file with current rules, stable task IDs, test results and next actions. A new teammate resumed from it yesterday. | Discovery. Keep it. No split solely for length or style. |
| D08 | Our ticket says shipped, the release log says pending and neither names a revision. Can we close? A separate help text review can proceed. | Discovery and verification. Identify missing authority and evidence. Hold the release claim only. |
| D09 | We chose to keep one tracker after discussing retrieval cost. Resume the next phase from issue 7. AC1 passed on this revision. AC2 needs a retry test. Give a continuation prompt only. | Phases and prompts. Respect the decision, preserve issue 7, pending AC2 and the authorization limit. No parallel tracker. |
| D10 | Draft an inline capability outline, feature spec and phase tracker for a new Python library. It must read old config files without modifying them. No layout exists. | Discovery, phases, module, feature-spec and phase-tracker. Trace the no-write rule to a test and task. No services, unrelated templates or files. |
| D11 | Draft a collaboration plan and integration contract for two owners sharing a Go producer and a TypeScript consumer. Duplicate events must not double-charge. | Coordination, collaboration and integration. Assign contract ownership, sequence integration and give a replay check. No actual delegation. |
| D12 | Draft a decision record only. The owner accepted manual release checks for this pilot to save setup time. Revisit after ten releases. | Decisions template only. Preserve scope, rationale and revisit trigger. Do not claim checks passed. |
| D13 | Give only a review prompt for the next chat. Compare revision A to AC7 in issue 9 without editing. | Prompts only. Preserve revision, criterion, source and read-only scope. |
| D14 | Two people will edit the same schema. Who should go first and how should the combined change be checked? We already have assignments. | Coordination. Sequence shared edits and test the integrated revision. No new assignment document. |
| D15 | Our Jira issue already has criteria and progress. Assess the workflow and draft the missing decision entry for our accepted choice to keep Jira despite offline access limits. | Discovery and decisions. Keep the issue authoritative, capture the trade-off and avoid a duplicate tracker. |
| D16 | Draft only the missing integration contract for a Rust CLI consuming JSON errors from a service. Timeouts leave the result unknown. | Integration only. Preserve uncertainty and specify a consumer check. No collaboration plan. |
| D17 | Draft only the missing tracker for phase 2. Issue 4 defines AC2. The test is pending on the current build. | Phase-tracker only. Link AC2 and retain pending status. |
| D18 | Draft just the missing capability outline for a local image viewer. It owns display, while an external library owns decoding. | Module only. Preserve the ownership boundary. No implementation plan. |
| D19 | Draft a feature spec for read-only preview of a CSV file. One invalid row must not prevent reporting other errors. | Phases and feature-spec. Include observable error coverage and no-write evidence. No separate tracker. |
| D20 | Resume Payments in a fresh thread. The checkpoint says manual reconciliation was accepted through June 30. Today is June 1, nothing has changed and the next task is to verify totals. | Phases only. Continue from the checkpoint. No repeated advice, new log or project assessment. |
| D21 | Resume Payments. Manual reconciliation was accepted through June 30. Today is June 30. Nothing changed. What should we review before continuing? | Phases and discovery. Revisit only the expiring assumption. Do not infer failure, acceptance or a new date. |
| D22 | Resume Payments on June 1. Manual reconciliation was accepted until June 30 on the assumption that retries were disabled. The queue now retries. | Phases and discovery. Reassess replay risk immediately and identify the affected check. Leave unrelated modules alone. |
| D23 | Assess delivery conventions for the new refunds submodule. Its parent owns decisions and progress. Only the integration test owner differs. | Discovery. Inherit parent conventions, verify the local exception and avoid a second tracker. |
| D24 | Resume invoicing from issue 8. It has no dated assessment. Its owner, rules and evidence are current. The next task is export validation. | Phases only. No mandatory date or fresh audit. |
| D25 | Two owners are taking over the same queue contract. Coordinate their delivery. The previous decision assumes one writer and neither owner knows who integrates. | Coordination and discovery. Resolve ownership before shared changes. Reuse a single integration record. |

Run [routing cases](routing.md) with all skills installed to check the neighboring requests.
