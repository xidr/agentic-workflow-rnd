---
title: "Keep the installed note check inside its package"
date: 2026-12-17
status: accepted
---

# Keep the installed note check inside its package

## Context

At `7e9c866`, a relative Markdown link from the index to an existing sibling file passed the installed check. Removing that file made the same link fail. A package could depend on its surroundings. The checker also derived the root from the resolved vault, so a redirected vault could change the boundary before discovery.

## Decision

On 17 December 2026 the user chose to flag checked symlinks for review, including aliases within the package, and requested implementation of the reviewed plan at `4da788c`. Use the independently verified package directory as the boundary. Inspect paths before reading them and keep a single identity for each registered note. The [authoring guide](../../templates/foundry/generalized/knowledge%20base/how-to/write-notes.md#check-it-worked) owns the installed policy.

## Alternatives considered

Following internal symlinks could support more layouts. It also requires resolving chains, loops and competing registration paths. Checking only the final destination could query an outside location while resolving a path that returns to the package.

## Consequences

The checker can run in a plain staged directory. A project with linked notes needs an explicit compatibility decision before adopting it. A linked legacy plan remains subject to manual comparison. Unrelated worktree links remain available. Checking a stable tree gives no guarantee against simultaneous filesystem changes.

## Related knowledge

[Setup and upgrades](../../templates/foundry/generalized/SETUP.md#upgrade-an-existing-package) · [Verification](../how-to/verify-a-knowledge-base-change.md#check-foundry-note-templates) · [Preserve local decisions](../principles.md#preserve-local-decisions-unless-their-replacement-is-authorized)

[Maintainer decisions](INDEX.md) · [How to record a decision](../how-to/write-knowledge-notes.md#record-a-maintainer-decision)
