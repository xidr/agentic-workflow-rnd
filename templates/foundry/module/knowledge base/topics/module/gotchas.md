---
title: Foundry module gotchas
created: 2026-12-07
updated: 2026-12-13
tags: [foundry, module, gotchas]
status: active
---

# Foundry module gotchas

Choose the template warnings that match what the module ships. For translated packs, including content-only modules, see Babele name collisions in [shared gotchas](../../gotchas.md). Use authorized disposable fixtures for writes and [record local findings](../../how-to/write-notes.md#record-a-gotcha) with evidence.

- **Host APIs and data may be unavailable at first use.** A host system can be installed before it initializes a lookup table, and its field paths can change between versions. For an integration that reads host data, exercise its first real lookup on each supported host version, including immediately after opening the world.
- **Item drops can discard module metadata.** Some host systems rebuild an item from their own fields when it is dropped on an actor. If the module attaches flags, drop an actual pack item onto an actor, reopen the created item and check its flags. If the module restores metadata, verify that a later refresh preserves the user's edits.
