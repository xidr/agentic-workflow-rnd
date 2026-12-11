# Agent instructions

This repository develops reusable knowledge-base templates for Foundry VTT systems and modules, renders a concrete knowledge base as a Markdown snapshot, and helps upgrade existing projects on the server. Start at the [knowledge index](knowledge/INDEX.md).

## Hard rules

- Before editing any file, propose a concise plan naming the target, intended changes, and verification. Ask the user about any uncertainty that could change the scope, content, or destination. Wait for their answer before editing when a question is open.
- Apply the [accepted principles](knowledge/principles.md) when planning, implementing, and reviewing.
- Create new task worktrees under `.worktree/<task-name>/` in this repository’s main checkout. If the task already has an assigned worktree, reuse it at its existing path. Verify the checkout root and branch before editing. Leave other tasks’ worktrees alone.
- Keep `PLAN.md` out of the delivered tree.
- Keep reports concise. State what changed, what you verified, and anything that needs a decision or check.

## Codex workflow

Codex is the only agent tool used here. The main session acts as planner, agrees on scope with the user and identifies the checks that demonstrate completion. Use a separate architect chat for design questions when requested.

For delegated work, supply the absolute checkout, branch, scope, expected result and checks. The builder implements and verifies the assignment. After each committed batch, choose the reviewer tier independently of the builder tier and diff size. Give the reviewer the revision immediately before the batch, the tested commit, the risk to investigate, affected readers or projects and check results. The reviewer independently checks that diff against the request.

| Tier | Choose a builder for | Choose a reviewer when |
|---|---|---|
| Routine | A local edit with a clear precedent | A direct check covers a local change. |
| Standard | Coordinated edits across notes or templates | Several entry points or installed files must agree. |
| Difficult | Design, migration or compatibility work | A change could break shared workflows, permissions or existing installations. |

From the verified checkout, run `python3 .codex/run-role.py <role> '<brief>'` with Python 3.11 or later and Codex CLI on PATH. Use `architect` for an interactive chat. For a batch, use `builder-standard` or `reviewer-standard`, substituting the selected tier. CLI builders use workspace-write and CLI reviewers run read-only. Native builders and reviewers use the same role names and inherit parent permissions. For enforced read-only native review, start from a read-only parent.

## Repository layout

| Location | Purpose |
|---|---|
| `knowledge/how-to/` | Procedures for maintaining templates and upgrading receiving projects. |
| `knowledge/principles.md` | Standing rules and their acceptance status. |
| `knowledge/topics/` | How this repository works and where to find concrete knowledge bases on the server. |
| `knowledge/templates/` | Starting points for records produced while working in this repository. |
| `templates/foundry/generalized/` | Shared agent instructions, roles and starter knowledge base for all Foundry packages. |
| `templates/foundry/system/` and `templates/foundry/module/` | Package-specific setup, starting pages and smoke checklists. |

## Procedures

- [Assemble a Foundry template](knowledge/how-to/assemble-a-foundry-template.md)
- [Modify a template](knowledge/how-to/modify-a-template.md)
- [Upgrade another project’s knowledge base](knowledge/how-to/upgrade-a-project-knowledge-base.md)
