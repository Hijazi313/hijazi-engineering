# Hijazi Engineering

Hijazi Engineering is a marketplace of engineering skills for Codex, Claude Code and Cursor.

The **Product Engineering** plugin includes two skills. **Product Feature Planning** helps you decide how a feature should behave. **Task Spec Shaper** turns requirements into clear, testable tickets. Use either skill on its own or combine them when you need both a decision and a draft.

| Request | Skill |
| --- | --- |
| Should managers be allowed to refund a cancelled invoice? | [Product Feature Planning](plugins/product-engineering/skills/product-feature-planning/SKILL.md) |
| Review this bug report or turn an approved rule into tickets. | [Task Spec Shaper](plugins/product-engineering/skills/task-spec-shaper/SKILL.md) |
| Recommend a refund policy and draft implementation tickets. | Plan first, then shape tickets. Keep recommendations separate from approved requirements. |
| What does the refund code currently do? | Neither skill is needed. |

Selection depends on the client and model. [Routing scenarios](evals/routing.md) cover ambiguous requests.
Planning does not authorize implementation. Drafting does not authorize tracker changes.

## Migration

If you installed `planning@hijazi-planning`, disable or uninstall it and remove the old marketplace registration before adding the same repository under its new marketplace ID. Preserve local edits and disable duplicate standalone copies. Install the new plugin below and open a fresh session. Standalone skill names stay the same. If your marketplace already uses `hijazi-engineering`, update its source to `https://github.com/Hijazi313/hijazi-engineering` and keep the same plugin ID.

## What to expect from each skill

### Product Feature Planning

> We want support agents to issue partial refunds. Only managers can issue full refunds today. Can we just add an amount field?

A useful plan should catch a policy question before discussing the schema. Can support issue several partial refunds that add up to the full payment? It should also explain what happens if two agents refund the same balance, or if a payment provider times out.

Simple questions get a short recommendation and a way to check it. Complex plans cover affected users, tradeoffs, risks and testable acceptance criteria. The [planning skill](plugins/product-engineering/skills/product-feature-planning/SKILL.md) targets 100, 250 or 500 words for conversational answers. Requested specifications remain complete.

### Task Spec Shaper

> Draft a ticket for the approved rule that only managers can issue full refunds. We haven’t decided whether support agents can refund the full amount in several steps.

The draft should give QA a testable rule. For example, a support agent’s request to refund the full payment in one transaction is rejected. The ticket should flag cumulative refunds as an open decision and explain which checks depend on it.

The [task skill](plugins/product-engineering/skills/task-spec-shaper/SKILL.md) can also review a bug report for missing reproduction steps, draft a discovery task or split work that teams can deliver independently. A review alone leaves the ticket unchanged.

**Using both skills together** — Ask for a policy recommendation and tickets in the same request. Planning comes first. The drafts keep proposed rules separate from approved ones and carry forward unresolved questions.

## Progressive disclosure

Each skill uses its own `SKILL.md` to select references on demand. A wording change may need none. A refund policy may need several.

### Product Feature Planning references

| Decision | Reference |
| --- | --- |
| Who can act, when, and under which policy? | [Journeys and rules](plugins/product-engineering/skills/product-feature-planning/references/rules.md) |
| Would an external example change the decision? | [External evidence](plugins/product-engineering/skills/product-feature-planning/references/research.md) |
| What must change in the existing system? | [System impact](plugins/product-engineering/skills/product-feature-planning/references/impact.md) |
| What happens if the action fails or repeats? | [Failure and recovery](plugins/product-engineering/skills/product-feature-planning/references/recovery.md) |
| What can engineers build and verify? | [Acceptance and handoff](plugins/product-engineering/skills/product-feature-planning/references/handoff.md) |

### Task Spec Shaper references

| Task | Reference |
| --- | --- |
| Check permissions, authentication or data handling. | [Security and privacy](plugins/product-engineering/skills/task-spec-shaper/references/security-and-privacy.md) |
| Check how people perceive or operate a changed interface. | [Accessibility](plugins/product-engineering/skills/task-spec-shaper/references/accessibility.md) |
| Draft a feature, bug or discovery ticket, or show an example. | [Task templates](plugins/product-engineering/skills/task-spec-shaper/references/task-templates.md) |

Install the **entire skill directory** for each standalone skill. Copying just SKILL.md breaks reference loading. Routing relies on the agent following instructions and having file access. [Check which files it opens](evals/scenarios.md#reference-routing).

## Install

Choose one installation method per client. All methods use the same instructions. No API keys, hooks, MCP servers, or runtime scripts are required by either skill.

### Claude Code

Run in your terminal, then open a new session.

```sh
claude plugin marketplace add Hijazi313/hijazi-engineering
claude plugin install product-engineering@hijazi-engineering
```

Use `/product-engineering:product-feature-planning` or `/product-engineering:task-spec-shaper` followed by your idea. For standalone copies use `/product-feature-planning` or `/task-spec-shaper`.

### Codex desktop (ChatGPT app)

Open **Plugins → Add → Add plugin marketplace**. Enter the following values.

| Field | Value |
| --- | --- |
| Source | `https://github.com/Hijazi313/hijazi-engineering` |
| Git ref | `main` |
| Sparse paths | **Leave completely empty.** |

> [!IMPORTANT]
> Keep **Sparse paths** blank, including when retrying. The CLI uses `product-engineering@hijazi-engineering` to select a plugin. Entering it as a directory filters out the [marketplace manifest](.agents/plugins/marketplace.json).

1. Click **Add marketplace**. Clear any text in the plugin search box.
2. Under **Hijazi Engineering** (the marketplace), open **product-engineering** (the plugin). Choose **Install** if prompted and check that the plugin is enabled.
3. Start a new chat. Type `@` and select **Product Feature Planning** or **Task Spec Shaper**. Try the matching [example above](#what-to-expect-from-each-skill).

**Seeing “marketplace root does not contain a supported manifest”?** Retry with the repository URL above, `main`, and no sparse paths. Use the repository root, without a branch or subfolder in the URL.

**Seeing Hijazi Engineering but no skill in chat?** Check that **product-engineering** is installed and enabled, then try a fresh chat. Adding the marketplace makes its plugins available for installation.

### Codex CLI

Use these commands in a terminal if you prefer the CLI installation method.

```sh
codex plugin marketplace add Hijazi313/hijazi-engineering
codex plugin add product-engineering@hijazi-engineering
codex plugin list -m hijazi-engineering
```

Start a new session and select either skill from the skills menu or use the installed names `$product-engineering:product-feature-planning` or `$product-engineering:task-spec-shaper`. If your client lacks plugin commands, use the standalone method.

### Cursor

For versions with GitHub plugin import, open **Customize → From GitHub Repository**, enter `https://github.com/Hijazi313/hijazi-engineering`, and install **product-engineering**. Otherwise use the standalone project method below. Open a fresh Agent chat and look for `product-feature-planning` or `task-spec-shaper` in the slash menu.

Cursor's documentation now redirects to Grok Build. Menu names may vary by release. This repository includes the Cursor marketplace and plugin manifests.

### Standalone project installation

From your target project, use a POSIX shell. Set `base` to the directory for your client. Codex and recent Cursor releases can share `.agents/skills`. Avoid duplicate copies in directories scanned by the same client.

| Client | Project directory | Personal directory |
| --- | --- | --- |
| Claude Code | `.claude/skills` | `~/.claude/skills` |
| Codex | `.agents/skills` | `~/.agents/skills` |
| Cursor | `.cursor/skills` | `~/.cursor/skills` |

```sh
(
  set -eu
  base=.agents/skills
  skill=product-feature-planning  # Or task-spec-shaper
  dest="$base/$skill"
  tmp=$(mktemp -d)
  trap 'rm -rf "$tmp"' EXIT
  git clone --depth 1 https://github.com/Hijazi313/hijazi-engineering.git "$tmp/src"
  mkdir -p "$base"
  mkdir "$dest"  # Stops if the destination already exists.
  cp -R "$tmp/src/plugins/product-engineering/skills/$skill/." "$dest/"
  cp "$tmp/src/LICENSE" "$dest/"
)
```

Alternatively, copy the desired folder from [skills](plugins/product-engineering/skills) with the [MIT license](LICENSE) into the chosen directory. Keep the folder name intact. For updates, compare your installed copy with the latest folder and preserve local changes.

## Verify and contribute

Run `python3 tests/check.py` with Python 3.9+ and PyYAML installed. It checks both skills, UI metadata, and all plugin paths. Then run the [planning scenarios](evals/scenarios.md) and [cross-skill routing checks](evals/routing.md) in fresh chats. A passing structure check does not verify model behavior.

Start with the [change checklist](CONTRIBUTING.md#change-checklist). Agents should read [AGENTS.md](AGENTS.md). See [CONTRIBUTING.md](CONTRIBUTING.md) for [commit messages](CONTRIBUTING.md#commit-messages), versioning, metadata, reference routing, and the [GOTCHA record format](CONTRIBUTING.md#record-a-gotcha). See the [activation checks](evals/scenarios.md#implicit-activation) and [first recorded case](GOTCHA/product-feature-planning/001-implicit-policy-activation.md).

## Format references

[Agent Skills](https://agentskills.io/specification) · [Claude Code skills](https://code.claude.com/docs/en/skills) · [Claude marketplaces](https://code.claude.com/docs/en/plugin-marketplaces) · [Codex skills](https://developers.openai.com/codex/skills/) · [OpenAI plugins](https://developers.openai.com/codex/plugins/build/) · [Cursor skills](https://cursor.com/docs/context/skills) · [Cursor plugins](https://cursor.com/docs/plugins/building)

[Changelog](CHANGELOG.md) · [MIT License](LICENSE)
