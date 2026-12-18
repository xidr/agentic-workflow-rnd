---
title: "Verify worktree identity before each operation"
date: 2026-12-18
status: accepted
---

# Verify worktree identity before each operation

## Context

A copied Git pointer can report the expected root, branch and HEAD while borrowing another checkout's index. Short status can omit ignored directories and untracked evidence. A link can be replaced with another one pointing to the same target.

## Decision

On 2026-12-18 the user authorized B3 of the maintainer plan at `8fb6d0a`. Retain the [local default](2026-12-07-project-local-worktrees.md), [host requirements](2026-12-12-worktree-requirements.md) and [external shortcut](2026-12-15-worktree-symlinks.md). Recheck the relevant paths, registration and pending effects before each operation. Inspect collisions before delivery. Bind cleanup to the original link and a confirmed removal.

## Alternatives considered

One check at setup misses later changes. A root and HEAD comparison misses copied pointers. Relying on Git to reject every overwrite would leave ignored local work at risk.

## Consequences

The [read-only checker](../../tools/maintainer_checkout.py) covers ordinary local Git worktrees with an active private directory and the repository's tracked ignore file. It cannot confirm host assignment, protect against concurrent changes, approve a merge or establish that a task is finished. The planner verifies those separately.

## Related knowledge

[Setup](../../CODEX.md#desktop-worktrees) · [Delivery and release](../how-to/merge-a-task-branch.md) · [Rehearsal](../how-to/verify-a-knowledge-base-change.md#check-maintainer-worktrees) · [Isolate changes](../principles.md#isolate-changes-and-control-delivery)

[Maintainer decisions](INDEX.md) · [How to record a decision](../how-to/write-knowledge-notes.md#record-a-maintainer-decision)
