---
title: "Select pack production and consumer checks independently"
date: 2026-12-17
status: accepted
---

# Select pack production and consumer checks independently

## Context

At `5fbfd42` both smoke checklists linked saved-reference changes to instructions that required a distinguishing field and a build. A reader change can leave every shipped entry intact. A builder change can also produce identical content. The same bytes alone cannot distinguish the work required.

## Decision

On 17 December 2026 the user approved implementation of the reviewed plan at `4a55a0d`. [Choose the checks](../../templates/foundry/generalized/knowledge%20base/how-to/build-and-verify-compendium-packs.md#steps) from verified changes to the pack, its production and its callers. Keep required local checks. Require evidence for each affected artifact and consumer. Preserve saved references and [preflight](2026-12-16-foundry-verification-and-delivery.md#check-for-effects-before-the-first-trigger).

## Alternatives considered

Always rebuilding offers no distinguishing field for a pure caller change. Skipping verification whenever the bytes match can miss a stale release or an untested builder. A direct pack check alone can miss a broken saved link.

## Consequences

A consumer-only change needs a trusted comparison before omitting pack production. Changed production still needs clean output and closed-copy inspection. Missing prerequisites leave claims pending. Separate artifact and runtime observations help a reviewer see which checks remain open.

## Related knowledge

[Keep knowledge grounded in evidence](../principles.md#keep-knowledge-grounded-in-evidence) · [Configuration evidence](2026-12-17-foundry-test-configurations.md) · [Verification](../how-to/verify-a-knowledge-base-change.md#check-foundry-note-templates) · [Adoption](../how-to/upgrade-a-project-knowledge-base.md)

[Maintainer decisions](../decisions/INDEX.md) · [How to record a decision](../how-to/write-knowledge-notes.md#record-a-maintainer-decision)
