# Agent instructions

This repository develops reusable knowledge-base templates for Foundry VTT systems and modules, renders concrete knowledge bases as Markdown snapshots, and helps upgrade existing projects on the server. Use the [maintainer knowledge index](knowledge/INDEX.md) to find the procedure for your task.

## Available workflows

| Workflow | Use it for | Expected result |
|---|---|---|
| General | Questions, investigations and changes to this repository or a receiving project | An answer supported by evidence or a verified change |

## AI-specific instructions

Codex is the only agent tool currently used here. Follow [CODEX.md](CODEX.md) to the General workflow. Instructions under `templates/` belong to receiving projects.

## Hard rules

- Before editing any file, propose a concise plan naming the target, intended changes, and verification. Ask the user about any uncertainty that could change the scope, content, or destination. Wait for their answer before editing when a question is open.
- Apply the [accepted principles](knowledge/principles.md) when planning, implementing, and reviewing.
- Create new task worktrees under `.worktree/<task-name>/` in this repository’s main checkout. If the task already has an assigned worktree, reuse it at its existing path. Verify the checkout root and branch before editing. Leave other tasks’ worktrees alone.
- Keep `PLAN.md` out of the delivered tree.
- Keep reports concise. State what changed, what you verified, and anything that needs a decision or check.

## Repository layout

| Location | Purpose |
|---|---|
| `knowledge/how-to/` | [Assemble](knowledge/how-to/assemble-a-foundry-template.md) or [modify](knowledge/how-to/modify-a-template.md) a template, [render a snapshot](knowledge/how-to/render-a-knowledge-base-snapshot.md) or [upgrade a project](knowledge/how-to/upgrade-a-project-knowledge-base.md). |
| `knowledge/principles.md` | Standing rules and their acceptance status. |
| [`knowledge/decisions/`](knowledge/decisions/INDEX.md) | Significant maintainer choices and their reasoning. [Record a decision](knowledge/how-to/write-knowledge-notes.md#record-a-maintainer-decision). |
| `knowledge/topics/` | How this repository works and where to find concrete knowledge bases on the server. |
| `knowledge/templates/` | Starting points for records produced while working in this repository. |
| `templates/foundry/generalized/` | Shared agent instructions, roles and starter knowledge base for all Foundry packages. |
| `templates/foundry/system/` and `templates/foundry/module/` | Package-specific setup, starting pages and smoke checklists. |
