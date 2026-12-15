---
title: "Review Foundry architecture before implementation"
date: 2026-12-12
status: replaced in part
---

# Review Foundry architecture before implementation

## Context

At `1ed0727` the Foundry planner could need an architecture decision before preparing a feature checkout. Delegates expected a planner, a feature plan or a committed diff. The notes also favored newer dates when sources disagreed. A proposal could appear to supersede an accepted design without a user decision.

## Decision

On 2026-12-12 the user approved the revised architecture proposal after independent review. Extend the [Foundry CLI workflow](2026-12-12-foundry-cli-workflows.md) so the separate architect can assign read-only evidence and design reviews and bounded documentation edits. The user adopts consequential designs after independent challenge. The planner retains feature delivery. Explicit approval and succession govern contracts. Trace shipped behavior separately.

Use the existing architecture subjects where applicable. Give each workflow one place to track discovery and documentation coverage. Keep the four views available and use component diagrams selectively when a caller’s guarantee warrants explanation. Separate the reader’s route through the notes from evidence about the running package.

[Native Foundry delegation](2026-12-14-foundry-native-agents.md) uses the same architecture assignments and independent review triggers with native profiles.

For the planned template revision, the [persistent workflow defaults](2026-12-16-persistent-foundry-workflows.md#choices-for-adoption) let either coordinator adopt technical designs within delegated authority after the required challenge. This replaces mandatory user adoption for those choices. Independent review, explicit contract history, verification and the planner’s delivery responsibility remain.

## Alternatives considered

A second feature planner would compete for the same plan and commits. Mandatory diagrams at every level would burden a content-only module. Repeating coverage and test results across indexes would make updates easy to miss.

## Consequences

Adopt the roles and instructions together. Keep useful local inventories and verification history. Reviewers need a pinned source and the actual proposal even when there is no feature diff. Check both new installations and populated upgrades. Maintainer roles stay unchanged.

## Related knowledge

[Architect workflow](../../templates/foundry/generalized/CODEX_ARCHITECT.md) · [Installed authoring guidance](../../templates/foundry/generalized/knowledge%20base/how-to/architecture/work-as-an-architect.md) · [One authoritative home](../principles.md#give-each-subject-one-authoritative-home) · [Upgrade procedure](../how-to/upgrade-a-project-knowledge-base.md)

[Maintainer decisions](INDEX.md) · [How to record a decision](../how-to/write-knowledge-notes.md#record-a-maintainer-decision)
