---
title: Run the architecture checkpoint as a planner
created: 2026-12-02
updated: 2026-12-17
tags: [procedure, architecture, planning]
status: draft
source: Foundry generalized template, architecture task index and planner workflow at the installed revision
---

# Run the architecture checkpoint as a planner

## When to use

The Orchestrator (Planner) checks the architecture before presenting a finished feature plan. Repeat when a new caller, changed assumption or implementation discovery puts the contract in doubt. Resolve technical gaps in this assignment. Keep any [stricter consultation or approval rule](../../../AGENTS.md#hard-rules).

## Steps

### Planning checkpoint

[Refresh and recover](../refresh-and-recover.md). For a mid-build discovery, first [pause affected work](../coordinate-an-assignment.md#resolve-a-contract-gap). Account for the writer, partial edits and blocked successors.

1. **State the intended behavior.** Describe what the user should be able to do and through which entry points. For example, a document action may be available from both a sheet and a macro.
2. **Find the owner.** Look up the behavior in the [architecture implementation index](../../architecture/_overview.md#task-index). Read the owning architecture note and trace the affected entry points in code. Identify what each caller relies on, including stored results or hooks where relevant.
3. **Compare the request with the approved contract.** Can the current owner deliver the requested behavior while preserving what its callers rely on? Cite the code and [active principles](../../principles/_overview.md) that determine your answer. If [Architecture first](../../principles/architecture-first.md) is active, show how each contract obligation will be checked.
4. **Record the conclusion.** Use the [working record](../manage-a-roadmap.md#choose-the-smallest-useful-record) or the reply for read-only planning. Check [who can decide](../coordinate-an-assignment.md#who-can-decide) against the cumulative effect.

#### Checkpoint report

- **Draft approach** — Observable outcome and proposed implementation.
- **Existing contract and owner** — Architecture note, code path, symbol and source revision.
- **Affected callers** — Entry points, obligations and checks.
- **Architecture adjustment needed** — Yes or no, with evidence and the next step.

| Answer | When it applies | Next step |
|---|---|---|
| **No** | The approved contract covers the behavior and callers agree on its meaning. | Cite the contract and [continue](#resume-planning). Leave private details such as a helper to the authorized writer. |
| **Yes** | A contract is missing, its behavior or owner must change, or callers make conflicting assumptions. | Frame the [question](#architect-prompt) and [resolve it](resolve-a-planner-architecture-question.md). Keep dependent work on hold. |

### Architect prompt

Use these fields for the current assignment or the [selected consultation route](consult-an-architect.md#choose-the-route). Give the user the question for a requested or mandatory relay. For a direct consultation, check the [grant](consult-an-architect.md#check-the-grant) and [start one attempt](consult-an-architect.md#start-one-attempt). Share only permitted inputs. Keep sensitive identifiers in the authorized private exchange.

> **Identity** — Give the parent and child IDs, question owner, assigned Architect, route, attempt, prior version, revision requested and permitted return channel.
>
> **Question** — Which owner or shared guarantee must be settled for this outcome?
>
> **Mandate** — Identify the assignment, user goal, exact delegated clauses, exclusions, fixed agreements, open assumptions, limits and stopping point.
>
> **Source** — Give the approved repository, absolute linked root, exact branch and full HEAD, separate source pin, authorized local inputs, owning note and code path.
>
> **Approach and evidence** — Describe the proposal if any, affected entry points, conflicting examples, caller obligations and checks.
>
> **Delegation approval** — Give the grant reference, permitted evidence and disclosures, allowed operations, roles, project limits, withdrawals, pending updates and unresolved requests.
>
> **Output** — Name the affected levels and publication destinations, expected caller checks, previous findings and dependencies. Request the [return fields](resolve-a-planner-architecture-question.md#return-message) or the precise missing evidence.
>
> Follow the project’s `AGENTS.md` and “Resolve a planner’s architecture question”. Return the decision or open question, evidence and pending work.

### Resume planning

[Refresh](../refresh-and-recover.md) on return. Check the [result](resolve-a-planner-architecture-question.md#return-message) against the source, current mandate, agreements and review evidence. Reconcile [delegation limits](../../../CODEX.md#handoffs-and-host-approvals) and apply withdrawals immediately.

Revise affected steps, dependencies and checks for the owner, caller differences and migration obligations. Include any pending recording step. [Verify the committed contract](../coordinate-an-assignment.md#verify-the-committed-record) before dependent implementation. Reassess provisional edits. [Continue eligible work](../coordinate-an-assignment.md#choose-the-next-action) through the agreed stopping point. A planning request ends with the plan.

## Check it worked

TODO: unverified in this project. Record the checked revision, outcome and remaining gaps.

The finished plan names the approved contract and its owner, identifies the affected callers, and gives an acceptance check for each behavior the change could affect.

## If it goes wrong

If code and documentation disagree, show the discrepancy with a concrete caller. Keep the affected steps open until the evidence, required challenge and decision are in place. Continue independent work within current limits.
