---
title: "Use separate Foundry workflows and CLI delegation"
date: 2026-12-12
status: accepted
---

# Use separate Foundry workflows and CLI delegation

## Context

At `c0d5b94`, the generalized template placed feature planning and tool settings in one file. Its CLI launcher read builder and reviewer instructions from native agent files. Removing those files alone would break all delegated work. Those roles also refused assigned branches outside `task/`.

## Decision

On 2026-12-12 the user requested CLI-only delegation, a separate Architect workflow alongside the Planner workflow, and checkout verification like the maintainer repository’s. Keep [project rules](../../templates/foundry/generalized/AGENTS.md) separate from [Codex execution](../../templates/foundry/generalized/CODEX.md). The user still works with a planner and, when needed, a separate interactive architect. Delegates verify the assigned linked worktree and exact branch regardless of naming convention.

This extends the [instruction structure](2026-12-12-agent-and-workflow-instructions.md) to the shared Foundry template. The [maintainer CLI decision](2026-12-13-maintainer-cli-roles.md) covered the template repository itself. Maintainer roles and the [interactive chat thresholds](2026-12-13-main-chat-compaction.md) stay unchanged.

The [architecture delegation decision](2026-12-12-foundry-architecture.md) extends these CLI roles to the separate Foundry architect. The checkout and CLI requirements still apply.

[Separate coordinator chats](2026-12-13-architect-chat.md) clarifies how the user starts the architect workflow and carries messages between chats. Builder and reviewer delegation remains CLI-only.

## Alternatives considered

Keeping native delegation would require two permission models and a workflow choice for each feature. Removing the separate architect would lose the user’s dedicated session for decisions about ownership, contracts and migration.

## Consequences

Each CLI role carries its instructions and settings in a single profile. The launcher, profiles and workflow files must be adopted together. Existing projects need to reconcile local role instructions before retiring obsolete files. The [upgrade steps](../../templates/foundry/generalized/SETUP.md#upgrade-an-existing-package) cover that transition.

## Related knowledge

[Planner](../../templates/foundry/generalized/CODEX_PLANNER.md) · [Architect](../../templates/foundry/generalized/CODEX_ARCHITECT.md) · [Role checks](../how-to/verify-a-knowledge-base-change.md#check-codex-roles) · [Installed environment](../principles.md#design-and-verify-templates-for-their-installed-environment)

[Maintainer decisions](INDEX.md) · [How to record a decision](../how-to/write-knowledge-notes.md#record-a-maintainer-decision)
