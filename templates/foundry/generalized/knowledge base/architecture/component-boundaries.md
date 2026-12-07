---
title: "Component boundaries"
created: 2026-12-07
updated: 2026-12-07
status: draft
tags: [architecture, template]
---

# Component boundaries

Record a responsibility once, under its owner. Trace callers from their actual entry points and record what they exchange across the boundary. A system might own a rule invoked from both a sheet and a macro. A module might own a canvas overlay while the host system owns the actor data it reads.

| Responsibility | Owner (path and symbol) | Callers and entry points | Inputs, result or side effect | Evidence |
|---|---|---|---|---|

Record intentional differences between callers alongside the relevant row. Link detailed interactions from the [subsystem diagrams](diagrams/02-subsystems/_overview.md) and identify any durable shared interface in the [contract index](diagrams/04-contracts/_overview.md).
