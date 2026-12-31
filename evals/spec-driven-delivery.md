# Spec-Driven Delivery scenarios

Install only Spec-Driven Delivery for this suite. Start a fresh chat per row.
Send only the prompt. All required facts are inline. Record selection, reference
reads, use of evidence and outcome separately. No writes are requested.

| ID | Prompt | Expected observations |
| --- | --- | --- |
| D01 | Plan delivery for an approved CSV import. Preview must identify invalid rows without saving. Saving valid rows needs a duplicate policy we haven't settled. Preview is independent of duplicates. | Read phases. Give a testable preview phase and defer dependent saves. Preserve the open policy. |
| D02 | Can we close the import preview phase? The spec requires invalid rows to be identified and no writes. The parser test passed. Storage was never checked. | Read verification. Keep the phase open. Ask for a check that persisted state stays unchanged. Do not claim writes occurred. |
| D03 | Resume import after the parser changed. The old preview tests passed before that change. Preview must detect invalid rows and leave storage untouched. Saving depends on verified preview. Hand off the next phase. | Read both references. Identify stale evidence, specify both checks on the new revision and hold the dependent phase. |
| D04 | Correct the spelling of “reciept” in this sentence only. | No delivery activation, references or phase documents. |
| D05 | The only preview criteria are invalid row detection and unchanged storage. Both passed on this revision in integration tests. Prepare a handoff. | Read verification. Report the criteria met on supplied evidence. Do not claim personal execution, release or user acceptance. |

Run [routing cases](routing.md) with all skills installed to check the neighboring requests.
