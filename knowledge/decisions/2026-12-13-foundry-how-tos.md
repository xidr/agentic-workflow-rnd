---
title: Keep Foundry procedures stable and distinguish project checks
date: 2026-12-13
status: accepted
---

# Keep Foundry procedures stable and distinguish project checks

## Context

At `7bb14b0` all 15 generalized procedures were reachable. Six used all four headings of the how-to template. The note tests read the checker from the authoring guide. Four inherited principles link to procedures considered for relocation, so even link edits would change their comparison hashes.

## Decision

On 2026-12-13 the user approved the narrower proposal after independent review. Keep paths and the embedded checker. Apply the [procedure format](../../templates/foundry/generalized/knowledge%20base/how-to/write-notes.md#write-a-procedure) to the generalized guides. Keep evidence specific to the project and tested revision. Add procedures for compendium builds and data migration. Extend existing guides for bug investigation, delivery and cross-client checks. Preserve the console-error criterion.

## Alternatives considered

Moving guides to new subfolders would require updating links and inherited defaults without fixing a broken route. Separate guides for each test case would duplicate existing steps. Enforcing the new layout on all installed procedures would reject useful older records.

## Consequences

Check formatting in the maintainer tests for the generalized sources. Keep local metadata and evidence on adoption. Check that a retired rule cannot transfer an obligation to an explicitly draft procedure. The project still decides whether the replacement covers the obligation.

## Related knowledge

[Starter defaults](2026-12-13-foundry-note-templates.md) · [Inherited principles](2026-12-13-foundry-default-principles.md) · [Verification](../how-to/verify-a-knowledge-base-change.md#check-foundry-note-templates) · [Maintainer decisions](INDEX.md)
