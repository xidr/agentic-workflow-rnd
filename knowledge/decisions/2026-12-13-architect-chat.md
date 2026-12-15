---
title: "Keep the planner and architect in separate chats"
date: 2026-12-13
status: replaced in part
---

# Keep the planner and architect in separate chats

## Context

At `4c1296e` the Foundry workflow already asked the user to carry the question and decision between chats. The template also advertised an interactive architect command. Its separate profile duplicated the chat compaction setting and could make the architect look like another delegate.

## Decision

On 2026-12-13 the user confirmed that they start the architect in a chat and approved retiring the CLI entry point. The user carries both messages. Either chat can assign builders and reviewers through the CLI. Reserve the coordinator names even when old profiles remain on disk.

The user also approved [architecture-specific tier guidance](../../templates/foundry/generalized/CODEX_ARCHITECT.md#choose-architecture-tiers) for the same six delegates. A short proposal can change who may write data before a feature plan exists. Its risk warrants a Difficult reviewer regardless of how much drafting work it takes.

Retiring the launcher replaces the [separate architect threshold setting](2026-12-13-main-chat-compaction.md) with the shared chat configuration. The existing thresholds remain unchanged. The architect’s higher reasoning effort is a per-chat recommendation.

[Native Foundry delegation](2026-12-14-foundry-native-agents.md) replaces the CLI route for builders and reviewers. That change retained the manual handoff and independent tier selection.

For the planned template revision, the [persistent workflow defaults](2026-12-16-persistent-foundry-workflows.md#choices-for-adoption) remove the mandatory user relay for technical questions within the assignment. The standalone Architect chat, independent tier selection and shared chat settings remain.

## Alternatives considered

Hiding the example alone would leave the command available. Deleting only the profile would let an older installation expose the command again through profile discovery.

## Consequences

Check for local instructions, stricter permissions and callers before retiring a profile. Resolve any naming conflicts with the operator. [Upgrade an existing package](../../templates/foundry/generalized/SETUP.md#upgrade-an-existing-package) and [check the roles](../how-to/verify-a-knowledge-base-change.md#check-codex-roles).

## Related knowledge

[Manual handoff](../../templates/foundry/generalized/AGENTS.md#hard-rules) · [Foundry workflows](2026-12-12-foundry-cli-workflows.md) · [Architecture delegation](2026-12-12-foundry-architecture.md) · [Preserve local decisions](../principles.md#preserve-local-decisions-unless-their-replacement-is-authorized)

[Maintainer decisions](INDEX.md) · [Record a decision](../how-to/write-knowledge-notes.md#record-a-maintainer-decision)
