---
title: Accepted project principles
created: 2026-12-03
updated: 2026-12-03
tags: [principles, workflow]
status: active
source: project agreements and the architecture-first decision of 2026-12-03
---

# Accepted project principles

Each linked note owns the current wording of one principle. Use this overview to find the ones that affect a task. The individual notes give their scope, checks and sources. Dated decisions preserve why the project adopted them. [Catalog decision](../decisions/2026-12-03-architecture-first.md)

## Architecture

- [Architecture first](architecture-first.md) — Start implementation from an approved contract and bring gaps, ownership changes or unresolved caller conflicts to the architect through the user.
- [Public module API](public-module-api.md) — Give modules documented, versioned access to supported actions and rule extensions through the owning feature.
- [Reuse existing owners](reuse-existing-owners.md) — Trace the current owner and its callers, and share the behavior they must agree on.


## Gameplay and content

- [Compendium identity and source text](compendium-identity-and-text.md) — Use stable source identity for owned items and reproduce book descriptions verbatim in their localized compendium entries.
- [Rogue Trader core-book rules](core-book-rules.md) — Use the RT core book for shared default rules and reserve Homebrew overrides for explicit GM choices.
- [Warn, don't block](warn-dont-block.md) — Let players confirm a rule-limit warning, retain a GM-visible marker, and enforce technical guards.
- [Working and player-facing languages](languages.md) — Use English for project writing and keep player-facing system strings available in English and Russian.

## Verification and delivery

- [Isolated work and approved deployment](approved-deployment.md) — Prepare changes in the assigned task worktree and fast-forward live `master` only with the user's explicit approval.
- [Refactor pilots and caller verification](refactor-pilot-and-caller-verification.md) — Record separately when a real caller proves a new contract and when evidence covers every caller in scope.
- [Regression evidence](regression-evidence.md) — Reproduce a bug before fixing it and record the automated or Foundry checks that demonstrate the outcome.
- [Approved Deployment](approved-deployment.md) — ...
