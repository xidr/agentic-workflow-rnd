---
title: "Tie each live result to the setup that produced it"
date: 2026-12-17
status: accepted
---

# Tie each live result to the setup that produced it

## Context

At `5fbfd42` the module checklist asked for normal use and a repeat with the optional package disabled. Starting with that package disabled could yield two fallback runs. Recording modules once for the build could also hide which settings each action used. This is a walkthrough of the instructions. Actual package behavior was unobserved.

## Decision

On 17 December 2026 the user approved implementation of the reviewed plan at `4a55a0d`. Keep one [results table](../../templates/foundry/generalized/knowledge%20base/how-to/run-live-foundry-checks/run-live-foundry-checks.md#check-it-worked) per build. Group shared values and identify every varying setup in the role and action cell. Require evidence for each applicable configuration. Preserve the [preflight and operator rules](2026-12-16-foundry-verification-and-delivery.md#check-for-effects-before-the-first-trigger).

## Alternatives considered

One list of modules for an entire build loses changes within a run. Repeating every input in every row makes differences harder to spot. A separate column would require changing the shared table and its callers.

## Consequences

A second fallback result cannot establish an enabled integration. Earlier evidence still describes what was observed. Leave unsupported coverage pending. The example check can catch missing or ambiguous labels. Only the operator and test evidence can establish which configuration actually ran.

## Related knowledge

[Module smoke checks](../../templates/foundry/module/knowledge%20base/how-to/check-a-foundry-module.md#steps) · [System smoke checks](../../templates/foundry/system/knowledge%20base/how-to/check-a-foundry-system.md#steps) · [Keep knowledge grounded in evidence](../principles.md#keep-knowledge-grounded-in-evidence) · [Verification](../how-to/verify-a-knowledge-base-change.md#check-foundry-note-templates)

[Maintainer decisions](../decisions/INDEX.md) · [How to record a decision](../how-to/write-knowledge-notes.md#record-a-maintainer-decision)
