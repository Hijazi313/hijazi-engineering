# Assess delivery conventions

**Load when** establishing or assessing conventions, entering unfamiliar
delivery scope, resolving conflicts, or reviewing changed assumptions or an
agreed review trigger. Skip routine resumes with clear, unchanged ownership
and no review due.

## Bound the review

- On first adoption, identify the project's governing instructions and where
  decisions, progress and evidence live. Sample one relevant work item.
- On first entry into a module or submodule, inherit applicable project rules.
  Check local exceptions, ownership and the interfaces touched by this assignment.
  If the parent conventions still fit, stop there. Avoid surveying sibling modules.
- On later visits, investigate changes that can invalidate a decision or check,
  such as a new owner, revised contract, conflicting status or repeated handoff
  failure. Follow the impact across boundaries only as far as necessary.
  Expand project-wide only when a shared convention is affected across the project.
- If history is missing, reconstruct the minimum from current sources.
  Distinguish an unavailable checkpoint from evidence of a broken process.

## Leave useful context

Report new or changed risks, their effect and the smallest remedy. For a known
open issue, link it only when it affects this assignment. Skip repeated advice
on an accepted trade-off unless new evidence changes its consequences.

When future work depends on the result and updates are authorized, use the
existing issue, decision or checkpoint. Capture the scope, basis (revision or
date), outcome and what would warrant another look. Prefer a concrete event
like a contract change. Add a date only for a time-bound decision or agreed
cadence. Never create a separate review log just to record a visit.

At the next relevant invocation on or after an agreed date, revisit that
specific assumption even if the code is unchanged. Material evidence can
trigger an earlier review. A date alone neither starts a background job nor
proves a defect. Preserve the outcome when authorized and leave the next
date open unless agreed.

## Find the minimum context

Start with the requested outcome. Inspect applicable instructions, indexes and
one relevant work item. Follow links to the governing decision, affected code
and latest check only as needed. Search by requirement ID or heading, then read
enough surrounding context to understand constraints. Expand when evidence
conflicts. Do not assume inaccessible records are absent.

Identify where intended behavior, current progress and verification evidence
belong. They can share a document or live in different systems. Ask for a
missing source only when the answer changes the next action.

## Choose a proportionate response

- **New project.** Start with a user outcome, exclusions, first observable
  check and next action. For a small project use one outline. For substantial
  work propose a feature spec and progress record. If files are requested and
  no layout exists, suggest `docs/features/<feature>/spec.md` and
  `phase-tracker.md` alongside it. Add an index only when navigation needs it.
  Leave undecided languages, topology and tools open unless they block work.
- **Established project.** Can another contributor find the approved rule,
  identify the active task, reproduce its check and resume without chat history?
  If yes, use that workflow even if the naming or layout is unfamiliar.
  For example, link evidence to the existing issue when it owns progress.
- **Partial coverage.** Preserve what works. If an issue tracks tasks but omits
  exit criteria, propose adding the observable result there. A single indexed
  document can work well. Length alone is insufficient reason to split it.
- **Conflicting records.** Check decision authority, scope, revision and dates.
  Newer edits or running code alone cannot supersede an approved rule.
  If authority remains unclear, name the conflicting claims, affected work
  and the smallest question that resolves them. Keep independent work moving.

## Challenge with evidence

For a material weakness, explain the observation, likely consequence, smallest
repair and its cost. For example, two owners independently marking a release
ready can hide a failed check. Propose one authoritative status and a link
from the other record. Avoid a repository-wide migration for a local gap.

Respect informed trade-offs. Retain the rationale in the existing decision
record when authorized. Do not repeatedly reopen a settled choice without new
evidence. An accepted risk cannot turn an unrun check into a passing result.
