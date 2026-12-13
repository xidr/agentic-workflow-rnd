---
title: Foundry system gotchas
created: 2026-12-07
updated: 2026-12-13
tags: [foundry, system, gotchas]
status: active
---

# Foundry system gotchas

These template warnings cover game data and sheets the system owns. Follow [shared gotchas](../../gotchas.md) for cross-package behavior and [record local findings](../../how-to/write-notes.md#record-a-gotcha) with evidence. Use authorized disposable fixtures for writes.

- **Data model cleaning can hide data loss in a test.** Construction can change the input object in place, and a numeric field can clamp or round an input that then passes validation. Build from a copy, retain the original fixture, and assert the resulting values.
- **Saved documents can retain retired types and fields.** A renamed actor type can leave existing actors without their model. Removing a field from the schema can leave its old value in stored items. [Check the migration](../../how-to/verify-a-data-migration.md) with documents saved under the previous schema. Compare their types, stored values and normal readers after reload.
- **Schema fields can collide with inherited properties.** In a v14 Item model, `parent` can resolve to the owning Item even when the source holds a different value under that key. Construct a model with a distinctive field value and compare the stored value with what the application reads. Check proposed field names against the model’s inherited properties.
- **Sheet saves can persist a derived modifier.** An edit form populated with a prepared value can write that value back as the base. With the modifier active, save an unrelated edit, reopen the sheet, then remove the modifier and check that the original base value returns.
