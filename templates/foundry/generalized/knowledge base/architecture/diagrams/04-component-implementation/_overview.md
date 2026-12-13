---
title: "Level 4 · Component implementation"
created: 2026-12-07
updated: 2026-12-12
status: draft
tags: [architecture, template]
---

# Level 4 · Component implementation

How does this component deliver the guarantee its caller relies on? Use this view [when a guarantee needs explanation](../../../how-to/architecture/author-architecture-notes.md#choose-a-diagram-level). Start with one call from the parent workflow or subject trace. Name the entry symbol, follow the values it reads, and show the decisions that produce a return value, write, or cleanup. Include failure or no-change paths when callers depend on them. For a content-only package, a data model can clarify how a legacy identifier resolves to a current pack entry. A straightforward manifest lookup can stay in the subject trace.

For shipped behavior, link the source at a named revision and a test or observation for the result. Record any pending check. For a proposed implementation, label it **Proposed**, identify the open choice or approved contract and show the steps needed to satisfy it. The builder chooses the private details. Replace the sketch with the verified trace after implementation.

## Example diagram

**Proposed example.** Should the control be able to tell a missing document from a denied request? The Preview service owns `buildPreview(documentId, viewer)`. It calls the Document reader through `documents.get`, checks access, and returns a result to the Preview control. This proposal gives the control the same unavailable result in both cases.

```mermaid
flowchart TD
  Call["buildPreview(documentId, viewer)"] -->|document ID| Lookup["Document reader: documents.get(documentId)"]
  Lookup -->|document or missing| Found{"Document found?"}
  Found -->|No| Unavailable["Return unavailable to the Preview control"]
  Found -->|Yes| Allowed{"canView(document, viewer)?"}
  Allowed -->|No| Unavailable
  Allowed -->|Yes| Project["visibleFields(document, viewer)"]
  Project -->|permitted fields| Return["Return to the Preview control"]
```

Pending checks cover a missing document, a viewer whose permission was revoked after an earlier preview, and an authorized viewer. The first two cases must return the same unavailable result with no document fields. The third may return only permitted fields.

[The Preview control calls buildPreview](../03-workflows/_overview.md#example-diagram)

## Register a diagram

[Write the page](../../../how-to/architecture/author-architecture-notes.md#write-a-diagram-page) beside this index. Link it here and from its parent or owning note.

| Reader question and diagram | Parent or entry point | Contract or trace |
|---|---|---|

[Workflows](../03-workflows/_overview.md) · [Component boundaries](../../component-boundaries.md) · [Architecture index](../../_overview.md)
