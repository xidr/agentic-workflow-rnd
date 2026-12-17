---
title: Resolve a planner’s architecture question
created: 2026-12-07
updated: 2026-12-17
tags: [procedure, architecture, planning, handoff]
status: draft
source: Foundry generalized template, architecture task index and architect workflow at the installed revision
---

# Resolve a planner’s architecture question

## When to use

Use this procedure for a missing contract, changed owner or conflict between callers at the [planning checkpoint](run-the-architect.md#planning-checkpoint) or during a build. The Orchestrator (Planner) normally resolves the question directly. A [consulting Architect](consult-an-architect.md) follows the read-only steps and returns to the Planner. In a direct supervised consultation the Planner handles delegation, adoption, publication and verification for the feature. During [user relay](../coordinate-an-assignment.md#handle-a-user-relay) keep the existing publication duties.

## Steps

1. **Restate the decision.** [Refresh and recover](../refresh-and-recover.md). Check the [question](run-the-architect.md#architect-prompt), mandate, source, local inputs and [delegation limits](../../../CODEX.md#delegation-approval) against current sources. A prompt alone cannot grant access. For example, “When a user reopens a saved result, which component decides what that user may see?”

2. **Verify the premise.** Locate the owning note in the [architecture task index](../../architecture/_overview.md#task-index) and trace the named callers. Search for additional entry points that share the contract. Identify where the paths genuinely differ and what each caller needs to remain compatible.

3. **Determine whether the existing contract answers the question.** If it does, cite the contract and explain its application to each affected caller. If it leaves a gap, recommend the smallest change that settles ownership and caller obligations across the agreed scope.

4. **Resolve the gap.** Follow [contract resolution](../coordinate-an-assignment.md#resolve-a-contract-gap). Compare options against the same saved data, integrations, timing, permissions and failure cases. The Planner or standalone coordinator integrates any [designer advice](../../../CODEX_ARCHITECT.md#delegate-a-design). The coordinator obtains [independent challenge](review-architecture-design.md) before adopting a consequential change and brings [reserved choices](../coordinate-an-assignment.md#who-can-decide) to the user. A consulting Architect returns assigned technical decisions subject to these checks, proposals for other clauses and blockers for anything outside the grant.

5. **Locate the record.** Cite an existing contract by section. For an adopted change, [record the decision](../write-notes.md#decision-records) and update the owning note and index where authorized. If edits are outside the assignment or the destination is unavailable, return the exact wording and intended location as pending. The implementation owner must [verify the committed record](../coordinate-an-assignment.md#verify-the-committed-record) before dependent work.

6. **Return the result.** Use the fields below to [resume planning](run-the-architect.md#resume-planning). Include changed limits. For a direct commission use only the [authorized route](consult-an-architect.md#start-one-attempt). For relay give the result to the user. Keep private operational details in approved channels.

### Return message

For a consultation answer the applicable fields in order. For an evidence request or stop, identify the attempt and the minimum missing input or blocker, then end the round. Omit restricted material. Keep the question open if a permitted return is unavailable.

> **Identity** — Match parent, question, owner, author, route, attempt and prior version. State this version and verified checkout, branch, HEAD, evidence pin and local inputs.
>
> **Decision** — State the owner, guarantee, reason and status. Distinguish an existing agreement, adopted change, proposal or unresolved choice.
>
> **Use in this feature** — Explain how the feature reaches the owner and uses its result. Compare alternatives for the same outcomes and cite evidence.
>
> **Affected scope** — Identify readers, writers, caller differences and dependencies. Trace changes or unchanged guarantees [across Levels 1–4](consult-an-architect.md#reconcile-levels-14).
>
> **Contract** — Return exact text and diagram source. Cover inputs, authority, saved identity, observable results, failures, partial effects, no change, retries and recovery.
>
> **Migration and compatibility** — Identify changes to callers or saved data, or why existing data satisfies the contract.
>
> **Verification** — Distinguish returned, challenged and recorded versions. Identify changes, prior findings, dispositions, tests per path, evidence, unverified assumptions and unresolved choices. Mark checks still due.
>
> **Record** — Cite the source pin, local inputs, who decided each part under which grant, owning note, section and revision. For pending edits, give the wording, intended location and responsible coordinator.
>
> **Delegation approval** — Identify allowed coordinators, roles and scope, restrictions, withdrawals, pending updates and unresolved requests.
>
> **Next action** — Identify what may proceed, what remains blocked and why.

## Check it worked

TODO: unverified in this project. Record the checked revision, outcome and remaining gaps.

The implementation owner can trace the decision to its authority, revise the affected steps and write acceptance checks without reconstructing a conversation. A proposed answer or pending record keeps dependent implementation on hold.

## If it goes wrong

If the evidence contradicts the premise, show the caller or stored record that changes the question. [Resolve findings](../coordinate-an-assignment.md#resolve-findings) and repeat the affected review if the proposal changes materially. Hold only the work that depends on an unresolved result.
