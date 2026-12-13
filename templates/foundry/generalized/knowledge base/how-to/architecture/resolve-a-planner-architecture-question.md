---
title: Resolve a planner’s architecture question
created: 2026-12-07
updated: 2026-12-13
tags: [procedure, architecture, planning, handoff]
status: draft
source: Foundry generalized template, architecture task index and architect workflow at the installed revision
---

# Resolve a planner’s architecture question

## When to use

Use this procedure in the architect session when the user brings a question from the [planner’s architecture checkpoint](run-the-architect.md#planning-checkpoint). The planner needs a decision about a missing contract, a change of owner, or conflicting caller requirements before finishing the feature plan.

## Steps

1. **Restate the decision.** Read the planner’s requested behavior, draft approach, revision, known callers, and evidence. Check the [delegation approval](../../../CODEX.md#delegation-approval) carried in the prompt against this chat’s setup and the user’s current instructions before assigning work. Return any changes in the handoff. Express the unresolved question in one sentence. For example, “When a user reopens a saved result, which component decides what that user may see?”

2. **Verify the premise.** Locate the owning note in the [architecture task index](../../architecture/_overview.md#task-index) and trace the named callers. Search for additional entry points that share the contract. Identify where the paths genuinely differ and what each caller needs to remain compatible.

3. **Determine whether the existing contract answers the question.** If it does, cite the contract and explain its application to each affected caller. If it leaves a gap, recommend the smallest change that settles ownership and caller obligations across the agreed scope.

4. **Settle the choice with the user.** [Review consequential proposals independently](review-architecture-design.md#when-to-use) before adoption. Explain any material consequences for saved data, integrations, permissions, timing, or migration. Identify a verification case for each affected path. Ask the user to resolve open choices before recording the decision as approved.

5. **Locate the decision record.** Cite an existing contract by section. For an agreed change, update the owning note and implementation index only in an authorized destination. If the planner has no feature checkout yet or edits are outside the assignment, mark the note update pending. Return the exact agreed wording, user agreement and intended note and section. The planner must include the recording step and verify the record before affected implementation.

6. **Return the decision.** Fill in the return message below. Give it to the user to paste into the original planner chat.

### Return message

> **Decision:** <agreed owner and contract, with the reason>
>
> **Use in this feature:** <how the feature reaches the owner and uses its result>
>
> **Affected scope:** <callers, entry points, and intentional differences>
>
> **Migration and compatibility:** <required changes to callers or saved data, or why existing data already satisfies the contract>
>
> **Verification:** <test or live check for each affected path; identify evidence already available and checks still pending>
>
> **Record:** <source revision, user agreement and existing or updated note, section, checkout and revision or unstaged changes. For pending edits, give the exact wording, intended location and responsible planner>
>
> **Delegation approval** — <standing, task-specific or none. Include the service, confirmed setup or uncertainty, allowed roles, material, repeat work, task-only or lasting restrictions, revocations, pending setting updates and requests. Omit account identifiers.>
>
> Continue planning with this decision.

## Check it worked

TODO: unverified in this project. Record the checked revision, outcome and remaining gaps.

A planner in a separate session can locate the decision, use it to revise the affected steps, and write acceptance checks without reconstructing the architect conversation. The user approves the finished feature plan separately.

## If it goes wrong

If the evidence contradicts the planner’s premise, show the caller or stored record that changes the question. If a material choice remains open, return that choice and its consequences to the user before issuing a final handoff.
