---
title: "Level 3 · Workflows"
created: 2026-12-07
updated: 2026-12-12
status: draft
tags: [architecture, template]
---

# Level 3 · Workflows

What happens from one real trigger to its observable outcome? Trace the normal entry point, input, owner, meaningful branches, side effects, and final reader. Name which client acts at each boundary. Include the next reader of any saved value. Use a sequence for timing across clients or a branching flow for alternate outcomes. [Write a diagram page](../../../how-to/architecture/author-architecture-notes.md#write-a-diagram-page) when the trace needs one.

## Example diagram

**Proposed example.** The viewer opens the preview on their client. The Preview control passes the selected document ID and viewer to the Preview service, then displays its result.

```mermaid
sequenceDiagram
  actor Viewer
  participant Control as Preview control
  participant Service as Preview service
  participant Reader as Document reader
  Viewer->>Control: Open selected document preview
  Control->>Service: buildPreview(documentId, viewer)
  Service->>Reader: Look up document ID
  Reader-->>Service: Document or missing
  alt Found and permitted
    Service-->>Control: Visible fields
    Control-->>Viewer: Display preview
  else Missing or denied
    Service-->>Control: Unavailable
    Control-->>Viewer: Display unavailable message
  end
```

[Preview owners](../02-subsystems/_overview.md#example-diagram) · [How buildPreview checks access](../04-component-implementation/_overview.md#example-diagram)

## Workflow inventory

List each in-scope action once under its primary subsystem. Start with the trigger even if no diagram exists. Link to the workflow page or relevant subject section as the trace develops. If the project already maintains an inventory, link to it here and keep that record authoritative.

| Subsystem and action | Entry point → workflow or owning section | Trace coverage | Reader check | Evidence and transition links |
|---|---|---|---|---|

Use **discovered**, **partial** (name the missing caller) or **traced** for the source path. For a future workflow, link its proposed or approved design and mark the trace pending. Record navigation separately as pending or link its result at the reviewed documentation revision. Keep automated and live results with the [supporting evidence](../../../how-to/architecture/author-architecture-notes.md#separate-decisions-from-evidence). Link Level 3 pages from their parents. If a separate local inventory is outside the [indexes checked by Write notes](../../../how-to/write-notes.md#check-it-worked), list the page links here for registration and leave coverage in that inventory.

[Subsystems](../02-subsystems/_overview.md) · [Component implementation](../04-component-implementation/_overview.md) · [Architecture index](../../_overview.md)
