---
title: Use native Codex subagents for maintainer work
date: 2026-12-14
status: accepted
---

# Use native Codex subagents for maintainer work

## Context

At `9fad5c2` each maintainer review required a separate CLI launch. The [standing grant](2026-12-13-standing-delegation.md) and clearer host requests still left the user handling repeated approvals. That interrupted independent reviews and their corrections.

## Decision

On 2026-12-14 the user approved native builders and reviewers here first. The planner starts a fresh native subagent with a bounded brief and the [independently selected tier](2026-12-11-independent-builder-and-reviewer-tiers.md). This retires the [maintainer CLI launcher](2026-12-13-maintainer-cli-roles.md), its [delegated compaction default](2026-12-13-main-chat-compaction.md) and the [maintainer CLI sharing procedure](2026-12-12-delegation-approval.md). The main chat keeps its threshold. The pilot left [Foundry packages](2026-12-12-foundry-cli-workflows.md) unchanged. [Native Foundry delegation](2026-12-14-foundry-native-agents.md) subsequently extends this approach to the template.

## Alternatives considered

The CLI provides a dedicated read-only reviewer sandbox. Keeping it as a fallback would retain two launch procedures and bring back the same approval step. Using the planner as its own reviewer would lose independent scrutiny.

## Consequences

[Native agents inherit the parent’s permissions](https://learn.chatgpt.com/docs/agent-configuration/subagents#approvals-and-sandbox-controls). Reviewers must avoid writes and the planner checks for unexpected changes. That comparison cannot prevent a write or detect every side effect. Host controls and any stricter user limits still apply. Native delegation avoids the separate CLI launch, while individual actions can still need approval.

## Related knowledge

[Role execution](../../CODEX.md#roles-and-execution) · [Check Codex roles](../how-to/verify-a-knowledge-base-change.md#check-codex-roles) · [Disclosure boundaries](../principles.md#respect-trust-permission-and-disclosure-boundaries) · [Maintainer decisions](INDEX.md)
