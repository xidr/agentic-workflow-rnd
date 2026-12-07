---
title: Foundry system gotchas
created: 2026-12-07
updated: 2026-12-07
tags: [foundry, system, gotchas]
status: active
---

# Foundry system gotchas

Use this page for traps in the game data and sheets the system owns. For behavior common to systems and modules, see [Shared Foundry gotchas](../../gotchas.md).

- **Data model cleaning can hide data loss in a test.** Construction can change the input object in place, and a numeric field can clamp or round an input that then passes validation. Build from a copy, retain the original fixture, and assert the resulting values.
- **Saved documents can retain retired types and fields.** A renamed actor type can leave existing actors without their model. Removing a field from the schema can leave its old value in stored items. Open documents saved under the previous schema and check that the expected type, values and readers still work after any migration.
- **Sheet saves can persist a derived modifier.** An edit form populated with a prepared value can write that value back as the base. With the modifier active, save an unrelated edit, reopen the sheet, then remove the modifier and check that the original base value returns.
