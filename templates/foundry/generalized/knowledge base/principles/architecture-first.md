---
title: Architecture first
created: 2026-12-03
updated: 2026-12-13
tags: [principles, architecture, planning]
status: active
source: template
---

# Architecture first

## Rule

Base runtime changes on an approved contract that identifies the owner, what each caller can rely on and how to verify it. Resolve gaps before implementing the affected behavior.

## Rationale

A change that works from the sheet can break a macro that depends on the same operation.

## Scope

An existing agreement is sufficient when it covers the change. Private helpers remain the builder's choice while the contract holds. A change to ownership or a caller's guarantees requires a decision.

## Checks

- Trace each affected entry point to the owner named in the plan. Match each obligation to an observable acceptance check.
- If the design changed, verify that the recorded agreement covers the new behavior before implementation starts.

## References

[Planner checkpoint](../how-to/architecture/run-the-architect.md#planning-checkpoint) · [Component boundaries](../architecture/component-boundaries.md)
