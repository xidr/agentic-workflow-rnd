---
title: "Warn, don't block"
created: 2026-12-03
updated: 2026-12-03
tags: [principles, rules]
status: active
source: decisions/2026-11-19-warn-not-block.md
---

# Warn, don't block

All new Rogue Trader features let the player proceed when a game rule limit is exceeded, such as an unmet prerequisite, an over-budget choice, an out-of-range attack, or an extra action. Show the warning inline before confirmation and persist a GM-visible marker on the resulting chat card for an action or roll, or on the sheet for a build or loadout.

Required inputs, Foundry permissions and ownership, duplicate-application protection, and schema and data integrity checks still enforce strict refusals. Game-rule refusals that predate the decision stay in place until the affected workflow is revisited or scheduled for cleanup.

Verify that the player sees an inline warning, can confirm, and the GM can see the persisted marker. Verify that a technical guard still rejects the action when its conditions fail.

[Accepted decision](../decisions/2026-11-19-warn-not-block.md)
