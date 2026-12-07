---
title: Public module API
created: 2026-12-03
updated: 2026-12-03
tags: [principles, architecture, api]
status: active
source: public module API decision agreed on 2026-12-02
---

# Public module API

Expose supported module actions and rule extensions through the documented, versioned `game.rogueTrader.api`. A module can use the supported behavior without importing system internals or patching a class. A public action uses its feature's ordinary workflow, permission checks and result contract. Preserve existing arguments, results, errors, readiness and permissions. Make compatible additions discoverable and give incompatible changes a versioned transition. [Public API decision](../decisions/2026-12-02-public-module-api.md), [scripting API](../topics/system/scripting-api.md)

Add an extension for a concrete module use case. Name its consumer, inputs and result, and define how contributions combine and how failures are handled. Setup publishes API availability, the API owns discovery, versioning and registration, and the feature owns the calculation and any persisted result. [Public API decision](../decisions/2026-12-02-public-module-api.md)

## Check

Verify the documented action through its ordinary and module callers. Exercise a new extension from an installable module through its affected consumers and check its composition and failure cases. [Launcher penetration pilot](../features/rt-launcher-penetration.md)
