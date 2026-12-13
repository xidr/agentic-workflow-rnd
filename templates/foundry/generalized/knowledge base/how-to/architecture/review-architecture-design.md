---
title: Review an architecture design
created: 2026-12-12
updated: 2026-12-13
tags: [procedure, architecture, design, review]
status: draft
source: Foundry generalized template, architecture task index and architect workflow at the installed revision
---

# Review an architecture design

## When to use

Before the user adopts a proposal, obtain independent review if it changes shared ownership or caller obligations, permissions, stored identity, compatibility, write ordering or recovery from failure. Repeat when a revision changes those risks. A question already answered by an accepted contract can return directly to the planner. For the accuracy and usability of a written record, use [documentation review](review-architecture-documentation.md).

## Steps

1. **State the proposed guarantee.** Start with the proposal, source revision, assumptions, alternatives, constraints and open decisions. Name the caller and the observable result. A new component can be reviewed from a sketch before any code exists.
2. **Look for a counterexample.** Trace another caller or affected reader. Compare its needs with the proposed owner’s responsibilities. Check who may act, what survives a reload, how existing records are interpreted and what happens after a partial failure, as applicable. Separate evidence from assumptions.
3. **Compare alternatives.** Try reusing the existing owner or a smaller change. Compare the same caller results, compatibility obligations and failure cases for each option. Identify the trade-off the user needs to settle.
4. **Report the consequence.** For each finding, give the disputed claim, evidence or counterexample, affected caller, smallest correction or open decision, and a check that distinguishes the outcomes. State what was reviewed and what remains unknown even when no issue was found.

## Check it worked

TODO: unverified in this project. Record the checked revision, outcome and remaining gaps.

The architect can explain which choices survived review and which changed. For example, a viewer reopens a saved preview after access is revoked. Does the proposed owner check current access before returning saved fields? Identify the responsible component and the expected result for both authorized and revoked viewers. The user decides the policy.

## If it goes wrong

If the proposal cannot settle an important case, return the missing decision to the architect. Recheck the affected paths after a revision. A reviewer’s recommendation cannot approve the design or establish runtime behavior.
