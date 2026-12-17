---
title: Link external worktrees from the main checkout
date: 2026-12-15
status: accepted
---

# Link external worktrees from the main checkout

## Context

The [project-local default](2026-12-07-project-local-worktrees.md) lets maintainers browse tasks in the IDE. Desktop requires a separate directory. On 2026-12-15 only four of this repository’s 22 external worktrees had links under `.worktree/`.

## Decision

On 2026-12-15 the user approved [local symlinks](../../AGENTS.md#hard-rules) for new external worktrees in this repository and a one-time backfill of the 18 missing links. The [environment requirements](2026-12-12-worktree-requirements.md) still govern the real checkout and its assignment.

The user also requested this rule for the [generalized Foundry template](../../templates/foundry/generalized/AGENTS.md#hard-rules) on 2026-12-15. Either coordinator can prepare a checkout there. The [setup guide](../../templates/foundry/generalized/SETUP.md#upgrade-an-existing-package) asks maintainers to preserve local paths and exclude links from served content and releases. The backfill applies only to the maintainer repository.

## Alternatives considered

Moving the checkout would break Desktop’s location requirement. Relying on occasional manual links left most tasks out of the project tree.

## Consequences

The IDE can follow an ignored link to the same files the planner and delegates use. Each link belongs to the local machine and needs cleanup when its checkout is released. Existing names can conflict, so the planner verifies the destination before using or removing a link.

## Related knowledge

[Foundry setup checks](2026-12-17-foundry-checkout-safety.md) · [Create and verify the link](../../CODEX.md#desktop-worktrees) · [Release a worktree](../how-to/merge-a-task-branch.md#release-a-worktree) · [Isolate changes and control delivery](../principles.md#isolate-changes-and-control-delivery)

[Maintainer decisions](INDEX.md) · [How to record a decision](../how-to/write-knowledge-notes.md#record-a-maintainer-decision)
