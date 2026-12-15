---
title: "Honor required worktree locations and assignment procedures"
date: 2026-12-12
status: accepted
---

# Honor required worktree locations and assignment procedures

## Context

The [project-local default](2026-12-07-project-local-worktrees.md) keeps task files visible in the project IDE. In this Codex Desktop session, new worktrees must live outside the main checkout and be attached to the chat.

## Decision

On 2026-12-12 the user approved the revised [hard rules](../../AGENTS.md#hard-rules) after review. For new worktrees in this repository, follow any mandatory environment requirements for location or assignment. This replaces only the unconditional location requirement. Keep the project-local default otherwise and reuse existing assignments at their current paths.

The [local symlink decision](2026-12-15-worktree-symlinks.md) adds an IDE shortcut for new external worktrees. The location and assignment requirements still apply.

## Alternatives considered

Always requiring a project-local path would block new tasks in this Desktop environment. Leaving every location to the agent would lose predictable placement for maintainers who browse worktrees in the IDE.

## Consequences

A task may live outside the main checkout. Use the assignment to identify the worktree and verify its root and branch before editing. The [Desktop instructions](../../CODEX.md#desktop-worktrees) describe how to associate a new checkout with its chat.

## Related knowledge

[Isolate changes and control delivery](../principles.md#isolate-changes-and-control-delivery) · [Merge a task branch](../how-to/merge-a-task-branch.md)

[Maintainer decisions](INDEX.md) · [How to record a decision](../how-to/write-knowledge-notes.md#record-a-maintainer-decision)
