---
title: "Rules and resolution"
created: 2026-12-07
updated: 2026-12-12
status: draft
tags: [architecture, template]
---

# Rules and resolution

Use this note when the package computes or interprets a result. Trace the inputs to the component that calculates it, then to the workflow that displays, publishes, or writes it. For a display-only module, the applicable calculation might be a visibility or layout decision. For a decision owned entirely by the host, describe the dependency in [Foundry integration](foundry-integration.md).

| Decision or calculation | Input source and meaning | Owning code | Who consumes the result and when | Verification |
|---|---|---|---|---|

If a preview and execution share a calculation, trace both entry points. If a later reader uses a stored result, link the writer, the [workflow](diagrams/03-workflows/_overview.md#workflow-inventory) that produced it and any [component diagram](diagrams/04-component-implementation/_overview.md) that explains the stored value.

[Architecture task index](_overview.md#task-index)
