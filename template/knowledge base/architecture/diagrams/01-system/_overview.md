---
title: "Level 1 · Package in its environment"
created: 2026-12-07
updated: 2026-12-07
status: draft
tags: [architecture, template]
---

# Level 1 · Package in its environment

Where does the system or module fit in its environment? Name the user roles, the package boundary, cooperating systems or modules, and external services. Label each exchange. Start a small module with its single public entry point when that captures its scope.

## Example diagram

Illustrative package preview. Replace the example with a trace or an approved design when populating the target project.

```mermaid
flowchart LR
  User[User] -->|chooses an action| Package[Foundry package]
  Package -->|requests a document read| Foundry[Foundry document API]
```

## Register a diagram

Add a short, named Markdown page beside this index. Give the page its reader question, parent view, diagram, implementation or design status, source or decision, and evidence or pending checks. Register it below and link it from the relevant parent page.

| Diagram | Parent or entry point | Status, revision, and evidence |
|---|---|---|

[Package map](../../current-system-map.md) · [Subsystems](../02-subsystems/_overview.md) · [Architecture index](../../_overview.md)
