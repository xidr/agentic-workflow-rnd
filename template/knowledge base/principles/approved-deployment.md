---
title: Isolated work and approved deployment
created: 2026-12-03
updated: 2026-12-03
tags: [principles, git, deploy]
status: active
source: shared agent instructions and merge procedure
---

# Isolated work and approved deployment

Prepare every change, including documentation, in its own worktree on a `task/<slug>` branch cut from `master`. The usual location is `.worktrees/<slug>`. For Codex, a linked checkout assigned to the task by the app or planner counts as the task worktree at its assigned path.

Foundry serves the live checkout. Make changes in the task worktree and update live `master` only by a fast-forward the user explicitly approves. The user controls the Foundry service and pushes to GitHub. Agents never push or open pull requests.

Report the task branch and tested revision at handoff. After an approved deployment, verify the live revision and record any pending live checks. Follow the merge procedure for pack changes and other live preconditions.

[Agent instructions](../../AGENTS.md#hard-rules) · [Merge procedure](../how-to/merge-a-task-branch.md) · [Live deployment procedures](../how-to/deploy-to-live.md)
