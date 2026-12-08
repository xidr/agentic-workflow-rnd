# Repository layout

The repository has two audiences. A maintainer starts at the [root agent instructions](../../AGENTS.md) and the [maintainer knowledge index](../INDEX.md). A receiving project starts at the [agent instructions supplied by the template](../../templates/foundry/generalized/AGENTS.md) and its [starter knowledge index](../../templates/foundry/generalized/knowledge%20base/INDEX.md).

| If the change should affect… | Edit here |
|---|---|
| How maintainers run a task or use their Codex roles | Root `AGENTS.md` or `.codex/` |
| What maintainers know about templates, snapshots, and upgrades | `knowledge/` |
| Files shared by all Foundry installations | `templates/foundry/generalized/`, including its own `.codex/` and `knowledge base/` |
| Guidance specific to a package kind | `templates/foundry/system/` or `templates/foundry/module/`. Install the selected files beside the shared base using [Assemble a Foundry template](../how-to/assemble-a-foundry-template.md). |
| The handbook shared across a server’s modules | [Shared-module setup](../../templates/foundry/shared-module/SETUP.md) owns the selection of reusable pages. The [handbook index](../../templates/foundry/shared-module/INDEX.md) owns navigation in the assembled copy. |
| One existing project’s knowledge or local decisions | That project’s assigned checkout |

A snapshot captures a named source at a point in time. Record the scope and destination paths when rendering it. During an upgrade, compare those paths and note contents with the target’s existing structure. [Snapshot template](../templates/knowledge-base-snapshot.md) · [Upgrade procedure](../how-to/upgrade-a-project-knowledge-base.md)
