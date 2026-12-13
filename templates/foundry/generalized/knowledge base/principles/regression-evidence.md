---
title: Regression evidence
created: 2026-12-03
updated: 2026-12-13
tags: [principles, testing]
status: active
source: template
---

# Regression evidence

## Rule

Keep a repeatable case that exposes the original failure through the affected entry point and verifies the intended behavior after the fix.

## Rationale

A test of a helper alone can pass while the sheet, macro or pack consumer still fails.

## Scope

Applies to bug fixes. When reproduction requires a running world, preserve the live case and its starting conditions so another tester can repeat it.

## Checks

- Compare the same action, inputs, role and expected outcome before and after the fix. Verify the case still detects the original failure.
- Trace a live-only case to the fixture, tested builds and observations. Identify any missing evidence explicitly.

## References

[Required fix checks](../how-to/commit-and-test.md#verify-a-fix) · [Bug record](../templates/bug.md#fix)
