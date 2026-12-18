---
title: "Review changes with trusted maintainer controls"
date: 2026-12-18
status: accepted
---

# Review changes with trusted maintainer controls

## Context

A proposed reviewer profile can match its own commit and still omit an obligation. A new checker can also accept a change to itself. Reviewing the candidate from a separate revision requires two distinct identities in the brief.

## Decision

On 2026-12-18 the user authorized B1 of the maintainer plan at `8fb6d0a`. Apply the [review-before-switching approach](2026-12-16-foundry-workflow-adoption.md#switch-an-existing-project) to maintainer controls. Keep the existing [native delegation](2026-12-14-maintainer-native-agents.md) and its six roles. Use previously trusted instructions, tools and launch settings until changes have passed review and been adopted. Account for all outstanding readers before resuming writes.

## Alternatives considered

Reviewing only in the candidate checkout can load the changes under review. Limiting evidence to ancestors of the reviewer's HEAD would prevent inspecting a new task commit from the primary checkout.

## Consequences

The planner can assign independent readers in a trusted primary checkout with a separate candidate range. If a necessary control, object or reader outcome cannot be established, the affected check stays open. Comparing snapshots can reveal changes but cannot enforce isolation.

## Related knowledge

[Review safeguards](../../CODEX.md#trusted-review) · [Assignment checks](../how-to/verify-a-knowledge-base-change.md#maintainer-assignments) · [Trust boundaries](../principles.md#respect-trust-permission-and-disclosure-boundaries)

[Maintainer decisions](INDEX.md) · [How to record a decision](../how-to/write-knowledge-notes.md#record-a-maintainer-decision)
