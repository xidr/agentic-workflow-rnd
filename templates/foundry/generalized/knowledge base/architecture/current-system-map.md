---
title: "Current system or module map"
created: 2026-12-07
updated: 2026-12-07
status: draft
tags: [architecture, template]
---

# Current system or module map

Start at the package manifest and follow its declared entry points. Use the package boundary as the boundary of the map, including when the package is a small module.

| Package fact | Record from the target project |
|---|---|
| Identity and baseline | Package ID, system or module, manifest path, package version, source revision |
| Runtime | Supported Foundry versions, and the version actually checked |
| Entry points | Declared packs, registered scripts, hooks, user actions, exposed API, and any offline tools in scope |
| External dependencies | Foundry services, required systems/modules, optional integrations, and their supported contracts |
| First trace | One real entry point, its owner, its outcome, and its evidence |

**System example.** Start at `system.json`, follow a registered sheet action to the document or rule owner, then locate the result a player sees. **Module example.** Start at `module.json`, find where the module registers a control or hook, and follow its effect on a supported host. For a content-only module, follow a declared pack to an entry the user can open. Check what happens when an optional integration is absent if the module claims to support that case.

Publish the resulting [Level 1 map](diagrams/01-system/_overview.md) and register the trace in the [verified starting points](_overview.md#verified-starting-points).
