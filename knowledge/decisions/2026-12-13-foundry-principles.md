---
title: Adopt Foundry project principles locally
date: 2026-12-13
status: replaced in part
---

# Adopt Foundry project principles locally

## Context

At `46d3022` the generalized template shipped eight drafts. Planner and verification instructions required a draft on regressions. Moving an approved obligation such as recovery after a failed write into a fresh draft could silently weaken an existing installation.

## Decision

On 2026-12-13 the user approved the revised proposal after independent design review. Ship individual candidates with a checked catalog. The note owns its adoption status and local approval source. Required workflow safeguards apply independently. Match existing obligations by purpose and retain local approvals and exceptions until a replacement is authorized.

The [decision on active defaults](2026-12-13-foundry-default-principles.md) replaces the all-draft starting state and the local-source requirement for unchanged defaults. The catalog, project control over local changes and preservation of existing decisions still apply.

## Alternatives considered

Automatic activation would impose rules such as API support on packages that only ship content. One shared rulebook would make different adoption histories harder to follow. Leaving procedural steps in each principle would give maintainers several places to update the same requirement.

## Consequences

The [installed catalog](../../templates/foundry/generalized/knowledge%20base/principles/_overview.md) guides adoption. The [note check](../../templates/foundry/generalized/knowledge%20base/how-to/write-notes.md#check-it-worked) checks structure. A person still confirms the actual agreement. Test both a fresh package with no active principles and an [upgrade](../../templates/foundry/generalized/SETUP.md#upgrade-an-existing-package) with approved local exceptions.

## Related knowledge

[Preserve local decisions](../principles.md#preserve-local-decisions-unless-their-replacement-is-authorized) · [One authoritative home](../principles.md#give-each-subject-one-authoritative-home) · [Maintainer decisions](INDEX.md)
