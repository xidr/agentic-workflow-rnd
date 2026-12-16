---
title: Document an existing architecture
created: 2026-12-07
updated: 2026-12-16
tags: [procedure, architecture, documentation]
status: draft
source: Foundry generalized template, architecture task index and architect workflow at the installed revision
---

# Document an existing architecture

## When to use

Use this procedure when a codebase, subsystem, or workflow exists and its architecture documentation is missing or incomplete. The output is a map of behavior that can be traced at a named revision. [Check the mandate](../coordinate-an-assignment.md#establish-the-mandate) first. For read-only work, return the trace, proposed entries and gaps in the report.

## Steps

1. **Pin the baseline.** Pin the source revision, any local inputs, the checkout HEAD and the scope of the work. Identify the package from `system.json` or `module.json` and record the Foundry and host-system versions relevant to the trace. Keep evidence with the trace. For a broad survey or migration, pin an [implementation baseline](../../architecture/migration-baseline.md).

2. **Inventory the entry points.** Find where users, Foundry, modules, or offline tools invoke the package. Begin with registrations, hooks, sheets, macros, public APIs, or tool commands as appropriate. Identify the package boundary and relevant subsystems. Add discovered actions to the [workflow inventory](../../architecture/diagrams/03-workflows/_overview.md#workflow-inventory).

3. **Trace one representative workflow.** Follow a real action from its entry point to its observable outcome. For code, record calls, decisions, values and document reads or writes. For content, trace the declared path and stable identity to an entry the user can open. Record its type. Where authority changes hands, identify the requesting client, the acting client, and the document that receives the write.

4. **Check other callers before generalizing.** Look for callers of the same helper, hook, stored field, or public action. Record where paths converge and where they intentionally differ. For example, tracing a sheet action establishes the sheet path. Follow the macro separately before claiming both use the same owner.

5. **Write at the appropriate level.** [Choose the owning notes and views](author-architecture-notes.md#choose-the-owning-note) for the traced action. Link shared contracts from the workflow. [Register the route](author-architecture-notes.md#register-the-route) and mark which callers remain untraced.

6. **Attach evidence to each claim.** Link to the source path and symbol or manifest field at the pinned revision. Identify what an automated check covers. For an observation in Foundry, give the tested revision, role, and outcome. Keep untraced callers and unobserved behavior visible as coverage gaps.

## Check it worked

TODO: unverified in this project. Record the checked revision, outcome and remaining gaps.

Render any diagrams. Follow [documentation review](review-architecture-documentation.md) from the project index with a concrete question, such as “After reload, which component reads the saved result and decides whether the current user can see it?” Check whether a fresh reader can find the workflow, identify the owner and stored value, reach the evidence, and navigate back. Record any broken route or unsupported claim. [Diagram levels](../../architecture/_overview.md#diagrams)

## If it goes wrong

If source code and an older note disagree, check both revisions before calling the note incorrect. If the code exposes an architectural flaw, document the implemented behavior accurately and record the concern separately. A target design belongs in [Design a new architecture](design-a-new-architecture.md).
