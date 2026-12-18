---
title: "Check maintainer assignments against approved controls"
date: 2026-12-18
status: accepted
---

# Check maintainer assignments against approved controls

## Context

The role checker inferred the target from its own location. A second maintainer checkout looked like a Foundry installation. The installed guard assumes a linked checkout and two coordinator workflows. Maintainers also need read-only primary assignments.

## Decision

On 2026-12-18 the user authorized B4 of the maintainer plan at `8fb6d0a`. Retain [six maintainer profiles and planner-only delegation](2026-12-14-maintainer-native-agents.md). Add an explicit maintainer target and use the [worktree checks](2026-12-18-maintainer-worktrees.md) for native assignments. Bind the approved source, current policy, assignment and reviewed commits separately under the [trusted review rules](2026-12-18-trusted-maintainer-reviews.md).

## Alternatives considered

Automatic detection by profile count could misclassify an incomplete Foundry upgrade. Copying the installed guard would reject legitimate primary readers. Comparing a weakened profile with its own commit would miss a changed obligation.

## Consequences

The planner can verify an assignment without running a candidate tool. The ordinary Foundry checks and upgrade notices remain available. A passing guard cannot grant access, load a role or interpret a withdrawal. The planner still checks effective authority, settings and independent review.

## Related knowledge

[Native assignments](../../CODEX.md#check-a-native-assignment) · [Verification](../how-to/verify-a-knowledge-base-change.md#maintainer-assignments) · [Trust boundaries](../principles.md#respect-trust-permission-and-disclosure-boundaries)

[Maintainer decisions](INDEX.md) · [How to record a decision](../how-to/write-knowledge-notes.md#record-a-maintainer-decision)
