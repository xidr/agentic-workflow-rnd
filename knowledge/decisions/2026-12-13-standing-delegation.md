---
title: Use standing authorization for matching Codex CLI assignments
date: 2026-12-13
status: replaced in part
---

# Use standing authorization for matching Codex CLI assignments

## Context

The [earlier rule](2026-12-12-delegation-approval.md) tied sharing approval to each task. During the principles audit, separate requests covered proposal reviews and implementation reviews. The CLI starts independent sessions that can read additional files, even when the account and workspace match the main chat.

## Decision

On 2026-12-13 the user approved standing authorization for Codex CLI builders and reviewers in this repository and the same option in the generalized Foundry template. The user confirmed the account and workspace match for this chat and the CLI on this server. That confirmation applies while this user’s setup is unchanged. It cannot establish a match for another user, host or receiving project.

This replaces the task-only default for covered assignments. The [maintainer procedure](../../CODEX.md#delegation-approval) and [installed procedure](../../templates/foundry/generalized/CODEX.md#delegation-approval) retain checks before each launch. Each receiving project controls its own adoption.

The [native maintainer workflow](2026-12-14-maintainer-native-agents.md) retires standing CLI authorization and CLI launch requests for this repository. Foundry projects retain their local procedure, including the option of standing CLI authorization.

## Alternatives considered

Asking for every task repeats the same decision even when the recipient and limits are unchanged. Treating every OpenAI login as equivalent would overlook a different account or workspace.

## Consequences

Coordinators can reuse an established match across assignments and corrections. They still resolve uncertain identity, honor withdrawals and limit what the delegate can share. Independent review, execution controls and delivery approvals remain in force.

On 2026-12-13 the user approved self-contained CLI execution requests here and in the [Foundry template](../../templates/foundry/generalized/CODEX.md#cli-execution-approval-requests). At `7bb14b0` a coordinator checked the standing grant but omitted it from the launch justification. The host blocked the review, citing missing user authorization for the material and destination. Stating the grant makes the evidence available before the reviewer starts. The host can still refuse the launch.

## Related knowledge

[Disclosure boundaries](../principles.md#respect-trust-permission-and-disclosure-boundaries) · [Check delegation approval](../how-to/verify-a-knowledge-base-change.md#check-delegation-approval) · [Maintainer decisions](INDEX.md)
