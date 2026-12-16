---
title: Design a new architecture
created: 2026-12-07
updated: 2026-12-16
tags: [procedure, architecture, design]
status: draft
source: Foundry generalized template, architecture task index and architect workflow at the installed revision
---

# Design a new architecture

## When to use

Use this procedure when the user needs a target design for a Foundry system, module, subsystem, or workflow. For a new capability inside an existing package, reuse the current package map and design only the boundaries and interactions the capability changes. [Choose a diagram level](author-architecture-notes.md#choose-a-diagram-level)

## Steps

1. **Define the outcome.** [Establish the mandate](../coordinate-an-assignment.md#establish-the-mandate), including any limits on design depth or later phases. Name the users or external callers, what initiates the behavior, and the observable result. Record constraints that shape the design, including existing data, supported integrations, and permissions where relevant.

2. **Establish the starting point.** Trace any existing behavior the design will reuse or replace. Identify its owner, callers, stored data, and tests. For a capability with no predecessor, identify the existing boundaries it must join.

3. **Place the responsibility.** Identify external exchanges at the package boundary (Level 1). For cooperating subsystems, name the internal owners and their exchanges (Level 2). Reuse existing views when they already answer the question. Label each handoff with the request, data, result, or authority being transferred.

4. **Walk a real workflow.** Follow a representative action from its normal entry point to its result. Include branches that change the outcome or the client allowed to act. Trace a second caller when it relies on the same behavior through a different entry point. For example, a sheet button and a macro may both update the same document.

5. **Settle the design choices.** Integrate any [designer proposals](../../../CODEX_ARCHITECT.md#delegate-a-design). Follow [contract resolution](../coordinate-an-assignment.md#resolve-a-contract-gap), including [independent challenge](review-architecture-design.md#when-to-use) before adopting a consequential change. Explain the trade-offs and record [who decided what](../write-notes.md#decision-records) in the authorized destination. For a read-only assignment, return the wording, status and intended location.

6. **Map the design to delivery.** When sequencing is in scope, identify what can be reused, adapted or replaced and what is missing. Order work by dependency. Name compatibility obligations and a real caller for the pilot. For a staged transition use the [architecture delivery plan](../../architecture/refactor-plan.md) and [owning roadmap](../manage-a-roadmap.md#connect-the-roadmap-to-the-plan). Stop at the authorized phase.

7. **Prepare the next authorized workflow.** Give an observable check for every affected entry point. Seek [Level 4 detail](author-architecture-notes.md#choose-a-diagram-level) near the authorized build. Keep early sketches provisional. Show the decision or write callers depend on. Leave private choices to the builder. [Verify the committed contract](../coordinate-an-assignment.md#verify-the-committed-record) before dependent implementation.

8. **Revisit the design after implementation.** During authorized follow-up, verify the implementation, update any sketch and link the revision and evidence. For a refactor, distinguish what a successful pilot proves from evidence needed to close the remaining callers. Apply [pilot and caller verification](../../principles/refactor-pilot-and-caller-verification.md) within its active scope.

## Check it worked

TODO: unverified in this project. Record the checked revision, outcome and remaining gaps.

Walk a concrete example through the contract and any diagrams. A builder should be able to name the entry point, owner, result, and verification case. If the workflow saves data for later use, the design should answer which value the later caller reads even when the original inputs have changed.

## If it goes wrong

If two components appear to own the same decision, trace a case where they could disagree and settle which one has authority. If a proposed boundary depends on an assumption about existing behavior, verify the caller or record the assumption as open before building against it.
