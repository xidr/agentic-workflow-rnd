---
title: Project principles
created: 2026-12-07
updated: 2026-12-13
tags: [principles, workflow]
status: active
---

# Project principles

Read the matching notes before planning, designing or reviewing a change. Each note owns its status. Only an **active** principle adds obligations within its approved scope. A **draft** is a candidate. An **outdated** note preserves history and links to its replacement. [Hard rules](../../AGENTS.md#hard-rules) and required workflow checks apply even if every principle is a draft.

## Architecture

| Principle | When it applies | Status |
|---|---|---|
| [Architecture first](architecture-first.md) | Establishing the contract for runtime behavior | draft |
| [Public package API](public-module-api.md) | Publishing a supported interface for other packages | draft |
| [Reuse existing owners](reuse-existing-owners.md) | Sharing a rule or operation across callers | draft |

## Compatibility and integrity

| Principle | When it applies | Status |
|---|---|---|
| [Authorized writes and safe retries](authorized-writes-and-safe-retries.md) | Changing state, retrying an action or recovering after interruption | draft |
| [Player-facing localization](languages.md) | Checking promised locales, translated content and fallbacks | draft |
| [Respect information visibility](information-visibility.md) | Storing or showing information to a restricted audience | draft |
| [Saved data compatibility](saved-data-compatibility.md) | Reading existing records or changing stable identities | draft |

## Verification

| Principle | When it applies | Status |
|---|---|---|
| [Refactor pilots and caller verification](refactor-pilot-and-caller-verification.md) | Expanding or closing a contract change | draft |
| [Regression evidence](regression-evidence.md) | Showing a fix through its affected entry point | draft |

## Adopt or revise a principle

1. During setup, review applicable drafts together with the user. On upgrade, match obligations by purpose. Keep local wording, approvals, exceptions and links in force until the user authorizes a change. Installing a template grants no approval.
2. Agree on the rule, scope, exceptions and observable checks. Obtain [user approval](../../AGENTS.md#knowledge-base) before adding, revising or retiring a note, including changes to this catalog. Create new notes from the [template](../templates/principle.md). Leave unadopted proposals in draft.
3. For an approved rule, set `status: active` and record its local source once in frontmatter. Use `source: user YYYY-MM-DD` for direct approval on that date or `source: decisions/YYYY-MM-DD-name.md` for an accepted local decision. Link the decision in References. Confirm the source covers this wording and any exceptions. For a partially replaced decision, identify the surviving scope and follow its successor for the rest.
4. Keep an existing active rule in place while discussing a revision. On an approved retirement, mark the old note `outdated` and add a line beginning `**Replacement**` followed by a relative Markdown link to the current guidance. Link to an active successor rule, an accepted decision or the applicable instructions. Keep historical links on separate lines. Preserve the earlier approval history.
5. Update the date and the matching table row together. Register each note here once, alphabetically within its section. Include the relative subfolder path for any existing nested principle. Link from the affected workflows and architecture records. Run the [knowledge check](../how-to/write-notes.md#check-it-worked) and follow the links to confirm approval and scope. Resolve discrepancies with the user before relying on a disputed rule.
