---
title: "Architecture"
created: 2026-12-07
updated: 2026-12-12
status: draft
tags: [architecture, template]
---

# Architecture

Use this index to find the code that owns a behavior, the callers that depend on it, and the evidence for the documented contract. This starter becomes the receiving package's own architecture record.

## Set up this area

- **Fresh knowledge base.** Install this folder as `knowledge base/architecture/` and the companion procedures as `knowledge base/how-to/architecture/`. Register this overview in the knowledge index. Identify the package from its manifest, enter its supported Foundry versions, then trace one real workflow through the [package map](current-system-map.md). Start with the subject notes applicable to that trace. If implementation has yet to begin, record the intended package boundary and link the [design procedure](../how-to/architecture/design-a-new-architecture.md). Add verified entries as real callers become available.
- **Existing knowledge base.** Start at the receiving index. Compare each subject below with the existing note that owns it. Extend that note and link it here. Preserve local filenames, decisions, dated evidence, and existing routes when they already serve the purpose. Resolve conflicting design choices with the user.
- **Single-file snapshot.** Preserve the destination path and complete Markdown body of each included note, including diagram fences, heading anchors, and relative links. Keep `architecture/`, `how-to/`, and `principles/` under `knowledge base/` when restoring the snapshot. Resolve links relative to the restored file. The procedures and principles linked from this area belong in the surrounding knowledge-base snapshot.

## Task index

| Reader's question | Start here |
|---|---|
| What is this package and where does it meet Foundry or another package? | [Current system or module map](current-system-map.md) |
| Which component owns a behavior, and who calls it? | [Component boundaries](component-boundaries.md) |
| How does Foundry invoke this package? What does a host system supply? | [Foundry integration](foundry-integration.md) |
| How are inputs, calculations, choices, and outcomes connected? | [Rules and resolution](rules-and-resolution.md) |
| Who may act, and what is displayed or persisted? | [State and authority](state-and-authority.md) |
| What happens to existing data or integrations when a contract changes? | [Content and compatibility](content-and-compatibility.md) |
| What has been traced at a known revision? | [Baseline and evidence](migration-baseline.md) |
| What changes are proposed, and how will each caller be verified? | [Architecture delivery plan](refactor-plan.md) |

## Diagrams

Follow a workflow to the component that delivers its contract. Level 4 shows how that component’s code produces the observable result. Add a page to the corresponding folder and link it from the level index and its parent. [Level 1 · System or module](diagrams/01-system/_overview.md) · [Level 2 · Subsystems](diagrams/02-subsystems/_overview.md) · [Level 3 · Workflows](diagrams/03-workflows/_overview.md) · [Level 4 · Component implementation](diagrams/04-component-implementation/_overview.md)

## Procedures

[Start an architect assignment](../how-to/architecture/work-as-an-architect.md) · [Run the planner checkpoint](../how-to/architecture/run-the-architect.md) · [Design](../how-to/architecture/design-a-new-architecture.md) · [Trace existing code](../how-to/architecture/document-existing-architecture.md) · [Review a design](../how-to/architecture/review-architecture-design.md) · [Review documentation](../how-to/architecture/review-architecture-documentation.md) · [Resolve a planner question](../how-to/architecture/resolve-a-planner-architecture-question.md)

## Verified starting points

Populate this table with the first real trace. Mark source traces, automated results, and live observations separately. Use “planned” for an agreed target and “pending” for an outstanding check.

| Task or behavior | Status and revision | Entry points and owner | Evidence and gaps |
|---|---|---|---|
