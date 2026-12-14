# Repository layout

The repository [separates maintainer guidance from distributed templates](../decisions/2026-12-07-separate-maintainer-guidance.md). A maintainer starts at the [root agent instructions](../../AGENTS.md) and the [maintainer knowledge index](../INDEX.md). A receiving project starts at the [agent instructions supplied by the template](../../templates/foundry/generalized/AGENTS.md) and its [starter knowledge index](../../templates/foundry/generalized/knowledge%20base/INDEX.md).

| If the change should affect… | Edit here |
|---|---|
| Repository rules and available workflows for all agents | [AGENTS.md](../../AGENTS.md) |
| Maintainer roles, native delegation and session handoffs | [CODEX.md](../../CODEX.md) |
| How Codex plans, implements, reviews and delivers maintainer work | [CODEX_GENERAL.md](../../CODEX_GENERAL.md) |
| Maintainer chat defaults and native agent profiles | [`.codex/`](../../.codex/) |
| What maintainers know about templates, snapshots, and upgrades | `knowledge/` |
| Why maintainers chose or changed an approach | [Maintainer decisions](../decisions/INDEX.md) · [Record a decision](../how-to/write-knowledge-notes.md#record-a-maintainer-decision) |
| Files shared by all Foundry installations | `templates/foundry/generalized/`, including its own `.codex/` and `knowledge base/` |
| Guidance specific to a package kind | `templates/foundry/system/` or `templates/foundry/module/`. Install the selected files beside the shared base using [Assemble a Foundry template](../how-to/assemble-a-foundry-template.md). |
| One existing project’s knowledge or local decisions | That project’s assigned checkout |

See [why repository rules, Codex instructions and workflows have separate files](../decisions/2026-12-12-agent-and-workflow-instructions.md).

A snapshot captures a named source at a point in time. Record the scope and destination paths when rendering it. During an upgrade, compare those paths and note contents with the target’s existing structure. [Snapshot template](../templates/knowledge-base-snapshot.md) · [Upgrade procedure](../how-to/upgrade-a-project-knowledge-base.md)
