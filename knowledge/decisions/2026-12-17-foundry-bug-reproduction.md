---
title: "Keep reproduction separate from a passing live check"
date: 2026-12-17
status: accepted
---

# Keep reproduction separate from a passing live check

## Context

In a walkthrough at `5fbfd42`, a verified disposable baseline showed the precise defect under investigation. [Verify a fix](../../templates/foundry/generalized/knowledge%20base/how-to/commit-and-test.md#verify-a-fix) required that failure. The [delivery decision](2026-12-16-foundry-verification-and-delivery.md#recover-an-interrupted-operation) required a stop and recovery. The instructions left the next offline action unclear.

## Decision

On 17 December 2026 the user chose limited offline continuation and approved implementation of the reviewed plan at `4a55a0d`. Record Fail against the intended behavior. State separately whether the declared symptom occurred. Preserve the [stop and recovery duties](../../templates/foundry/generalized/knowledge%20base/how-to/run-live-foundry-checks/run-live-foundry-checks.md#if-it-goes-wrong). Once those duties are met, existing authority can cover isolated offline work on the fix in the narrow disposable pre-fix case.

## Alternatives considered

Calling the baseline a pass would erase the regression evidence. Requiring a new permission for every offline step would duplicate a current grant. Exempting the failed run from operator recovery could leave an unexpected change or exposure unresolved.

## Consequences

The original symptom and any additional error remain visible. Missing evidence holds the fix. Stricter project limits still apply. The rule grants no live action. A candidate or pilot failure still requires recovery and a corrected installation requires its own approval.

## Related knowledge

[Respect trust and permission boundaries](../principles.md#respect-trust-permission-and-disclosure-boundaries) · [Configuration evidence](2026-12-17-foundry-test-configurations.md) · [Restricted pilots](2026-12-16-foundry-verification-and-delivery.md#when-the-required-build-is-unavailable) · [Verification](../how-to/verify-a-knowledge-base-change.md#check-foundry-note-templates)

[Maintainer decisions](../decisions/INDEX.md) · [How to record a decision](../how-to/write-knowledge-notes.md#record-a-maintainer-decision)
