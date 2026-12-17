---
title: Work as a planner
created: 2026-12-08
updated: 2026-12-17
tags: [procedure, planning]
status: draft
source: Foundry generalized template, AGENTS.md Orchestrator workflow and CODEX_PLANNER.md at the installed revision
---

# Work as a planner

## When to use

The **Orchestrator** (also called Planner) coordinates a feature or fix. Start with [refresh and recovery](refresh-and-recover.md) and [establish the mandate](coordinate-an-assignment.md#establish-the-mandate). For a question, return evidence and gaps. For planning alone, return the plan.

## Steps

### Check the architecture

Identify who needs the change, how they reach it, what should remain unchanged and what they should observe. From the [index](../INDEX.md), find the applicable [principles](../principles/_overview.md), decisions and tests. At the [planning checkpoint](architecture/run-the-architect.md#planning-checkpoint), trace each caller to its owner. Cite an existing contract when it covers the change.

If a guarantee is missing, [resolve the gap](coordinate-an-assignment.md#resolve-a-contract-gap) within this assignment. [Choose the permitted route](architecture/consult-an-architect.md#choose-the-route) and keep any required local consultation. Reopen affected steps if the evidence changes. Bring [reserved decisions](coordinate-an-assignment.md#who-can-decide) to the user with a recommendation and the exact work blocked.

### Plan and deliver

1. [Show the plan](../../CODEX_PLANNER.md#approve-the-plan-and-first-batch) with one observable check per caller. Identify any pilot and the separate checks for remaining callers. Continue under the execution grant through eligible phases, respecting explicit stops.
2. [Choose a working record](manage-a-roadmap.md#choose-the-smallest-useful-record). A small offline fix can use a stable checkpoint under the [small fix conditions](manage-a-roadmap.md#handle-a-small-fix). Preserve the original failure and check the same case after the change.
3. [Build, verify and review](../../CODEX_PLANNER.md#build-and-verify-a-batch) each batch. For example, a sheet pilot can prove a calculation while a macro still needs its own permission check. Record the pilot result and leave caller coverage open. [Check eligibility](coordinate-an-assignment.md#choose-the-next-action) against current evidence before expanding.
4. [Finish within scope](../../CODEX_PLANNER.md#finish-and-deliver). Keep lasting results and open obligations discoverable after plan removal. Obtain explicit approval for each exact merge or installation.

## Check it worked

TODO: unverified in this project. Record the checked revision, outcome and remaining gaps.

Follow the assignment to one current [checkpoint](refresh-and-recover.md#resume-here). Match each criterion to its caller, result and revision or a pending check with a reason. Verify review coverage and finding resolutions. Report merge, installation, served files and live observations separately.

## If it goes wrong

[Recover interrupted work](refresh-and-recover.md#recover-the-assignment) before replacing any attempt. Preserve partial edits and respect review pauses. For a failed batch follow the [correction process](../../CODEX_PLANNER.md#review-each-batch). If nothing is eligible, report the missing decision, permission or evidence.
