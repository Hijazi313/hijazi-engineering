# Working on Hijazi Engineering

These instructions apply to repository maintenance. Keep contributor instructions and evaluation evidence outside installed skills.

1. Read [CONTRIBUTING.md](CONTRIBUTING.md) and its [change checklist](CONTRIBUTING.md#change-checklist). For analysis-only requests, report findings without editing.
2. Inspect the current branch, starting commit and uncommitted changes. For GitHub API work, capture the target branch SHA. Identify the affected plugin, skill, neighboring routes and relevant evidence before proposing changes.
3. State the intended outcome, files that must change together and checks. Use the smallest applicable checklist rows. A field report alone does not authorize a behavior change.
4. Keep one source of truth. Link related records, preserve earlier observations and avoid copying project-specific rules into shared skills. Sanitize evidence before writing it.
5. Follow [validation and submission](CONTRIBUTING.md#validate-and-submit). Review the complete diff, including new files. If another contributor changed the base, reconcile their work and repeat affected checks. Never overwrite unrelated changes or force-push to resolve a conflict.
6. Use [Conventional Commits](CONTRIBUTING.md#commit-messages). Report what changed, checks actually run, pending evidence and publication status. Distinguish a local edit, an open pull request and a verified remote commit.

For projects adopting Product Engineering, use the [project activation map](examples/project/AGENTS.md).
Keep it aligned with skill selection and handoffs when those change. Its routes apply to adopting projects.
