---
title: "Keep design decisions with the maintainer planner"
date: 2026-12-13
status: accepted
---

# Keep design decisions with the maintainer planner

## Context

The planner already discusses template design and trade-offs with the user. In Foundry projects, the [architect assignment](../../templates/foundry/generalized/knowledge%20base/how-to/architecture/work-as-an-architect.md) also covers system design, component ownership and contracts between callers.

## Decision

On 2026-12-13 the user approved removing the maintainer architect. General remains the only maintainer workflow. The planner resolves design questions with the user and records significant decisions. Commit `d6e3358` implemented the change.

## Alternatives considered

Keeping the optional architect chat would have preserved a separate consultation but required a handoff back to the planner.

## Consequences

The planner can carry the agreed design directly into the plan. Role checks must account for the difference between this repository and the separate Foundry assignments documented in `efcc4d9`.

## Related knowledge

[Plan a change](../../CODEX_GENERAL.md#plan-and-implement-a-change) · [Maintainer roles](../../CODEX.md#roles-and-execution) · [Foundry assignments](../../templates/foundry/generalized/AGENTS.md#available-workflows) · [Prefer simplicity](../principles.md#prefer-simplicity-and-avoid-unnecessary-complexity) · [Instruction structure](2026-12-12-agent-and-workflow-instructions.md)

[Maintainer decisions](INDEX.md) · [How to record a decision](../how-to/write-knowledge-notes.md#record-a-maintainer-decision)
