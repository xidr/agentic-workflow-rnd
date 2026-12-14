---
title: "Choose builder and reviewer tiers independently"
date: 2026-12-11
status: accepted
---

# Choose builder and reviewer tiers independently

## Context

Implementation effort and review risk can differ. Changing a template default can take one line and affect every installation.

## Decision

Choose the builder tier for the implementation work and the reviewer tier for the risks the reviewer must investigate. Commit `f4b73a8` adopted separate criteria for the maintainer roles across CLI and native agents. The [CLI-only decision](2026-12-13-maintainer-cli-roles.md) and the subsequent [native workflow](2026-12-14-maintainer-native-agents.md) preserve these selection criteria.

## Alternatives considered

The adopted guidance explicitly rules out deriving the review tier from the builder tier or diff size. Either shortcut can hide compatibility risks in a small change.

## Consequences

The planner can assign deeper review to a small change. Each review assignment needs enough detail to identify the risk and affected readers.

## Related knowledge

[Tier criteria](../../CODEX_GENERAL.md#choose-a-tier) · [Role execution](../../CODEX.md#roles-and-execution) · [Check Codex roles](../how-to/verify-a-knowledge-base-change.md#check-codex-roles) · [Verify from the reader’s entry point](../principles.md#verify-from-the-readers-entry-point)

[Maintainer decisions](INDEX.md) · [How to record a decision](../how-to/write-knowledge-notes.md#record-a-maintainer-decision)
