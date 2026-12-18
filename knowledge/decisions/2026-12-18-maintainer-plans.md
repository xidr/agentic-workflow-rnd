---
title: "Save substantial plans before implementation"
date: 2026-12-18
status: accepted
---

# Save substantial plans before implementation

## Context

The General workflow let every plan stay in chat. After a long investigation, compaction or a change of planner could separate a multi-batch implementation from its decisions, dependencies and unresolved findings.

## Decision

On 2026-12-18 the user requested a committed plan before substantial multi-batch maintainer implementation and authorized B6 of `8fb6d0a`. The [General workflow](../../CODEX_GENERAL.md#save-the-implementation-plan) owns that requirement. Keep small tasks light and plans recoverable as scope grows. Apply the same independent review rules to the initial plan, progress commits, corrections and removal.

## Alternatives considered

Waiting for the first implementation commit leaves the first edits and delegated work without a reviewed plan. Requiring a file for every inquiry adds writes to read-only work. Keeping the last review receipt solely in the plan would require another commit and review to record it.

## Consequences

The [planner](2026-12-13-maintainer-planner.md) can recover the intended sequence and verify the actual state before resuming. Current authority and unresolved effects still need separate checks. [Retirement](../how-to/merge-a-task-branch.md#retire-a-task-plan) requires a handoff that survives removal. Sensitive details must stay out of branch history.

## Related knowledge

[Session recovery](../../CODEX.md#continuing-in-another-session) · [Verification cases](../how-to/verify-a-knowledge-base-change.md#check-maintainer-plan-recovery) · [Independent reviews](2026-12-18-trusted-maintainer-reviews.md) · [Control delivery](../principles.md#isolate-changes-and-control-delivery)

[Maintainer decisions](INDEX.md) · [How to record a decision](../how-to/write-knowledge-notes.md#record-a-maintainer-decision)
