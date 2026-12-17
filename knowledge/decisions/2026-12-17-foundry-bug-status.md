---
title: "Flag unresolved bug states without changing project history"
date: 2026-12-17
status: accepted
---

# Flag unresolved bug states without changing project history

## Context

At `5fbfd42` the installed checker accepted `investigatng` under `bugs/fixed/` without comment. Correctly spelling `investigating` exposed a misplaced open report. An older record can also omit its state or use a legitimate project term.

## Decision

On 17 December 2026 the user chose a Pending notice for every missing or unfamiliar bug state and approved implementation of the reviewed plan at `4a55a0d`. Preserve structural success when other checks pass. Hold adoption or closure that depends on the state until its meaning is confirmed. The [authoring guide](../../templates/foundry/generalized/knowledge%20base/how-to/write-notes.md#check-it-worked) owns the check.

## Alternatives considered

Rejecting every unfamiliar state would stop compatible local workflows. Guessing from the directory would hide precisely the filing error that the check should expose. Silently accepting the value leaves reviewers unaware of the gap.

## Consequences

Reviewers must read notices even on a successful run. A local mapping needs evidence of the project's intended meaning. The supplied checker cannot establish that approval. A status notice never cancels an independent placement or registration error.

## Related knowledge

[Preserve local decisions](../principles.md#preserve-local-decisions-unless-their-replacement-is-authorized) · [Starter defaults and evidence](2026-12-13-foundry-note-templates.md) · [Registration](2026-12-17-foundry-note-registration.md) · [Verification](../how-to/verify-a-knowledge-base-change.md#check-foundry-note-templates)

[Maintainer decisions](../decisions/INDEX.md) · [How to record a decision](../how-to/write-knowledge-notes.md#record-a-maintainer-decision)
