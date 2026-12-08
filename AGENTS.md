# Agent instructions

This repository develops reusable knowledge-base templates for Foundry VTT systems and modules, renders a concrete knowledge base as a Markdown snapshot, and helps upgrade existing projects on the server. Start at the [knowledge index](knowledge/INDEX.md).

## Hard rules

- Before editing any file, propose a concise plan naming the target, intended changes, and verification. Ask the user about any uncertainty that could change the scope, content, or destination. Wait for their answer before editing when a question is open.
- Apply the [accepted principles](knowledge/principles.md) when planning, implementing, and reviewing.
- Create new task worktrees under `.worktree/<task-name>/` in this repository’s main checkout. If the task already has an assigned worktree, reuse it at its existing path. Verify the checkout root and branch before editing. Leave other tasks’ worktrees alone.
- Keep `PLAN.md` out of the delivered tree.
- Keep reports concise. State what changed, what you verified, and anything that needs a decision or check.

## Codex workflow

Codex is the only agent tool used here. The main session acts as planner. It establishes the scope with the user and identifies the checks that demonstrate completion. When a task uses a builder or reviewer, give them the checkout path, branch, scope, and expected result. The builder implements and verifies the assigned change. The reviewer independently checks it against the request. Role configurations for this repository live in `.codex/`.

## Repository layout

| Location | Purpose |
|---|---|
| `knowledge/how-to/` | Procedures for maintaining templates and upgrading receiving projects. |
| `knowledge/principles.md` | Standing rules and their acceptance status. |
| `knowledge/topics/` | How this repository works and where to find concrete knowledge bases on the server. |
| `knowledge/templates/` | Starting points for records produced while working in this repository. |
| `templates/foundry/generalized/` | Shared agent instructions, roles and starter knowledge base for all Foundry packages. |
| `templates/foundry/system/` and `templates/foundry/module/` | Package-specific setup, starting pages and smoke checklists. |
| `templates/foundry/shared-module/` | Setup and index for the handbook shared by modules on one server. |

## Procedures

- [Assemble a Foundry template](knowledge/how-to/assemble-a-foundry-template.md)
- [Modify a template](knowledge/how-to/modify-a-template.md)
- [Upgrade another project’s knowledge base](knowledge/how-to/upgrade-a-project-knowledge-base.md)
