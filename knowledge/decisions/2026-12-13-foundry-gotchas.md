---
title: Keep Foundry gotchas advisory
date: 2026-12-13
status: accepted
---

# Keep Foundry gotchas advisory

## Context

At `384e001` the three pages carried twelve warnings. The [authoring guide](../../templates/foundry/generalized/knowledge%20base/how-to/write-notes.md#record-a-gotcha) called for local evidence, which a fresh installation cannot supply. A procedure link tells readers how to check a warning. A project record tells them what happened.

## Decision

On 2026-12-13 the user approved the revised proposal after independent review. Keep three active advisory pages with alphabetical bullets. Distinguish inherited warnings from local findings. Keep checks and obligations with their owners. A gotcha cannot take over a retired principle’s requirements.

Use the shared page for name-keyed pack translations regardless of package type. Preserve direct discovery through both guides. Add document update vetoes and stale editors to shared guidance and schema name collisions to the system guide.

## Evidence

The original import at `2c59b62` names the five [source projects](../topics/references.md). These observations establish the origin of the examples, without certifying a receiving project.

| Project and revision | Evidence in that revision |
|---|---|
| Dark Heresy `ee0f9ac` and Rogue Trader `6c5a870` | `knowledge/gotchas.md` records pack-wide Babele collisions, unlinked actors and writes from multiple clients. |
| Dynamic Token Mask `7bdd703` | `knowledge/reference/mask-storage.md` describes separate browser queues. `knowledge/bugs/fixed/editor-actions-below-viewport.md` records the 14.369 viewport case. |
| GURPS Compendium `a026f74` | `knowledge/gotchas.md` covers private roll rendering, retained keys, pack inspection and item drops. |
| GURPS 4e `f84d1cde` | `test/native-exchange.test.mjs` exercises update vetoes. `test/native-play-sheet.test.mjs` covers redraws, untouched editors and changes in access. `test/data-models.test.mjs` checks inherited names and `knowledge/gotchas.md` describes the `parent` collision. |

The Foundry v14 API documents [message and content visibility](https://foundryvtt.com/api/v14/classes/foundry.documents.ChatMessage.html#iscontentvisible), [document updates](https://foundryvtt.com/api/v14/classes/foundry.abstract.Document.html#update) and [token actors](https://foundryvtt.com/api/v14/classes/foundry.documents.TokenDocument.html#actor).

## Alternatives considered

A separate note template and six categories add overhead for short lists. Repeating every retry and permission case would give those checks multiple owners. Requiring local proof for inherited warnings could encourage unsupported verification dates.

## Consequences

Keep source-specific evidence here and project evidence at its local home. Check the shipped format and reading routes in maintainer tests. Preserve local names, examples and formats during adoption. Resolve any retirement that relies on advisory text with the project owner.

## Related knowledge

[Ground claims in evidence](../principles.md#keep-knowledge-grounded-in-evidence) · [Starter defaults](2026-12-13-foundry-note-templates.md) · [Upgrade a project](../how-to/upgrade-a-project-knowledge-base.md) · [Verify the templates](../how-to/verify-a-knowledge-base-change.md#check-foundry-note-templates) · [Maintainer decisions](INDEX.md)
