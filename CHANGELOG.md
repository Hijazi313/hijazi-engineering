# Product Engineering 0.8.0 · 2027-01-01

- Spec-Driven Delivery 0.4.0 respects existing workflow ownership, suggests targeted improvements and limits reminders to relevant changes or agreed reviews. No migration required.
- If using the preview activation map, refresh its opening paragraph to account for overlapping skills.

# Product Engineering 0.7.0 (PR preview) · 2027-01-01

- Spec-Driven Delivery 0.3.0 checks relevant scope on entry and resume. It reuses prior decisions and revisits affected assumptions when evidence changes or an agreed review is due.
- Added an optional [project activation map](examples/project/AGENTS.md) for all three skills. No migration, scheduled task or additional tracker is required.

# Product Engineering 0.6.0 · 2026-12-31

- Added [Google Antigravity installation from GitHub](README.md#google-antigravity) for all three existing skills. Skill versions are unchanged. No migration is required. Disable duplicate standalone copies before enabling the plugin.

# Product Engineering 0.5.0 · 2026-12-31

- Expanded Spec-Driven Delivery 0.2.0 with convention assessment, coordination, fresh-session prompts and six optional templates. Existing issue trackers and approved project decisions remain authoritative within their scope.
- If testing the 0.4.0 preview, refresh the whole plugin or standalone skill folder to include the new routes. No project migration is required.

# Product Engineering 0.4.0 (PR preview) · 2026-12-31

- Added [Spec-Driven Delivery](README.md#spec-driven-delivery) 0.1.0 for phase planning, readiness checks and evidence-based handoffs.
- Existing skill versions and installation paths are unchanged. Enable only one copy if your project already provides the same skill name.

# Product Engineering 0.3.1 · 2026-12-31

- Updated [installation instructions](README.md#install) and the repository URL in Product Feature Planning 0.2.3 and Task Spec Shaper 1.2.3 after the rename to `Hijazi313/hijazi-engineering`.
- The marketplace ID, plugin ID, skill names and routing rules are unchanged from 0.3.0.

# Product Engineering 0.3.0 · 2026-12-31

- **Breaking installation change** — Replace `planning@hijazi-planning` with
  `product-engineering@hijazi-engineering`. See [migration](README.md#migration).
- Product Feature Planning 0.2.2 clarifies ticket boundaries. Its planning workflow and references are unchanged.
- Task Spec Shaper 1.2.2 distinguishes task preparation from policy decisions and preserves open questions during handoff.
- Added MIT licensing, independent skill versions, packaging checks and [routing scenarios](evals/routing.md).
