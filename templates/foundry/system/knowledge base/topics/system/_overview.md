---
title: "Foundry system guide"
created: 2026-12-07
updated: 2026-12-13
tags: [foundry, system, template]
status: draft
---

# Foundry system guide

Start with `system.json`. Identify the game this package implements and the Foundry versions it supports. Record its ID, version, manifest path and first entry point in the [package map](../../architecture/current-system-map.md). Identify the world that runs this system in the [project settings](../../../AGENTS.md#what-this-is).

| Question for the system maintainer | Where to record the answer |
|---|---|
| Which document types, data models and sheets does the system register? Where does Foundry hand control to them? | Trace the manifest entry point to registration in [Foundry integration](../../architecture/foundry-integration.md). |
| Who owns a representative action? | Follow a sheet control, macro or other user action through its handler to the rule or document that produces the visible result. Record the paths and callers in [Component boundaries](../../architecture/component-boundaries.md). |
| Which rule source and variants govern that action? | Identify the source, any project-approved interpretation and how the active variant is selected in [Rules and resolution](../../architecture/rules-and-resolution.md). Link an existing decision when it explains the choice. |
| What must still work when an existing world opens after an update? | Identify saved fields or pack entries the change affects, their readers and any migration in [Content and compatibility](../../architecture/content-and-compatibility.md). |
| Can modules extend or invoke the system's behavior? | If it publishes an interface, document its entry point, readiness, inputs and supported outcomes in [Foundry integration](../../architecture/foundry-integration.md). |

Use the [system smoke checklist](../../how-to/check-a-foundry-system.md) to turn the first trace into a case someone can repeat in the designated world.

Check [system gotchas](gotchas.md) when changing a data model, migration or sheet. For translated packs, check [shared gotchas](../../gotchas.md) for Babele name collisions.
