# Contributing to Hijazi Engineering

For a behavior change, start with a minimal prompt, the expected behavior and a nearby case where the guidance should **not** apply. Agents should start with [AGENTS.md](AGENTS.md).

## Change checklist

Apply every relevant row. A change is ready when its companion files and checks are accounted for. Keep unrelated work separate.

| Change | Primary location | Complete the change |
| --- | --- | --- |
| Field report | [Run history](evals/runs/) | Follow [record a run](#record-a-run). Link an existing scenario or add a reusable case if coverage is missing. |
| Distinct failure or recurrence | [GOTCHA](GOTCHA/) | Search existing patterns first. Link the run and regression case. Append evidence to a match. |
| Single-skill behavior | [Planning scenarios](evals/scenarios.md) or `evals/<skill>.md` for another skill | Include expected observable outcomes, a negative control and any required fixture. Link the suite from the README when adding one. |
| Skill selection or handoff | [Routing scenarios](evals/routing.md) | Cover the intended skill, the nearest competing request and mixed use where applicable. Check both sides of a handoff. |
| New or changed skill | `plugins/<plugin>/skills/<skill>/` | Inspect adjacent skills for overlap. Align SKILL.md, agents/openai.yaml, reference routes, examples and tests. Show how to invoke a new skill in README.md. |
| New or changed plugin | `plugins/<plugin>/` | Keep plugin.json, .claude-plugin/plugin.json and .cursor-plugin/plugin.json aligned. Check LICENSE, installation and discovery. Update all three marketplace entries when registration changes. |
| Any packaged edit | Changed skill metadata and containing plugin manifests | Apply [versioning](#versioning-and-metadata), update [CHANGELOG.md](CHANGELOG.md) and document migration for breaking changes. |
| Contributor guidance or validation | CONTRIBUTING.md, AGENTS.md or [tests/check.py](tests/check.py) | Keep policy here, entry instructions in AGENTS.md and deterministic checks in tests. Exercise both accepted and rejected examples for a changed check. |

For Product Engineering, mirror the portable manifest in the repository-level [Antigravity manifest](.antigravity-plugin/plugin.json) and point `skills` to the canonical skill directory. This direct install covers only Product Engineering. For packaging changes, run `agy plugin validate .` when available and check [installed skill discovery](README.md#google-antigravity). Report any untested steps.

The marketplace files are [Codex](.agents/plugins/marketplace.json), [Claude Code](.claude-plugin/marketplace.json) and [Cursor](.cursor-plugin/marketplace.json). Add a plugin for a separately installable collection. Add a skill for a distinct user request and deliverable. Extend a reference when only conditional guidance changes.

## Client compatibility

Keep skills client-independent. Put platform-specific requirements in manifests, installation documentation and compatibility tests. Add client-specific behavior to a skill only when a reproducible limitation requires it. Record the failing scenario and the expected result before changing the skill.

Keep shared repository instructions in [AGENTS.md](AGENTS.md). [CLAUDE.md](CLAUDE.md) imports them with `@AGENTS.md`. Add only Claude Code-specific instructions below the import.

## Where to make a change

| Symptom | First place to inspect |
| --- | --- |
| Skill missing from the client | Marketplace, plugin manifest, installation and enablement |
| Wrong skill selected or a useful skill missed | Descriptions in the affected skill and its nearest neighbor |
| Right skill, wrong references | Routing table and matching load conditions |
| Right files, poor decision | Relevant reference or shared guidance |
| Installation confusion | README and the affected client's steps |

Keep one canonical copy per skill under `plugins/<plugin>/skills/<skill>/`. Register each plugin in all three marketplace manifests. Include the root LICENSE in each plugin. Test selection against neighboring skills with [routing scenarios](evals/routing.md). Keep the entry file within the existing 500-word check, including frontmatter. Preserve the planning boundary. A planning question alone never authorizes implementation.

For a new reference, give it one direct relative link in the routing table, a precise trigger, a matching **Load when** statement and an explicit **Skip** case. Avoid chains between references. Add a targeted scenario and a mixed scenario. Keep incident records and test answers outside the installed package.

## Record a run

1. Save one sanitized account per execution under `evals/runs/YYYY-MM/DD-short-topic.md` using the [standalone add-ons example](evals/runs/2026-12/31-standalone-add-ons.md). Use a unique suffix for a separate same-day run. For additional evidence from the same execution, append a dated note and retain the original.
2. Record the sanitized prompt or label it a summary. Include client, model, versions, session continuity, relevant preloads, explicit interventions and evidence source. Distinguish traces, self-reports and hypotheses. Mark missing facts unknown.
3. Score selection, reference reads, application of guidance and outcome separately. Record successes, misses, handoffs and side effects. A file read alone cannot establish application. Capture the observable requirement that triggered each disputed reference.
4. Map the run to existing scenarios without counting an informal session as a controlled trial. Cross-link related incidents. Keep successful runs even when there is no GOTCHA. Keep project-only failures in their owning project.
5. Apply the privacy rules below to all records. If details cannot be shared safely, omit them and state the evidence limit.

Use `GOTCHA/<skill>/` for a failure owned by one skill and `GOTCHA/marketplace/` for cross-skill selection, sequencing or shared packaging. A single trial can support several findings but counts once. Recheck repository-wide IDs and filenames against the latest branch before publishing.

## Record a GOTCHA

Use one file per distinct failure pattern in `GOTCHA/<skill-or-marketplace>/NNN-short-kebab-title.md`. Pick the next available repository-wide three-digit ID, starting at 001. Search existing cases first. Append dated evidence for repeats and reopen verified cases if they regress. Keep the original observation intact.

Use [001](GOTCHA/product-feature-planning/001-implicit-policy-activation.md) as a worked example. Copy this template and replace placeholders. Omit candidate_version until a fix exists.

```markdown
---
id: "NNN"
recorded_at: "YYYY-MM-DD"
affected_version: "X.Y.Z"
candidate_version: "X.Y.Z"
client: "Client and build if known"
category: "activation"
severity: "medium"
status: "open"
---

# Short failure description

**Trigger** — Smallest sanitized prompt and relevant setup.
**Expected** — Observable action or result.
**Observed** — Actual behavior, including files read if known.
**Evidence** — Trace, reproduction count or labeled self-report.
**Impact** — Consequence and affected decision.
**Hypothesis** — Suspected cause and uncertainty.
**Change** — Smallest proposed or applied correction.
**Verification** — Link regression cases and record dated results.
```

- **Category** — Choose activation, routing, reasoning, output or packaging based on the earliest observed failure.
- **Severity** — High for consequential risk or blocked use, medium for a materially worse decision requiring rework, low for minor friction. Distinguish potential harm from observed harm.
- **Status** — Use open for investigation, pending-verification after a candidate fix, verified after confirming the affected behavior and a nearby negative case in fresh sessions. Use deferred with a reason and review condition.
- **Privacy** — Remove secrets, customer identifiers, private code, local paths and internal links. Summarize evidence. Never publish raw conversations or screenshots by default.

A single consequential incident can justify a focused fix. For low-impact reports, look for recurrence before adding permanent instructions. Record the failure even when the cause is unknown.

## Versioning and metadata

Use [Semantic Versioning](https://semver.org/). The compatibility contract includes plugin and skill identifiers, installation paths, intended scope, authorization boundaries and documented deliverables. Exact prose can vary.

| Change | Version example |
| --- | --- |
| Correct a missed activation within existing scope or fix a broken route | Patch, 0.2.0 → 0.2.1 |
| Add a compatible planning capability or new user-facing workflow | Minor, 0.2.1 → 0.3.0 |
| Rename an invocation or remove a supported workflow after stability | Major, 1.4.2 → 2.0.0 |
| Documentation, tests or incident logs alone | No package bump |

During 0.x development, use a minor bump for breaking changes and explain migration steps. Reserve 1.0.0 for the first stable contract. Choose the highest applicable change per release and reset lower components. Never reuse a released version for different package contents.

Version each skill independently. Bump metadata.version for changed skills only. Bump the containing plugin for every packaged change using the highest applicable impact on its users. Keep the portable, Claude Code and Cursor plugin manifests identical. A packaging-only change leaves skill versions intact. Record the release and migration in [CHANGELOG.md](CHANGELOG.md).

Follow the [Agent Skills metadata format](https://agentskills.io/specification). Quote string values, including dates and versions. Preserve the original author and created_at. Set updated_at to the package revision date (YYYY-MM-DD, Asia/Karachi). Keep repository canonical and tags a comma-separated string. Metadata describes the package. Put selection criteria in the description.

## Commit messages

Use [Conventional Commits](https://www.conventionalcommits.org/en/v1.0.0/) for every new commit, including squash commits. Write `type(scope): summary` or `type: summary` when no scope is needed. Use an imperative verb and describe the change. Choose a scope that identifies the affected skill, plugin or repository area.

- `docs: explain both product engineering skills`
- `fix(task-spec-shaper): preserve unresolved decisions in ticket drafts`
- `test(routing): cover mixed policy and ticket requests`
- `feat(product-engineering): add a requirements review skill`

For a breaking change, add `!` before the colon and explain the migration in a `BREAKING CHANGE:` footer. Apply the versioning rules above to the affected packages.

## Validate and submit

- [ ] Compare the complete change with the applicable checklist rows. Check new files, links and the staged diff for accidental edits, private information and whitespace errors.
- [ ] Run `python3 tests/check.py` from the repository root with Python 3.9+ and PyYAML. For a Git checkout, use `python3 tests/check.py --base <starting-commit>` to also compare the current working files with the recorded revision. For a branch, use the merge base with the target branch. Without Git history, compare the same package versions and changelog against the original snapshot manually.
- [ ] For package changes, compare installed files with source and check discovery. For behavior changes, run affected scenarios and nearby negative cases in fresh chats. Keep expected answers out of test chats. Repeat inconsistent cases three times. For documentation-only changes, check examples and links.
- [ ] Record client, model, versions, trial counts and evidence for behavioral results. Separate selection, reads, application and outcome. Exclude unknowns from rates. Mark a GOTCHA verified only with evidence from the affected and negative cases.
- [ ] Recheck the target revision before publication. Resolve concurrent edits, duplicate IDs and release version collisions. Rerun affected checks against the reconciled result.
- [ ] In the pull request or handoff, state the result, affected files, version rationale, related records, checks run, unverified clients and migration steps where relevant. If a check is blocked, explain why and what remains unverified. After publishing, verify the intended changes on the target branch.
