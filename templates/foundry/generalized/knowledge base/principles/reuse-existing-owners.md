---
title: Reuse existing owners
created: 2026-12-03
updated: 2026-12-13
tags: [principles, architecture]
status: active
source: template
---

# Reuse existing owners

## Rule

Use the existing owner when its contract fits. Share the rule or prepared fact that callers must agree on and keep each caller's distinct policy with that caller.

## Rationale

Duplicated calculations can drift. Combining operations just because they write the same field can bypass a permission check or change who receives the result.

## Scope

Applies when adding a caller or extracting shared behavior. Before extracting a write operation for reuse across workflows, demonstrate a second distinct workflow with equivalent behavior. Private refactoring within one workflow requires no second caller.

## Checks

- Compare callers through their normal entry points. A sheet and a macro may require the same total while allowing different users to initiate the action.
- For writes, compare requesters, authority, original subjects, audience, retry identity, persisted receipts and recovery. Keep differences explicit and share only the parts that agree.

## References

[Component boundaries](../architecture/component-boundaries.md) · [State and authority](../architecture/state-and-authority.md)
