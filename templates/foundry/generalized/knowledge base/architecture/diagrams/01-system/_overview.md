---
title: "Level 1 · Package in its environment"
created: 2026-12-07
updated: 2026-12-12
status: draft
tags: [architecture, template]
---

# Level 1 · Package in its environment

Where does the system or module fit in its environment? Name the user roles, the package boundary, cooperating systems or modules, and external services. Keep the package as one unit. Leave its internal owners for Level 2. A small module may need only the boundary already recorded in its package map.

## Example diagram

**Proposed example.** A viewer opens a preview of a selected document. The package uses the Foundry document API and shows either the fields the viewer may see or an unavailable message.

```mermaid
flowchart LR
  Viewer[Viewer] -->|open preview| Package[Foundry package]
  Package -->|document ID| Foundry[Foundry document API]
  Foundry -->|document or missing| Package
  Package -->|preview or unavailable| Viewer
```

[Which parts of the package deliver the preview?](../02-subsystems/_overview.md#example-diagram)

## Register a diagram

[Write the page](../../../how-to/architecture/author-architecture-notes.md#write-a-diagram-page) beside this index. Link it here and from its parent or owning note.

| Reader question and diagram | Parent or entry point | Contract or trace |
|---|---|---|

[Package map](../../current-system-map.md) · [Subsystems](../02-subsystems/_overview.md) · [Architecture index](../../_overview.md)
