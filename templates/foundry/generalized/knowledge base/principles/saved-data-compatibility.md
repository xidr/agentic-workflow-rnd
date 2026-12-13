---
title: Saved data compatibility
created: 2026-12-03
updated: 2026-12-13
tags: [principles, architecture, persistence]
status: active
source: template
---

# Saved data compatibility

## Rule

Preserve the meaning and stable identity of supported records and references across upgrades. Define the supported versions, reader and migration owner before changing a stored shape or its meaning.

## Rationale

A new pack entry may open successfully while a link saved in an existing world points nowhere.

## Scope

Includes documents, flags, settings, saved results and published pack entries, even for content-only modules. For a delayed operation, persist its original subject and facts. Read mutable state again when the next step depends on it. Keep a legacy reader until the migration is verified and no supported input still requires it. Record the agreed handling of unsupported records.

## Checks

- Open an existing record through its normal consumer. After migration and reload, compare its type, meaning and values. Repeat or resume the migration where applicable and verify that completed changes survive.
- Follow a previously saved reference into the emitted pack. Check that it resolves to the intended entry, including after a rename or an approved identity transition.
- Before retiring a reader, account for each supported older shape and show how it is read or migrated. Check the agreed outcome for an unsupported version.

## References

[Content and compatibility](../architecture/content-and-compatibility.md) · [State and authority](../architecture/state-and-authority.md)
