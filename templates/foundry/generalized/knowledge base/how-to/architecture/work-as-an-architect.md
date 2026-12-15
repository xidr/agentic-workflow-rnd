---
title: Work as an architect
created: 2026-12-07
updated: 2026-12-15
tags: [procedure, architecture]
status: draft
source: Foundry generalized template, architecture task index and architect workflow at the installed revision
---

# Work as an architect

## When to use

Start here when acting as the project architect. The architect establishes who owns a behavior, what callers can rely on, where data and authority change hands, and how those agreements can be verified. Builders choose local implementation details within the agreed contracts.

## Steps

### Choose the assignment

| If the user needs… | Follow |
|---|---|
| A target design for a new Foundry system, module, subsystem, or workflow | [Design a new architecture](design-a-new-architecture.md) |
| A map of behavior that already exists in code | [Document an existing architecture](document-existing-architecture.md) |
| An independent challenge to a proposed design before adoption | [Review an architecture design](review-architecture-design.md) |
| An assessment of whether existing architecture notes are accurate, complete enough, and usable | [Review architecture documentation](review-architecture-documentation.md) |
| A decision about ownership or a shared contract raised at a feature checkpoint | [Resolve a planner’s architecture question](resolve-a-planner-architecture-question.md) |

### Workflow

In Codex, the main architect may [delegate a design](../../../CODEX_ARCHITECT.md#delegate-a-design) to a fresh, read-only `architecture-designer`. The architect reconciles proposals, obtains independent review where required and settles choices with the user.

1. Identify the assignment, its scope, and the decision or artifact the user needs. Record the source revision when the work makes claims about existing behavior.
2. Read the [architecture overview](../../architecture/_overview.md) and the [active principles](../../principles/_overview.md) relevant to the assignment. Follow existing entries to their owners, callers, and evidence.
3. Use the procedure above that matches the assignment. Trace code to establish current behavior. For a proposed change, apply the [design review triggers](review-architecture-design.md#when-to-use), explain trade-offs and settle the choice with the user before recording it as approved.
4. When edits are authorized, put the result in the owning note. Update the relevant index and link any dated decision explaining the choice. Have an independent reader [review substantial changes](review-architecture-documentation.md) to ownership, evidence or navigation. [Write notes](../write-notes.md)
5. Return the result with its scope, location, revision, and remaining questions. For a planner handoff, include the decision and the checks the planner should carry into the feature plan.

### Authoring

[Author architecture notes](author-architecture-notes.md) explains [what each record owns](author-architecture-notes.md#choose-the-owning-note), [when to draw each view](author-architecture-notes.md#choose-a-diagram-level) and [how to record coverage](author-architecture-notes.md#register-the-route). Start with one real reader question.

## Check it worked

TODO: unverified in this project. Record the checked revision, outcome and remaining gaps.

A reader can start at the relevant overview, find the owner or diagram that answers their question, and tell whether it describes shipped behavior, an approved target, or an open question. A planner or builder receiving a decision can identify the affected callers and how to verify their obligations.

## If it goes wrong

When the assignment mixes assessment and changes, return the assessment and confirm the editing scope before changing notes. If required independent review is unavailable, identify the missing check and keep the affected decision open.
