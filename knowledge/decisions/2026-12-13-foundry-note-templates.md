---
title: Separate starter defaults from project evidence
date: 2026-12-13
status: accepted
---

# Separate starter defaults from project evidence

## Context

At `cb0d8a3` a copied decision could pass the structural check as accepted with only its date filled in. A single yes or no for a feature could hide a successful GM check and a pending player check after removal of `PLAN.md`.

## Decision

On 2026-12-13 the user approved the revised design after independent review. Keep seven shared [note templates](../../templates/foundry/generalized/knowledge%20base/INDEX.md#note-templates). Start decisions as proposals and topics, procedures and references as drafts. Record adoption and the scope of each check in the owning note. Validate structural contradictions and leave judgment about approval and evidence to the reader.

## Alternatives considered

A single required set of fields would invalidate useful local notes, including procedures without a creation date. A separate verification record would split a feature or bug from the evidence needed to understand its outcome.

## Consequences

Test new defaults alongside populated records in all three layouts. Preserve local status meanings and historical evidence on upgrade. A checker can identify a replacement cycle. Only a reader can confirm that a surviving decision covers an adopted principle.

## Related knowledge

[Ground claims in evidence](../principles.md#keep-knowledge-grounded-in-evidence) · [Adopt principles locally](2026-12-13-foundry-principles.md) · [Modify a template](../how-to/modify-a-template.md) · [Upgrade an existing package](../../templates/foundry/generalized/SETUP.md#upgrade-an-existing-package) · [Maintainer decisions](INDEX.md)
