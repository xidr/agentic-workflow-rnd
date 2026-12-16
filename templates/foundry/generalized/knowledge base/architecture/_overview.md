---
title: "Architecture"
created: 2026-12-07
updated: 2026-12-16
status: draft
tags: [architecture, template]
---

# Architecture

Find the [owner of a task](#task-index), jump to [traced examples](#verified-starting-points) or check the [workflow inventory](diagrams/03-workflows/_overview.md#workflow-inventory) for coverage and gaps.

## Task index

| Reader's question | Start here |
|---|---|
| What is this package and where does it meet Foundry or another package? | [Current system or module map](current-system-map.md) |
| Which component owns a behavior, and who calls it? | [Component boundaries](component-boundaries.md) |
| How does Foundry invoke this package? What does a host system supply? | [Foundry integration](foundry-integration.md) |
| How are inputs, calculations, choices, and outcomes connected? | [Rules and resolution](rules-and-resolution.md) |
| Who may act, and what is displayed or persisted? | [State and authority](state-and-authority.md) |
| What happens to existing data or integrations when a contract changes? | [Content and compatibility](content-and-compatibility.md) |
| Which actions have been traced, and where are the gaps? | [Workflow inventory](diagrams/03-workflows/_overview.md#workflow-inventory) |
| What was known at the start of a survey or migration? | [Baseline and evidence](migration-baseline.md) |
| Which transitions are approved, and how will each caller be verified? | [Architecture delivery plan](refactor-plan.md) |

Find the [initiative roadmap](../roadmaps/_overview.md) for phase dependencies and progress. [Choose a working record](../how-to/manage-a-roadmap.md#choose-the-smallest-useful-record) for the current assignment. Check the [mandate](../how-to/coordinate-an-assignment.md#establish-the-mandate) before starting a later stage.

## Diagrams

[Choose a view](../how-to/architecture/author-architecture-notes.md#choose-a-diagram-level) or [follow one proposed preview](diagrams/01-system/_overview.md#example-diagram) through the examples.

[Level 1 · System or module](diagrams/01-system/_overview.md) · [Level 2 · Subsystems](diagrams/02-subsystems/_overview.md) · [Level 3 · Workflows](diagrams/03-workflows/_overview.md) · [Level 4 · Component implementation](diagrams/04-component-implementation/_overview.md)

## Procedures

[Start an architect assignment](../how-to/architecture/work-as-an-architect.md) · [Author architecture notes](../how-to/architecture/author-architecture-notes.md) · [Run the architecture checkpoint](../how-to/architecture/run-the-architect.md) · [Design](../how-to/architecture/design-a-new-architecture.md) · [Trace existing code](../how-to/architecture/document-existing-architecture.md) · [Review a design](../how-to/architecture/review-architecture-design.md) · [Review documentation](../how-to/architecture/review-architecture-documentation.md) · [Resolve a contract question](../how-to/architecture/resolve-a-planner-architecture-question.md)

## Verified starting points

Link a few common tasks to a traced example and its evidence. Use the [workflow inventory](diagrams/03-workflows/_overview.md#workflow-inventory) for the full list, including pending traces.

| If you are changing… | Entry point and contract | Trace and evidence |
|---|---|---|
