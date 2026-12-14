---
title: "Separate main chat and CLI thresholds"
date: 2026-12-13
status: replaced in part
---

# Separate main chat and CLI thresholds

## Context

The planner can carry decisions across several batches. Each builder or reviewer starts with a specific assignment. At `a0cb236`, raising the project threshold would also raise it for every delegated role without an override.

## Decision

On 2026-12-13 the user chose 192,000 tokens for main chats in this repository. This replaces the planner’s part of the [shared default](2026-12-13-maintainer-cli-roles.md). The six CLI roles keep their shared 128,000-token default and optional per-role overrides. The original change in `b547cc1` covered only this repository.

On 2026-12-13 the user extended the same main chat default to the [generalized Foundry template](../../templates/foundry/generalized/CODEX.md#models-and-auto-compaction). The planner and architect both run as interactive chats. The architect launcher supplies its own threshold, so both settings must agree. Existing installations retain their local settings until upgraded.

[Separate coordinator chats](2026-12-13-architect-chat.md) retires only the architect launcher and its separate threshold setting. Both chats use the shared project default. The [native maintainer workflow](2026-12-14-maintainer-native-agents.md) subsequently retires the maintainer CLI threshold. [Native Foundry delegation](2026-12-14-foundry-native-agents.md) retires the remaining per-role thresholds. Both main chat defaults stay in force.

## Alternatives considered

Relying only on a personal default would leave the repository’s explicit threshold in effect. Pinning 128,000 in each profile would require editing six files to change the CLI default.

## Consequences

The planner can retain more history before automatic compaction. The launcher reads a separate default for delegated work. The effect on task quality and latency has yet to be measured.

## Related knowledge

[Auto-compaction](../../CODEX.md#auto-compaction) · [Check Codex roles](../how-to/verify-a-knowledge-base-change.md#check-codex-roles) · [Give each subject one authoritative home](../principles.md#give-each-subject-one-authoritative-home)

[Maintainer decisions](INDEX.md) · [How to record a decision](../how-to/write-knowledge-notes.md#record-a-maintainer-decision)
