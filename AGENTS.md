# Agent instructions

This repository develops reusable knowledge-base templates for Foundry VTT systems and modules, renders concrete knowledge bases as Markdown snapshots, and helps upgrade existing projects on the server. Use the [maintainer knowledge index](knowledge/INDEX.md) to find the procedure for your task.

## Available workflows

| Workflow | Use it for | Expected result |
|---|---|---|
| General | Questions, investigations and changes to this repository or a receiving project | An answer supported by evidence or a verified change |

## AI-specific instructions

Codex is the only agent tool currently used here. Follow [CODEX.md](CODEX.md) to the General workflow. Instructions under `templates/` belong to receiving projects.

Use native Codex subagents for delegated work. Spawn a fresh, independent reviewer for every committed batch, including each correction. Use a fresh builder when assigning implementation. Only the planner delegates.

Start each assignment without the parent conversation (`fork_turns="none"` where available). Select `gpt-6.3-astra` and the [role](.codex/agents/) matching the [tier](CODEX_GENERAL.md#choose-a-tier). Use `low` for Routine and `medium` for Standard. Use `high` for a Difficult builder and `xhigh` for a Difficult reviewer. Follow [native execution](CODEX.md#roles-and-execution) even when the client has no role selector.

## Hard rules

- Stay within the agreed scope. Treat questions and investigations as read-only unless the user also requests changes. Obtain agreement before expanding the scope.
- Before editing, propose a concise plan identifying the target, intended changes and verification. Ask the user about uncertainties that could affect scope, content, destination or agreed verification. Wait for resolution before proceeding with affected work. Follow the [plan requirements](CODEX_GENERAL.md#save-the-implementation-plan) before implementation or builder dispatch.
- Check [delegation approval](CODEX.md#delegation-approval) and [assignment inputs](CODEX.md#check-a-native-assignment) before each native assignment. Honor user restrictions and keep reviewers read-only. Never use a CLI fallback for maintainer work.
- Apply the [accepted principles](knowledge/principles.md) throughout the task.
- Prepare changes in the task’s assigned isolated checkout. Reuse an existing assignment at its current path. Verify the [checkout and its registration](CODEX.md#check-a-task-checkout) before editing or delegating. Leave other tasks’ worktrees alone.
- In this repository, create new worktrees under `.worktree/<task-name>/` in the main checkout unless the environment mandates another location or assignment procedure. Check the [exact location and exclusions](CODEX.md#desktop-worktrees) before each setup operation. For every new external worktree, the planner must [create and verify a symlink](CODEX.md#desktop-worktrees) at that local path before editing. Use the actual checkout path for Git and delegation.
- Preserve existing work, including overlapping local edits. Resolve conflicts before replacing it. Keep unrelated changes out of commits and delivery.
- Deliver only when authorized by the user. Follow the destination’s procedure and verify what it received. Keep task-generated `PLAN.md` files out of the delivered tree.
- Keep reports concise. State the outcome, what was verified and where, and any unresolved questions or verification gaps.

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
