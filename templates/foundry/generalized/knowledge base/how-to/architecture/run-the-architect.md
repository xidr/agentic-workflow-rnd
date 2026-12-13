---
title: Run the architecture checkpoint as a planner
created: 2026-12-02
updated: 2026-12-13
tags: [procedure, architecture, planning]
status: draft
source: Foundry generalized template, architecture task index and planner workflow at the installed revision
---

# Run the architecture checkpoint as a planner

## When to use

Run this checkpoint before presenting a finished feature plan. Repeat it if a builder discovers that the approved design leaves a shared behavior or its ownership unresolved.

The checkpoint answers one question: does the existing approved architecture cover the requested change?

## Steps

### Planning checkpoint

1. **State the intended behavior.** Describe what the user should be able to do and through which entry points. For example, a document action may be available from both a sheet and a macro.
2. **Find the owner.** Look up the behavior in the [architecture implementation index](../../architecture/_overview.md#task-index). Read the owning architecture note and trace the affected entry points in code. Identify what each caller relies on, including stored results or hooks where relevant.
3. **Compare the request with the approved contract.** Can the current owner deliver the requested behavior while preserving what its callers rely on? Cite the code and [active principles](../../principles/_overview.md) that determine your answer. If [Architecture first](../../principles/architecture-first.md) is active, show how each contract obligation will be checked.
4. **Report the checkpoint to the user.** Use the format below and wait for their response.

#### Checkpoint report

- **Draft approach:** <user-visible outcome and proposed implementation>
- **Existing contract and owner:** <architecture note, code path, and symbol>
- **Affected callers:** <entry points and what each relies on>
- **Architecture adjustment needed:** <Yes or No, with the reason>

| Answer | When it applies | Next step |
|---|---|---|
| **No** | The approved contract covers the behavior and callers agree on its meaning. The builder can choose local details, such as a private helper. | Wait for the user to say to continue. Then write the finished plan and request plan approval. |
| **Yes** | A contract is missing, its behavior or owner must change, or callers make conflicting assumptions that the current architecture leaves unresolved. | Include a completed architect prompt in the report. The user takes it to a separate architect session. |

### Architect prompt

Give the user a prompt that makes sense in a fresh session. Fill in the paths, revision, evidence, and question before handing it over.

> Act as the architect in this chat. Review the architecture for <feature or family> at <repository or worktree path and revision>.
>
> The user wants <observable behavior and constraints>. My proposed approach is <approach>. The current owner is <path and symbol>. Its documented contract is <note and section>.
>
> The affected entry points are <callers and what each relies on>. The evidence is <code, tests, observations, or conflicting examples>.
>
> **Delegation approval** — <standing, task-specific or none. Include the service, confirmed setup or uncertainty, allowed roles, material, repeat work, task-only or lasting restrictions, revocations, pending setting updates and requests. Omit account identifiers.>
>
> Please settle this question: <specific decision about ownership or shared behavior>.
>
> Start at the architect guide in the project’s `AGENTS.md` and follow “Resolve a planner’s architecture question.” Check for other affected callers, settle the design with me, and give me a decision I can take back to the planner.

### Resume planning

When the user brings back the architect’s decision and asks you to continue, verify the decision against the cited source and user agreement. Locate the recorded note by checkout and revision, or include pending wording and its destination as the first affected plan step. Verify the approved record in the feature checkout before implementing the dependent change. Use the agreed owner, caller obligations, migration scope, and verification cases in the finished plan. Ask the user to approve that plan separately.

Before delegating again, reconcile the returned [delegation approval](../../../CODEX.md#delegation-approval) with this chat’s setup and the user’s instructions. Apply withdrawals and narrower limits immediately. Resolve any uncertainty about the affected permission before relying on it.

If a builder raised the question mid-batch, identify which plan steps the decision changes and revise those steps before resuming the affected work.

## Check it worked

TODO: unverified in this project. Record the checked revision, outcome and remaining gaps.

The finished plan names the approved contract and its owner, identifies the affected callers, and gives an acceptance check for each behavior the change could affect.

## If it goes wrong

If code and documentation disagree, show the discrepancy with a concrete caller. If the architect’s return leaves a question open, take that specific question back to the user before planning the affected steps.
