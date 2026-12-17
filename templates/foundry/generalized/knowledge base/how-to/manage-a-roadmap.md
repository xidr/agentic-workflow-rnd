---
title: Manage a roadmap
created: 2026-12-16
updated: 2026-12-17
tags: [procedure, planning, roadmaps]
status: draft
source: Foundry coordinator workflows and knowledge base rules at the installed revision
---

# Manage a roadmap

## When to use

Use this guide from either workflow to choose a working record, coordinate phases or hand over unfinished work. Establish the [mandate](coordinate-an-assignment.md#establish-the-mandate) and [recover existing work](refresh-and-recover.md#recover-the-assignment) first. Preserve stricter local requirements. A roadmap can describe a future build even when the grant ends at design.

## Steps

### Choose the smallest useful record

| Assignment | Where to work |
|---|---|
| Inquiry or planning only | Return the answer or plan. Use an authorized handover for a long inquiry and state any recovery limit. Save a document only when authorized. |
| [Small isolated fix](#handle-a-small-fix) | Keep a short checkpoint in a stable approved assignment record or an existing bug that will stay in place. |
| Bounded architecture or documentation stage | Work directly in the authorized stage checklist. Use a task plan if working detail would obscure the lasting result. |
| Other implementation | Commit one temporary task-root `PLAN.md` on the assigned isolated branch at the authorized start. |

For commitments crossing assignments, phases or worktrees, also keep **one roadmap per initiative**. Find its owner in [Initiative roadmaps](../roadmaps/_overview.md). Register existing owners in place. For new ones copy the [starter](../templates/roadmap.md) to `roadmaps/<initiative>.md` and register its ID, link and purpose. Keep discovery coverage in the [workflow inventory](../architecture/diagrams/03-workflows/_overview.md#workflow-inventory).

### Handle a small fix

Use this exception for one isolated batch under an existing contract with a reproducible offline check, no migration, live dependency or shared contract change. Show the plan. Before dispatch verify one durable [Resume here](refresh-and-recover.md#resume-here) with ID, scope, base, stable steps, caller, expected result, checks and review. Use a root plan when required locally or lacking a stable checkpoint.

Keep the [active writer mode](coordinate-an-assignment.md#activation), before and after observations, [operation safeguards](refresh-and-recover.md#before-a-consequential-action), regression check, notes, independent [batch review](coordinate-an-assignment.md#run-a-batch) and delivery controls. Add a later pointer to the tested commit. If [closing a bug](write-notes.md#feature-and-bug-evidence) will move the report, use a stable checkpoint from the start or [transfer it](#retire-a-plan-without-losing-work) before assigning the move. Keep the report.

If the fix grows beyond these limits, pause affected work and preserve partial edits. Recheck scope and approvals. When authorized, transfer the same IDs and open findings to a committed root plan. [Resolve any contract gap](coordinate-an-assignment.md#resolve-a-contract-gap) before resuming.

### Connect the roadmap to the plan

1. **Name the outcome.** Lead with current position, ownership, success checks, exclusions, constraints, scope and stopping point. Link the governing decisions and identify the owning branch. Give each phase entry conditions, outputs, order and exit checks. Link evidence and open questions by ID. Keep long results with their owners.
2. **Specify dependencies.** In the starter's Work table use a unique ID for each step and phase exit. Use letters and digits, with dots, underscores or hyphens after the first character. Keep the header and one line per row. In Requires list mandatory IDs from this table separated by spaces, or `-` for none. Name the exact producer result, inputs, caller and environment in the work description or linked detail. Keep future compatibility references and ordinary links out of Requires.
3. **Record results.** Start each row as `pending` with `-` for missing evidence. For `passed` or `failed` link the tested revision, observation and required review. For `transferred` cite authority, reason and successor obligations. Update all affected prerequisites. A transfer cannot satisfy a dependency. Keep IDs stable through reordering. On a split retain the old ID and map every caller, dependency, open finding and exit check to a successor. Reevaluate each result. Never recycle IDs.
4. **Bound the plan.** Name the assignment, base revision, branch, exclusions, paths, callers, checks and roles. Include the roadmap revision, phase and step IDs when applicable. Give each batch and step a stable checkbox ID. Keep one [checkpoint](refresh-and-recover.md#resume-here) and link findings, resolutions and results. Identify active assignments on the roadmap by ID and branch. Resolve temporary records through the trusted assignment source. Supply the actual absolute root directly in authorized briefs. Keep private details and machine paths out of portable records and history.

For example, a pilot may prove attribution before widening to other callers. Record compatibility as a separate phase requirement. In a root plan use top-level batches with indented steps.

```md
- [ ] B2 Verify the import pilot
  - [x] S1 Check both request orders and the delayed reply offline
  - [ ] S3 Observe attribution across two clients
  - [ ] S4 Resolve findings from independent review
```

Check off a step on evidence. Close a batch only after required work, checks, commit, independent review and finding resolution. Keep progress pointers separate from changes to scope, criteria, evidence claims or dispositions, which require substantive checks and review.

### Reconcile work across branches

1. Verify exclusive ownership through the trusted source, including overlapping assignments elsewhere. Record the roadmap branch and revision, starting base, task branch and destination. Prefer one task checkout across consecutive phases with a common destination and compatible verification. Separate independent assignments or delivery points. Start clear of another task's plan. Preserve conflicts. Agree the purpose, integration procedure and destination before using an initiative branch. Keep policy ownership explicit.
2. Record each result with scope and tested revision on the task branch. Use it there only for proven inputs. At recovery and before every dependent transition, including expansion within a batch, [choose the next action](coordinate-an-assignment.md#choose-the-next-action). Recheck the owning branch even if task and policy tips stayed still. Record reconciled revisions and changes of phase, authority or eligibility at the next safe checkpoint. A newer failed pilot can block expansion while an independent authorized check proceeds.
3. Before integration one coordinator compares the starting record with all current versions by ID, even after a clean textual merge. Preserve added callers and findings. Keep earlier passes only for demonstrated inputs. Map rewritten revisions to tested originals. Recheck rules, evidence and reviews, then recompute eligibility. Hold disputed results and dependencies with missing history or unavailable owners.
4. Apply [merge approval](merge-a-task-branch.md) separately to every merge, including an initiative branch and any served update. Reconcile a moved base and renew approval for a changed candidate, base or destination. Confirm the result on the owning branch before sharing progress. Track outstanding integrations and [installation](deploy-to-live.md) separately.

### Record the initiative outcome

Start at `draft`. Mark an adopted roadmap `active` while it guides work. Record every transition and its reason. For `paused`, identify the condition for reconsideration. A status grants no permission.

Close a phase only on evidence for all required outcomes and exit checks, including cross-workflow tests. A separately authorized transfer must identify who owns the remainder and which scope closed. Keep pilot expansion, caller coverage, implementation, integration, installation and live verification distinct. Mark the initiative `complete` only after all agreed success criteria across phases pass, including combined and required delivery checks.

Use `cancelled` when the user ends the initiative without completion. Record the decision, unfinished scope, surviving effects, evidence and cleanup obligations with owners. No restart condition is needed. Resumption requires fresh authority. Ending an assignment alone leaves the wider initiative intact. Retain all roadmap entries in the registry.

### Retire a plan without losing work

Keep paused work discoverable. Respect withdrawals immediately. Leave the plan in place if retirement writes are excluded. For completion, cancellation or transfer, account for every attempt, decision, finding, tested revision, risk, remaining action and cleanup obligation. Name owners for deferrals and record the assignment outcome. Use steps 1–2 before moving any checkpoint owner.

1. Prepare the surviving feature, stage, stable assignment record or approved external handover. Preserve the assignment ID, old and intended paths, evidence and pending reviews. Mark the incoming checkpoint `## Pending handover` until the switch. [Verify the committed route](coordinate-an-assignment.md#verify-the-committed-record) from the reader's entry, or confirm the successor can retrieve the external record after checkout removal. Preserve the original.
2. Switch the trusted assignment reference once and confirm it. Only the verified reference governs. Mark the old section inactive and the new one `## Resume here` where authorized. For a move, verify the record, repaired links and index from its new path. Keep review outstanding until demonstrated.
3. Remove only the task-generated plan. Inspect the [comparison at every depth](merge-a-task-branch.md#steps), actual candidate contents and history the destination would receive. Deletion leaves earlier versions intact. Verify the surviving route again without the plan. Hold delivery on any gap.
4. After candidate freeze keep receipts in an authorized record outside that commit. Later project edits need a new authorized change. Apply [checkout release](merge-a-task-branch.md#release-a-worktree) separately.

### Continue after a frozen pilot

Keep the installed candidate immutable. Its verified successor remains the checkpoint. Record installation, live checks and independent review outside the candidate. Keep the batch open until all required checks pass.

1. Reconcile outstanding attempts, restrictions and evidence. Stop at a pilot-only grant even on success. Unknown effects or failure block expansion. Start a correction only when authorized and safe in isolation.
2. For remaining authorized implementation, verify the isolated task branch contains the candidate. Reconcile later changes and reassess checks. Commit one pending plan on a descendant, preserving assignment, phase and unfinished IDs, review links, findings and cleanup. Identify the next correction or caller. Keep edits out of served checkouts.
3. Verify that plan against the successor and [switch once](#retire-a-plan-without-losing-work) before dispatch. Recheck eligibility. Each installation still needs approval for its exact candidate and destination.

## Check it worked

TODO: unverified in this project. Record the tested revision, evidence and remaining gaps.

Follow the [index](../INDEX.md) through the registry to the owning result, then resolve one assignment checkpoint. Run the [note check](write-notes.md#check-it-worked). Compare obligations before and after splits and transfers. Inspect real dependencies, caller coverage, authority and evidence manually. Confirm a failed rerun blocks expansion and a pending combined check prevents completion.

## If it goes wrong

- **Interrupted transfer or move.** Compare the trusted reference, both records, paths, index, actual Git state and open attempts. Preserve the old route until the switch is verified. Complete only a missing authorized transition. Hold writes and launches if ownership or scope is unclear.
- **Older local conventions.** Map active and paused plans before changing formats. Review legacy notices, unknown aliases and local checkpoint rules with the approved inventory. Preserve existing plans, grants and stricter limits. Recheck current policy, restrictions and withdrawals before relying on an old plan.
