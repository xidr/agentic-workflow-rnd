---
title: Use native Codex subagents for Foundry packages
date: 2026-12-14
status: replaced in part
---

# Use native Codex subagents for Foundry packages

## Context

At `0c017de` the [maintainer workflow](2026-12-14-maintainer-native-agents.md) used fresh native builders and reviewers. The generalized template still launched a CLI process for each assignment. Even with [standing authorization](2026-12-13-standing-delegation.md), host review of those launches had repeatedly interrupted the user.

## Decision

On 2026-12-14 the user requested the same native approach for the generalized Foundry template. Replace [CLI delegation](2026-12-12-foundry-cli-workflows.md), the [CLI approval procedure](2026-12-12-delegation-approval.md) and [per-role compaction thresholds](2026-12-13-main-chat-compaction.md) with six tiered native profiles. Keep the shared chat settings, assigned linked checkout, independent reviews and local limits.

The user still carries decisions between [separate coordinator chats](2026-12-13-architect-chat.md). The architect can request an [independent design review](2026-12-12-foundry-architecture.md) before a feature checkout exists. The planner owns feature changes and delivery.

The [architecture designer](2026-12-15-foundry-architecture-designer.md) expands the Foundry role set from six to seven. That addition preserved the original builders, reviewers, handoff and permission checks.

For the planned template revision, the [persistent workflow defaults](2026-12-16-persistent-foundry-workflows.md#choices-for-adoption) replace the required user handoff for in-scope technical decisions. Both coordinators can request original designs where permitted. Native execution, checkout verification, independent reviews and local restrictions remain.

## Alternatives considered

A CLI fallback would preserve a separately sandboxed review path but bring back the launch and approval burden. Sharing one reviewer across batches would weaken the independent check on corrections.

## Consequences

[Native agents inherit the parent’s permissions](https://learn.chatgpt.com/docs/agent-configuration/subagents#approvals-and-sandbox-controls). Reviewers must work read-only and coordinators check for changes. This leaves projects requiring enforced isolation dependent on the parent environment. Host controls still apply. Existing installations adopt this change separately after reconciling local decisions on a copy.

## Related knowledge

[Native roles](../../templates/foundry/generalized/CODEX.md#native-subagents) · [Upgrade workflows](../../templates/foundry/generalized/SETUP.md#update-workflows-and-roles) · [Role checks](../how-to/verify-a-knowledge-base-change.md#check-codex-roles) · [Preserve local decisions](../principles.md#preserve-local-decisions-unless-their-replacement-is-authorized) · [Maintainer decisions](INDEX.md)
