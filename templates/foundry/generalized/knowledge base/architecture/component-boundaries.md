---
title: "Component boundaries"
created: 2026-12-07
updated: 2026-12-13
status: draft
tags: [architecture, template]
---

# Component boundaries

Record a responsibility once, under its owner. Trace callers from their actual entry points and record what they exchange across the boundary. A system might own a rule invoked from both a sheet and a macro. A module might own a canvas overlay while the host system owns the actor data it reads.

| Responsibility and status | Owner (path and symbol) | Callers and entry points | Inputs, guarantee and failure behavior | Decision or checks per caller |
|---|---|---|---|---|

Compare how callers use the same result. If [Reuse existing owners](../principles/reuse-existing-owners.md) is active, show where the callers need identical behavior and where they diverge. Record intentional differences and identify the owner of any caller-specific policy. Link the relevant [workflows](diagrams/03-workflows/_overview.md#workflow-inventory), [subsystem handoffs](diagrams/02-subsystems/_overview.md) and any [component detail](../how-to/architecture/author-architecture-notes.md#choose-a-diagram-level) needed to explain a shared guarantee.

[Architecture task index](_overview.md#task-index)
