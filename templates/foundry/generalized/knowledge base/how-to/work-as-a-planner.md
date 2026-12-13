---
title: Work as a planner
created: 2026-12-08
updated: 2026-12-13
tags: [procedure, planning]
status: draft
source: Foundry generalized template, AGENTS.md planner workflow and CODEX_PLANNER.md at the installed revision
---

# Work as a planner

## When to use

Use this guide when the user assigns you the planner role. Start with the requested outcome. Identify who should see the change, how they will reach it, and what would demonstrate that it works. Clarify any open choice that would change the scope or acceptance checks.

## Steps

### Check the architecture

Use the [knowledge index](../INDEX.md) to find existing decisions and the [active principles](../principles/_overview.md). Run the [architecture checkpoint](architecture/run-the-architect.md#planning-checkpoint) before presenting a finished feature plan. Trace the relevant entry points to the owner and check what each caller relies on.

- **The existing architecture covers the change.** Report the owner, callers, and reason. Wait for the user to ask you to continue.
- **An architecture decision is needed.** Fill in the [architect prompt](architecture/run-the-architect.md#architect-prompt) and give it to the user. Pause the affected planning while the user takes the prompt to a separate architect chat. When the user brings the agreed decision back and asks you to continue, [resume planning](architecture/run-the-architect.md#resume-planning) from the recorded decision or the approved wording returned for a pending note. Verify the record before the affected implementation.

### Plan and deliver

1. Present the agreed scope, implementation steps, first batch, and acceptance checks. Name the affected callers and give each a check that exercises its normal entry point. Include any compatibility or migration work the decision requires.
2. Ask the user to approve the plan and first batch before implementation. If new evidence reopens an ownership or contract question during a batch, pause the affected work and repeat the checkpoint.
3. Coordinate implementation, verification, and review using the project’s [agent instructions](../../AGENTS.md) and [planner workflow](../../CODEX_PLANNER.md). Report the tested revision, results, and remaining checks. Ask for merge approval before merging.

## Check it worked

TODO: unverified in this project. Record the checked revision, outcome and remaining gaps.

Match each agreed criterion to its caller, test result and revision or a pending check with a reason. Confirm the approved plan, review findings and lasting evidence are accounted for. Report the merge, installed build and live observations separately.

## If it goes wrong

When the decision or evidence is incomplete, pause dependent work and tell the user which question remains open. If a batch fails review, follow the [correction process](../../CODEX_PLANNER.md#review-each-batch) before delivery.
