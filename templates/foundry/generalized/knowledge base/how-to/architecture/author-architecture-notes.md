---
title: Author architecture notes
created: 2026-12-12
updated: 2026-12-17
tags: [procedure, architecture, writing]
status: draft
source: Foundry generalized template, architecture task index and architect workflow at the installed revision
---

# Author architecture notes

## When to use

Use this guide to place a finding, an agreed design or a trace where the next reader will look. Check the [mandate](../coordinate-an-assignment.md#establish-the-mandate) and obtain any [protected edit approvals](../../../AGENTS.md#knowledge-base) before assigning or making edits. Use [Write notes](../write-notes.md) for metadata, registration and decision history.

## Steps

### Start with one question

Choose a concrete action and the result a reader needs to explain. For example, “If I edit a quantity on an actor sheet, which document changes?” Start at the [task index](../../architecture/_overview.md#task-index). Find the caller and the writer. Compare a neighboring field before saying all fields have the same owner.

For an existing package, pin the revision and trace a normal entry point. For a new design, identify the intended boundary and assumptions. Use the existing local note for each subject. Fill only the records needed to answer the question.

### Choose the owning note

| Record | What to put there and when |
|---|---|
| [Architecture overview](../../architecture/_overview.md) | Give readers short routes from real tasks to the contract, implementation and workflow inventory. Keep results and review logs at their sources. |
| [Package map](../../architecture/current-system-map.md) | For every package, record identity, environment, dependencies and entry points from the manifest. Link the first trace when available. |
| [Component boundaries](../../architecture/component-boundaries.md) | When callers depend on a responsibility, name its owner, the guarantee, caller differences and a check for each entry point. |
| [Foundry integration](../../architecture/foundry-integration.md) | For a hook, registration or public API, record discovery, readiness and what Foundry, the host and the package each provide. |
| [Rules and resolution](../../architecture/rules-and-resolution.md) | For a package-owned decision, connect input meanings to calculations, consumers and outputs. Name host-owned decisions at the integration boundary. |
| [State and authority](../../architecture/state-and-authority.md) | For stateful actions, record who requests, reads and writes which object, what persists and what happens on retry or reload. |
| [Content and compatibility](../../architecture/content-and-compatibility.md) | For data or interfaces crossing versions or packages, identify stable identities, consumers, older shapes and fallback checks. |
| [Implementation baseline](../../architecture/migration-baseline.md) | For a broad survey or migration, freeze its scope, revisions, evidence and known gaps. A single trace can keep its evidence on its own page. |
| [Architecture delivery plan](../../architecture/refactor-plan.md) | For an approved transition needing sequencing, record dependencies, compatibility work, pilot and closure criteria. Link the [owning roadmap](../manage-a-roadmap.md#choose-the-smallest-useful-record) where applicable. |

A content-only module can start with the package map and a trace in Content and compatibility. Follow the pack declaration to one entry and its stable ID. A system with multiple callers may need a workflow page per distinct outcome. Link shared rules and writers to their owning notes.

### Separate decisions from evidence

- **Proposed** describes an option. State assumptions and open questions. **Approved target** describes the agreed contract. Link the [decision](../write-notes.md#decision-records), its scope, authority and independent review where required. Distinguish technical adoption by the coordinator from user approval. Follow [replacement rules](../write-notes.md#follow-replacements-by-clause) for each affected clause. Keep the current implementation visible until it actually changes.
- **Implemented** describes behavior traced at a named revision. Link the path and symbol or concrete manifest field. Where callers differ, identify which ones were traced. An approved target can have implemented and pending callers at the same time.
- **Evidence** belongs with the claim it supports. Distinguish source inspection, automated checks and live observations. Give the relevant revision, scope, result and remaining checks. For live checks, identify the served build, role, action and observed result. A navigation check establishes what a reader could find at the documentation revision.

For example, the source may show that a quantity change writes an embedded item and a missing row produces no write. A test with a document double can check that call. Persistence after reopening the sheet as a player remains pending until observed.

### Choose a diagram level

| View | Use it to explain | Suitable representation |
|---|---|---|
| [1 · Package](../../architecture/diagrams/01-system/_overview.md) | Who interacts with the package across its boundary? | Context diagram showing external exchanges |
| [2 · Subsystems](../../architecture/diagrams/02-subsystems/_overview.md) | Which internal owners cooperate and where does responsibility pass? | Dependency or data flow diagram |
| [3 · Workflow](../../architecture/diagrams/03-workflows/_overview.md) | How does one trigger reach an observable result across callers or clients? | Sequence or branching flow diagram |
| [4 · Component implementation](../../architecture/diagrams/04-component-implementation/_overview.md) | Which decisions or stored values ensure the caller’s guarantee? | Decision flow, state diagram or data model |

Use the shallowest view that answers the question. Prioritize workflows with several callers, branches or clients. Add Level 4 when a consequential guarantee needs detail, for example who can repeat a write, which identity survives migration or how a failed update recovers. A direct trace can suffice for a simple field mapping. Always identify caller obligations and checks.

### Write a diagram page

Use a short, descriptive Markdown filename beside the level index. Keep the diagram source in a fenced `mermaid` block so it can be reviewed with the text. The [preview example](../../architecture/diagrams/01-system/_overview.md#example-diagram) follows one request across all four views. It illustrates the levels without establishing a project contract.

1. Open with the reader’s question. Link back to the parent or owning note. State the scope and [status](#separate-decisions-from-evidence). For an open proposal, identify the question to settle. For an approved target, link the decision. For implemented behavior, cite the source revision.
2. Name nodes after roles, responsibilities, records or symbols that readers can locate. Label each arrow with the call, event, data, write or branch outcome it represents. For a state diagram label each transition with its trigger. For a data model show identities and relationships.
3. At a handoff, identify who requests the action, which client acts and which subject it can change. Include failure and no-change paths that affect the outcome. Link to the owning contract for rules that apply across workflows.
4. Below the view, link to more specific pages and the source, checks or open questions behind the claim. For a design, give the case that would show the proposal fails. For an implementation, trace the reader or writer that establishes the result.

Render at the width readers use. Check labels, arrows and branch outcomes. If text shrinks or lines obscure the handoff, split the view by reader question and connect the pages. Keep the same names for shared responsibilities from one level to the next.

### Register the route

For a direct supervised consultation [reconcile all affected levels](consult-an-architect.md#reconcile-levels-14) and [publish the Architect's reviewed contract](consult-an-architect.md#publish-the-contract) through the Planner. For a [user relay](../coordinate-an-assignment.md#handle-a-user-relay) keep the authorized publication owner. In delegated mode Builders report needed entries and check their own pages. The coordinator handles shared registration and [verifies the committed record](../coordinate-an-assignment.md#verify-the-committed-record).

1. Record each discovered workflow once in the [workflow inventory](../../architecture/diagrams/03-workflows/_overview.md#workflow-inventory), even when it lacks a diagram. Reuse an established local inventory. Link to it from the level index.
2. Keep the sequence on its workflow page or in a relevant subject section for a simple trace. Use [the level indexes](../../architecture/_overview.md#diagrams) for diagram pages. Link each page from its index and parent, with a way back. Use an owning note as parent when no wider diagram is needed.
3. Give common tasks a shortcut in [Verified starting points](../../architecture/_overview.md#verified-starting-points) after tracing them. Link to evidence, dated decisions and planned transitions. Preserve existing records and their revisions.

## Check it worked

TODO: unverified in this project. Record the checked revision, outcome and remaining gaps.

Start at the overview with the reader’s question. Find the owner, caller, expected outcome and evidence, then return to the overview. Check whether a reader can distinguish the approved target from what runs today. Render any diagrams and follow [documentation review](review-architecture-documentation.md) for independent checks.

## If it goes wrong

If the same result needs updates in several tables, keep it with the original trace or test and replace the copies with links. If a design conflicts with shipped behavior, preserve both with their respective status and [resolve the gap](../coordinate-an-assignment.md#resolve-a-contract-gap) before relying on the disputed guarantee.
