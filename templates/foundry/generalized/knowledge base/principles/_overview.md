---
title: Project principles
created: 2026-12-07
updated: 2026-12-16
tags: [principles, workflow]
status: active
---

# Project principles

Read the matching notes before planning, designing or reviewing a change. Each note owns its status. An **active** principle applies only within its stated scope. A **draft** is a candidate. An **outdated** note preserves history and links to its replacement. [Hard rules](../../AGENTS.md#hard-rules) and required workflow checks apply even if every principle is a draft.

## Inherited defaults

Fresh installations start with all nine supplied principles active. `source: template` identifies an unchanged default at its supplied path. For example, a pack-only module must preserve supported references. The defaults alone require no new API, additional locales or write operations. A refactor whose pilot covers every affected caller can use the same evidence for expansion and closure.

The Origin column identifies which rules the project still inherits. Use `template` only for unchanged defaults inherited at setup. Use `local` for project rules, including drafts, local revisions and retirements. Older three-column rows count as local. Use each note’s Scope and the package’s [project settings](../../AGENTS.md#what-this-is) to choose applicable checks. A template source records origin only. It grants no permissions.

## Architecture

| Principle | When it applies | Status | Origin |
|---|---|---|---|
| [Architecture first](architecture-first.md) | Establishing the contract for runtime behavior | active | template |
| [Public package API](public-module-api.md) | Publishing a supported interface for other packages | active | template |
| [Reuse existing owners](reuse-existing-owners.md) | Sharing a rule or operation across callers | active | template |

## Compatibility and integrity

| Principle | When it applies | Status | Origin |
|---|---|---|---|
| [Authorized writes and safe retries](authorized-writes-and-safe-retries.md) | Changing state, retrying an action or recovering after interruption | active | template |
| [Player-facing localization](languages.md) | Checking promised locales, translated content and fallbacks | active | template |
| [Respect information visibility](information-visibility.md) | Storing or showing information to a restricted audience | active | template |
| [Saved data compatibility](saved-data-compatibility.md) | Reading existing records or changing stable identities | active | template |

## Verification

| Principle | When it applies | Status | Origin |
|---|---|---|---|
| [Refactor pilots and caller verification](refactor-pilot-and-caller-verification.md) | Checking a pilot or a refactor across callers | active | template |
| [Regression evidence](regression-evidence.md) | Showing a fix through its affected entry point | active | template |

## Adopt or revise a principle

1. On a fresh installation, apply the [inherited defaults](#inherited-defaults) directly. On upgrade, match obligations by purpose. Preserve local statuses, wording, approvals, exceptions and links until the user authorizes a change. Present additions and revisions for adoption.
2. Agree on the rule, scope, exceptions and observable checks. Obtain [user approval](../../AGENTS.md#knowledge-base) before adding, revising or retiring a note, including changes to this catalog. Create new notes from the [template](../templates/principle.md). Leave unadopted proposals in draft.
3. For a locally approved rule or a change to an inherited rule, set `status: active` and record the local source in frontmatter, replacing any `source: template`. Use `source: user YYYY-MM-DD` for direct approval on that date or `source: decisions/YYYY-MM-DD-name.md` for a user-approved decision. For a [decision with several clauses](../how-to/write-notes.md#follow-replacements-by-clause) or one that shares a page with a roadmap or checkpoint, cite the current named user clause, for example `source: "decisions/2026-12-16-access.md#visibility"`. Link it in References. Follow every replacement to its grant and verify the wording and exceptions independently. A coordinator’s technical decision cannot approve a protected change.
4. Keep an existing active rule in place while discussing a revision. On an approved retirement, mark the old note `outdated` and add a line beginning `**Replacement**` followed by a relative Markdown link to the current guidance. Link to an active successor rule, a current user-approved decision (including its clause fragment where applicable) or the applicable instructions. Record user approval for the retirement itself. Roadmaps, task records and advisory notes cannot replace a rule. On a shared page, cite only an independently approved surviving user clause by its fragment. Keep historical links on separate lines. Preserve the earlier approval history. For an inherited rule, record its origin in the retirement explanation and remove `source: template`.
5. Update the date, status and catalog origin together. Change the origin to `local` when taking ownership of an inherited rule. Register each note here once, alphabetically within its section. Include the relative subfolder path for any existing nested principle. Link from the affected workflows and architecture records. Run the [knowledge check](../how-to/write-notes.md#check-it-worked) and follow the links to confirm approval and scope. Resolve discrepancies with the user before relying on a disputed rule.
