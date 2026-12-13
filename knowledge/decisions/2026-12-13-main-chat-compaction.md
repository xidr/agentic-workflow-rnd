---
title: "Separate main chat and CLI thresholds"
date: 2026-12-13
status: accepted
---

# Separate main chat and CLI thresholds

## Context

The planner can carry decisions across several batches. Each builder or reviewer starts with a specific assignment. At `a0cb236`, raising the project threshold would also raise it for every delegated role without an override.

## Decision

On 2026-12-13 the user chose 192,000 tokens for main chats in this repository. This replaces the planner’s part of the [shared default](2026-12-13-maintainer-cli-roles.md). The six CLI roles keep their shared 128,000-token default and optional per-role overrides. Foundry templates and receiving project settings are outside this change.

## Alternatives considered

Relying only on a personal default would leave the repository’s explicit threshold in effect. Pinning 128,000 in each profile would require editing six files to change the CLI default.

## Consequences

The planner can retain more history before automatic compaction. The launcher reads a separate default for delegated work. The effect on task quality and latency has yet to be measured.

## Related knowledge

[Auto-compaction](../../CODEX.md#auto-compaction) · [Check Codex roles](../how-to/verify-a-knowledge-base-change.md#check-codex-roles) · [Give each subject one authoritative home](../principles.md#give-each-subject-one-authoritative-home)

[Maintainer decisions](INDEX.md) · [How to record a decision](../how-to/write-knowledge-notes.md#record-a-maintainer-decision)
