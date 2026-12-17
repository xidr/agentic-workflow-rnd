---
title: "Trace note registration from the live index"
date: 2026-12-17
status: accepted
---

# Trace note registration from the live index

## Context

The installed checker at `7e9c866` credited any link from an overview. Two disconnected overviews could register each other. An archived overview could be the only way into a current area. In both cases the check passed even though a reader starting at the index could miss the entire area.

## Decision

On 17 December 2026 the user requested implementation of the reviewed plan at `4da788c`. Trace registrations from the current index through reachable area overviews. Keep [registration requirements](../../templates/foundry/generalized/knowledge%20base/how-to/write-notes.md#rules) distinct from general navigation and from record types that require a specific entry.

## Alternatives considered

Counting every reference would allow incidental mentions to register records. Requiring a direct index entry for each subject would flatten established package and architecture guides. Both would change how maintainers organize an area.

## Consequences

A single new entry can reconnect a whole area, including overviews with links back to each other. Reports and archived material remain searchable. Existing projects that use another type of register need a local mapping before adopting the check.

## Related knowledge

[Registration tests](../how-to/verify-a-knowledge-base-change.md#check-foundry-note-templates) · [Package boundary](2026-12-17-foundry-package-boundary.md) · [Verify from the reader’s entry point](../principles.md#verify-from-the-readers-entry-point)

[Maintainer decisions](INDEX.md) · [How to record a decision](../how-to/write-knowledge-notes.md#record-a-maintainer-decision)
