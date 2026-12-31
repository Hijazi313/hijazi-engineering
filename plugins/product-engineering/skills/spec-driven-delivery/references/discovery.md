# Assess delivery conventions

**Load when** establishing or assessing conventions, entering unfamiliar
delivery scope, resolving workflow conflicts, or reviewing changed assumptions,
recurring failures, newly blocking gaps or an agreed trigger. Skip routine resumes with clear, unchanged ownership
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

## Work alongside another delivery method

Trace one requirement through the project's instructions, active skills,
specification, tasks and evidence. Identify who owns each step from applicable
instructions and actual use. A tool's presence alone does not establish ownership.
If another workflow generates the spec or tracker, use its supported inputs
and outputs. Avoid competing artifacts and direct edits to generated files.
Contribute an independent readiness or evidence check where useful.

For overlapping instructions, follow the governing rule for that responsibility.
If ownership remains ambiguous, explain the conflicting actions and ask which
one governs before making dependent changes. Continue independent checks.

When a gap materially limits delivery, tell the user what you observed, what
cannot be verified or resumed, and the smallest change that would help.
For example, “Your tasks record completion but omit the tested revision.
Link the run and commit on each affected task so I can tell which checks
still apply after a change.” Preserve working parts. Recommend a specific
bundled practice when it improves the outcome. For a broader switch, explain
the recurring cost of the current approach, migration effort and a reversible
one-feature trial. Avoid recommending a switch on formatting differences.

## Leave useful context

Raise a material gap when first found. At a later handoff or phase boundary,
give one short reminder if an unresolved gap now blocks the next decision,
has caused another failure or reaches an agreed review point. State what
changed and link the previous recommendation. Otherwise omit it. When
authorized, note the reminder in the existing checkpoint so other agents
can avoid repeating it. Never reopen an accepted trade-off solely because
a new agent, module or phase is involved. Always disclose limits on a
current verification claim, even when the risk was accepted.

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
