---
title: "Scope delegation approval to the task"
date: 2026-12-12
status: replaced in part
---

# Scope delegation approval to the task

## Context

During the architecture work delivered at `b6d392e`, the user had approved sharing a design for review. Automatic approval review blocked a later CLI launch that would also share implementation diffs and verification results. One explicit approval for that task’s implementation and corrective reviews then covered six launches.

## Decision

On 2026-12-12 the user approved applying scoped delegation approval to this repository and the generalized Foundry template. The coordinator checks permission before launching a role. The user can authorize the expected work with the plan or separately for an earlier assignment. A change of task, recipient, role or material requires checking what the user actually covered.

[Standing CLI authorization](2026-12-13-standing-delegation.md) replaces the task-only default for covered builders and reviewers. Checks before launch, limits on sharing, task-specific exceptions and handling of blocked launches still apply.

[Native maintainer delegation](2026-12-14-maintainer-native-agents.md) retires the remaining maintainer CLI procedure. [Native Foundry delegation](2026-12-14-foundry-native-agents.md) retires the Foundry CLI procedure. Both workflows retain task boundaries and checks for restrictions.

## Alternatives considered

Asking at each launch repeats decisions during corrections. Blanket permission could expose material the user never considered. Changing the reviewer profile would take effect too late to address a blocked launch.

## Consequences

The [maintainer instructions](../../CODEX.md#delegation-approval) and [installed instructions](../../templates/foundry/generalized/CODEX.md#delegation-approval) each own their local procedure. [Check both routes](../how-to/verify-a-knowledge-base-change.md#check-delegation-approval) when the defaults change. Existing projects retain their own restrictions. Host controls and separate approvals for changes and delivery still apply.

## Related knowledge

[Disclosure boundaries](../principles.md#respect-trust-permission-and-disclosure-boundaries) · [Maintainer CLI roles](2026-12-13-maintainer-cli-roles.md) · [Foundry workflows](2026-12-12-foundry-cli-workflows.md) · [Architecture reviews](2026-12-12-foundry-architecture.md)

[Maintainer decisions](INDEX.md) · [Record a decision](../how-to/write-knowledge-notes.md#record-a-maintainer-decision)
