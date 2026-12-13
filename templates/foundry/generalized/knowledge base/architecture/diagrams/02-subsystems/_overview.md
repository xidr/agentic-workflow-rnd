---
title: "Level 2 · Subsystems"
created: 2026-12-07
updated: 2026-12-12
status: draft
tags: [architecture, template]
---

# Level 2 · Subsystems

Which owners cooperate to produce the result? Name the caller, each subsystem, and its responsibility. Show where data, execution or write authority passes between them. A subsystem can be a small set of callbacks in a module. Show which side owns a decision. Leave the order of one request and its branches for Level 3.

## Example diagram

**Proposed example.** Inside the package, the Preview control owns display, the Preview service decides what the viewer may see, and the Document reader owns the Foundry lookup.

```mermaid
flowchart TD
  Control[Preview control] -->|document ID and viewer| Service[Preview service]
  Service -->|visible fields or unavailable| Control
  Service -->|document ID| Reader[Document reader]
  Reader -->|document or missing| Service
  Reader -->|lookup| Foundry[Foundry document API]
  Foundry -->|document or missing| Reader
```

[Package in Foundry](../01-system/_overview.md#example-diagram) · [Follow one preview request](../03-workflows/_overview.md#example-diagram)

## Register a diagram

[Write the page](../../../how-to/architecture/author-architecture-notes.md#write-a-diagram-page) beside this index. Link it here and from its parent or owning note.

| Reader question and diagram | Parent or entry point | Contract or trace |
|---|---|---|

[Package view](../01-system/_overview.md) · [Workflows](../03-workflows/_overview.md) · [Architecture index](../../_overview.md)
