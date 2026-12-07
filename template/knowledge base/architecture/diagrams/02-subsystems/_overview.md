---
title: "Level 2 · Subsystems"
created: 2026-12-07
updated: 2026-12-07
status: draft
tags: [architecture, template]
---

# Level 2 · Subsystems

Which owners cooperate to produce the result? Name the caller, each subsystem, and its responsibility. Show where data, execution or write authority passes between them. A subsystem can be a small set of callbacks in a module.

## Example diagram

Illustrative package preview. Replace the example with a trace or an approved design when populating the target project.

```mermaid
flowchart LR
  Control[UI control] -->|requests preview| Workflow[Preview workflow]
  Workflow -->|reads inputs| Reader[Document reader]
  Workflow -->|sends display data| View[View]
```

## Register a diagram

Add a short, named Markdown page beside this index. Give the page its reader question, parent view, diagram, implementation or design status, source or decision, and evidence or pending checks. Register it below and link it from the relevant parent page.

| Diagram | Parent or entry point | Status, revision, and evidence |
|---|---|---|

[Package view](../01-system/_overview.md) · [Workflows](../03-workflows/_overview.md) · [Architecture index](../../_overview.md)
