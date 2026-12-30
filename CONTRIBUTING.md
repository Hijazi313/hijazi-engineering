# Contributing to Hijazi Engineering

Start with a decision the skill mishandles or a capability users need. Include a minimal prompt, the expected behavior and a case where the new guidance should **not** apply.

## Where to make a change

| Symptom | First place to inspect |
| --- | --- |
| Skill missing from the client | Marketplace, plugin manifest, installation and enablement |
| Wrong skill selected or a useful skill missed | Name and description in [SKILL.md](plugins/product-engineering/skills/product-feature-planning/SKILL.md) |
| Right skill, wrong references | Routing table and matching load conditions |
| Right files, poor decision | Relevant reference or shared guidance |
| Installation confusion | README and the affected client's steps |

Keep one canonical copy per skill under `plugins/<plugin>/skills/<skill>/`. Register each plugin in all three marketplace manifests. Include the root LICENSE in each plugin. Test selection against neighboring skills with [routing scenarios](evals/routing.md). Keep the entry file within the existing 500-word check, including frontmatter. Preserve the planning boundary. A planning question alone never authorizes implementation.

For a new reference, give it one direct relative link in the routing table, a precise trigger, a matching **Load when** statement and an explicit **Skip** case. Avoid chains between references. Add a targeted scenario and a mixed scenario. Keep incident records and test answers outside the installed package.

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

1. Run `python3 tests/check.py` from the repository root with Python 3.9+ and PyYAML. Check related links and compare installed files with the source for packaging changes.
2. Run the affected [scenarios](evals/scenarios.md) and a nearby negative example. Use fresh chats for each activation attempt. Never preload the skill or reveal expected files. Repeat inconsistent cases three times.
3. Report client, model, installed version, trial counts and evidence. Separate selection, reference reads and outcome quality. Record misses and unnecessary selections. Exclude unknowns from rates and report them separately.
4. In the pull request, summarize the decision, version rationale, linked incidents, checks run, unverified clients and any migration. Mark a GOTCHA verified only after behavioral evidence supports it.
