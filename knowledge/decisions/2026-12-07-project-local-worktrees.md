---
title: "Keep new task worktrees under the main checkout"
date: 2026-12-07
status: replaced in part
---

# Keep new task worktrees under the main checkout

## Context

Maintainers want to browse task files in the IDE alongside the main project. Some tasks already have an assigned checkout.

## Decision

Use `.worktree/<task-name>/` under the main checkout for new task worktrees. Commit `41f1ed3` adopted this location and retained the existing rule to reuse an assigned checkout at its original path.

The [environment exception](2026-12-12-worktree-requirements.md) replaces the location requirement only where the environment mandates a different location or assignment procedure. The project-local default and reuse of assigned checkouts still apply.

## Alternatives considered

The previous rule required isolation and left the location of new worktrees open. That flexibility can make them harder to find in the IDE.

## Consequences

New worktrees have a predictable location. The directory alone cannot identify the active task, so the assigned root and branch still matter.

## Related knowledge

[Worktree rules](../../AGENTS.md#hard-rules) · [Prepare the checkout](../../CODEX_GENERAL.md#plan-and-implement-a-change) · [Isolate changes](../principles.md#isolate-changes-and-control-delivery)

[Maintainer decisions](INDEX.md) · [How to record a decision](../how-to/write-knowledge-notes.md#record-a-maintainer-decision)
