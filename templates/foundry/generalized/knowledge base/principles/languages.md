---
title: Player-facing localization
created: 2026-12-07
updated: 2026-12-13
tags: [principles, i18n]
status: active
source: template
---

# Player-facing localization

## Rule

Resolve player-facing text through the package's declared localization or translated-content mechanism. Honor each promised locale and its agreed fallback behavior.

## Rationale

A passing key check can hide an untranslated control or a translation applied to the wrong pack entry.

## Scope

Applies to text covered by the project's language commitments, including generated content. The project selects its supported locales and any fallback. Working language is a project setting.

## Checks

- Exercise the changed string through its normal interface in each supported locale. Run the configured key check. If a translation can be missing, verify the agreed outcome.
- For translated packs, inspect the emitted entries in the target language. When names serve as keys, check for collisions and verify both entries involved.

## References

[Project settings](../../AGENTS.md#what-this-is) · [Pack verification](../how-to/commit-and-test.md#codex-checks)
