---
title: Public package API
created: 2026-12-07
updated: 2026-12-13
tags: [principles, architecture, api]
status: active
source: template
---

# Public package API

## Rule

Publish a supported entry point with a named owner, discovery and readiness rules, and documented arguments, results, errors and permissions. Route actions through the ordinary workflow and its permission checks.

## Rationale

Another package can rely on a public action across upgrades or call it without opening the sheet. Either route must preserve the same guarantees.

## Scope

Applies to systems and modules that offer an API to other packages. Give incompatible changes a versioned transition. For extensions, specify how contributions combine and how failures surface.

## Checks

- Exercise the published action from a supported consumer. Compare allowed and denied outcomes with the ordinary workflow, including any stored effects.
- Check the documented response before readiness and for unavailable or unsupported integrations where applicable. Verify a real extension's composition and failure cases.
- During a transition, exercise a supported older caller and the replacement entry point.

## References

[Foundry integration](../architecture/foundry-integration.md) · [Content and compatibility](../architecture/content-and-compatibility.md)
