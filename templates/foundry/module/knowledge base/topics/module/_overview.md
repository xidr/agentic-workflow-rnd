---
title: "Foundry module guide"
created: 2026-12-07
updated: 2026-12-14
tags: [foundry, module, template]
status: draft
---

# Foundry module guide

Start with `module.json`. Describe what users gain when the module is enabled. Record its ID, version, supported Foundry versions, host-system requirements and dependencies in the [package map](../../architecture/current-system-map.md). Distinguish declared compatibility from host versions actually checked.

Trace each contribution affected by the change. A control that uses a changed pack entry needs both traces below. A setting unrelated to the pack needs only the runtime trace.

| What does the module supply? | First trace |
|---|---|
| Runtime behavior | Follow a declared script to the hook, setting, control or API it registers. Identify what Foundry or the host supplies, what the module handles, and what the user sees. Record the boundary in [Foundry integration](../../architecture/foundry-integration.md). |
| Packaged content | Follow a pack declaration to its path and document type, then identify the affected entry and any saved link or control that uses it. Record the entry’s identity, any host-specific fields and what must survive updates in [Content and compatibility](../../architecture/content-and-compatibility.md). This trace also works for a module with no scripts. |

For any persistent write, record which setting, flag or document changes and who may change it in [State and authority](../../architecture/state-and-authority.md). If an integration is optional, document what users can still do without it and where the module implements that behavior.

Identify the test world and its host system in the [project settings](../../../AGENTS.md#what-this-is). Use the [module smoke checklist](../../how-to/check-a-foundry-module.md) to check each affected contribution there.

Check [module gotchas](gotchas.md) for host integrations and item drops. For translated packs, including content-only modules, check [shared gotchas](../../gotchas.md) for Babele name collisions.
