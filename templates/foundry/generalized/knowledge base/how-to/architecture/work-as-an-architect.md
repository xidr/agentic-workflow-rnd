---
title: Work as an architect
created: 2026-12-07
updated: 2026-12-17
tags: [procedure, architecture]
status: draft
source: Foundry generalized template, architecture task index and architect workflow at the installed revision
---

# Work as an architect

## When to use

For a [direct commission](consult-an-architect.md) from the supervised Planner, return a read-only answer and stop. The following steps are for the standalone project architect, including [questions assigned through the user](../coordinate-an-assignment.md#handle-a-user-relay). The architect establishes who owns a behavior, what callers can rely on, where data and authority change hands, and how those agreements can be verified. The assigned writer chooses local implementation details within the agreed contracts.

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

1. [Refresh and recover](../refresh-and-recover.md), [establish the mandate](../coordinate-an-assignment.md#establish-the-mandate) and [choose a working record](../manage-a-roadmap.md#choose-the-smallest-useful-record). Confirm which investigation, design levels, records and phases are authorized.
2. Start at the [architecture overview](../../architecture/_overview.md). Follow applicable [active principles](../../principles/_overview.md), existing decisions and evidence. Pin the source revision and trace callers to their owners.
3. Choose the procedure above. Either coordinator can [request a proposal](../../../CODEX_ARCHITECT.md#delegate-a-design) or design directly. Integrate the result and [challenge consequential changes](review-architecture-design.md#when-to-use) before adoption. [Decide within the mandate](../coordinate-an-assignment.md#who-can-decide) and explain the trade-offs.
4. For authorized edits, follow [assignment and verification](../../../CODEX_ARCHITECT.md#assign-and-verify-work). Link the [decision](../write-notes.md#decision-records) from the owning note. Check registration, evidence and navigation from the index.
5. [Choose the next eligible action](../coordinate-an-assignment.md#choose-the-next-action). At the agreed stop, return the result with scope, location, revision and gaps. For a consultation include the [return fields](resolve-a-planner-architecture-question.md#return-message). A roadmap showing a later build cannot authorize it.

### Authoring

[Author architecture notes](author-architecture-notes.md) explains [what each record owns](author-architecture-notes.md#choose-the-owning-note), [when to draw each view](author-architecture-notes.md#choose-a-diagram-level) and [how to record coverage](author-architecture-notes.md#register-the-route). Start with one real reader question.

## Check it worked

TODO: unverified in this project. Record the checked revision, outcome and remaining gaps.

A reader can start at the relevant overview, find the owner or diagram that answers their question, and tell whether it describes shipped behavior, an approved target, or an open question. A planner or builder receiving a decision can identify the affected callers and how to verify their obligations.

## If it goes wrong

If the requested outcome or authority to edit is unclear, stay at investigation. If required independent review is unavailable, identify the missing check and keep the affected decision open.
