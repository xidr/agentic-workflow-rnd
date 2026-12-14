---
title: "Use CLI roles with a shared default"
date: 2026-12-13
status: replaced
---

# Use CLI roles with a shared default

## Context

At `482b95d`, the maintainer CLI launcher read settings from one file and instructions from a native agent file for each role. Native reviewers inherited the planner’s permissions. The planner and six CLI profiles each declared the same compaction threshold.

## Decision

On 2026-12-13 the user approved CLI-only delegation for this repository and a shared 128,000-token auto-compaction default with optional per-role overrides. The planner stays in the main session. For the separate project template, see the [Foundry workflow decision](2026-12-12-foundry-cli-workflows.md).

[Separate main chat and CLI thresholds](2026-12-13-main-chat-compaction.md) replaces the shared threshold for the planner. The [native maintainer workflow](2026-12-14-maintainer-native-agents.md) subsequently retired CLI-only delegation, the shared CLI default and per-role overrides. The planner remains in the main chat.

## Alternatives considered

Keeping native agents would preserve child chats but require maintaining two execution paths with different permission behavior. Setting thresholds by tier would add six configuration choices without evidence that earlier or later compaction helps those assignments.

## Consequences

Delegation requires the Codex CLI. Each role has one profile, and the launcher requests a read-only sandbox for every review. A role can adopt a different threshold if its workload warrants one. The checker must continue to distinguish maintainer roles from the roles supplied to Foundry projects.

## Related knowledge

[Role execution](../../CODEX.md#roles-and-execution) · [Auto-compaction](../../CODEX.md#auto-compaction) · [Independent tiers](2026-12-11-independent-builder-and-reviewer-tiers.md) · [Check Codex roles](../how-to/verify-a-knowledge-base-change.md#check-codex-roles) · [Prefer simplicity](../principles.md#prefer-simplicity-and-avoid-unnecessary-complexity)

[Maintainer decisions](INDEX.md) · [How to record a decision](../how-to/write-knowledge-notes.md#record-a-maintainer-decision)
