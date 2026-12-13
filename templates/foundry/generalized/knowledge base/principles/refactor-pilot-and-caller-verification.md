---
title: Refactor pilots and caller verification
created: 2026-12-03
updated: 2026-12-13
tags: [principles, architecture, testing]
status: active
source: template
---

# Refactor pilots and caller verification

## Rule

Decide separately whether a refactor can expand beyond its pilot and whether every caller in scope has been verified. Keep closure open while any caller lacks evidence.

## Rationale

A pilot can prove a shared calculation while missing a second caller's permission or persistence requirements.

## Scope

Applies to refactors with a pilot or multiple callers. Use a real caller for each materially different workflow. Matching contracts can share pilot evidence. If the pilot covers the entire scope, its evidence can support both decisions.

## Checks

- For expansion, identify prerequisites, any required baseline, the expected and observed result, and which callers may proceed. After a failure, repeat the pilot against the correction before expanding.
- For closure, trace every caller and its intentional differences to results at the tested revision. Distinguish automated checks from live observations and name the roles used.

## References

[Architecture delivery plan](../architecture/refactor-plan.md) · [Design a new architecture](../how-to/architecture/design-a-new-architecture.md)
