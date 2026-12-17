---
title: Review an architecture design
created: 2026-12-12
updated: 2026-12-17
tags: [procedure, architecture, design, review]
status: draft
source: Foundry generalized template, architecture task index and architect workflow at the installed revision
---

# Review an architecture design

## When to use

Before either coordinator or the user adopts a change to shared ownership, caller obligations, permissions, stored identity, compatibility, write order or recovery, require a fresh, independent `reviewer-difficult` to challenge the integrated proposal. Repeat after any material revision, changed assumption or new interaction. A sufficient existing contract can be cited directly. Use [documentation review](review-architecture-documentation.md) to check a written record.

## Steps

1. **State the proposed guarantee.** The coordinator follows [assignment checks](../../../CODEX.md#delegated-work) and [review safeguards](../../../CODEX.md#review-safeguards). Give the independent reviewer the exact text or immutable revision, pinned inputs, assumptions, alternatives, constraints and open decisions. Name the caller and observable result. Include interactions between proposals. A sketch can suffice before any plan or diff exists.
2. **Look for a counterexample.** Trace another caller or affected reader. Compare its needs with the proposed owner’s responsibilities. Check who may act, what survives a reload, how existing records are interpreted and what happens after a partial failure, as applicable. Separate evidence from assumptions.
3. **Compare alternatives.** Try reusing the existing owner or a smaller change. Compare the same caller results, compatibility obligations and failure cases for each option. Identify the trade-off and any [reserved choice](../coordinate-an-assignment.md#who-can-decide).
4. **Report the consequence.** For each finding, give the disputed claim, evidence or counterexample, affected caller, smallest correction or open decision, and a check that distinguishes the outcomes. State what was reviewed and what remains unknown even when no issue was found.

## Check it worked

TODO: unverified in this project. Record the checked revision, outcome and remaining gaps.

The coordinator can show which guarantees survived challenge and how each finding was resolved for this version. For example, a viewer reopens a saved preview after access is revoked. Does the proposed owner check current access before returning saved fields? Identify the responsible component and the expected result for both authorized and revoked viewers. The user decides changes to access policy.

## If it goes wrong

Return missing decisions to the coordinator. [Resolve findings](../coordinate-an-assignment.md#resolve-findings) before adoption. Keep the decision open on a missing or unverifiable review. Neither the consulting Architect nor a Designer can supply independent review. Return findings to the main coordinator for [revision and fresh challenge](consult-an-architect.md#challenge-and-revise) when applicable. A factual trace cannot substitute for challenge, and a clean design review provides no evidence of runtime behavior or later batch review.
