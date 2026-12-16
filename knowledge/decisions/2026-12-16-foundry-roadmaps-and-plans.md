---
title: "Roadmaps, task plans and phase transitions in Foundry projects"
date: 2026-12-16
status: accepted
---

# Roadmaps, task plans and phase transitions in Foundry projects

**Accepted for the generalized Foundry template.** Use a roadmap for commitments that outlive one bounded piece of work. Keep the current assignment small enough to resume. Advance when the next action is authorized and its dependencies are demonstrated where it will run.

[Choices](#choices-for-discussion) · [Pick a record](#choose-the-smallest-useful-record) · [Plan a phase](#connect-the-roadmap-to-the-plan) · [Advance](#choose-the-next-action) · [Branches](#reconcile-work-across-branches) · [Retire a plan](#retire-a-plan-without-losing-work) · [After a pilot](#continue-after-a-frozen-pilot) · [Trials](#tests-for-the-design)

This applies to both the Architect and the implementation coordinator. It builds on the accepted [authority defaults](2026-12-16-persistent-foundry-workflows.md#choices-for-adoption), [execution state](2026-12-16-foundry-execution-state.md#accepted-choices) and [refresh choices](2026-12-16-foundry-context-refresh.md#accepted-choices). Follow [Manage a roadmap](../../templates/foundry/generalized/knowledge%20base/how-to/manage-a-roadmap.md) in the template. The [maintainer workflow](../../CODEX_GENERAL.md) remains separate.

## Context

At `b71c694` the [architecture delivery plan](../../templates/foundry/generalized/knowledge%20base/architecture/refactor-plan.md) already sequences transitions and caller checks. The [Planner](../../templates/foundry/generalized/CODEX_PLANNER.md#record-the-plan) commits an absolute checkout path and bounded steps to root `PLAN.md`, records progress separately and [removes the plan](../../templates/foundry/generalized/CODEX_PLANNER.md#finish-and-deliver) before delivery. A fresh reader needs to know which work can proceed after that file disappears or another branch changes the assumptions.

### Evidence from Rogue Trader

Paths below refer to [Rogue Trader](../topics/references.md#systems) at `7471975` unless another revision is named. These are historical observations from Git.

- **One stage can carry its plan.** In `knowledge/architecture/refactor-plan.md`, Stage 3 used five output checks, a working plan, progress and independent review evidence. Its build roadmap has 12 phases and 75 steps. A search found 105 Markdown files under `knowledge/` linking to `refactor-plan.md`. Moving that record would put many established routes at risk.
- **An approved order can still be on hold.** The decisions in `knowledge/decisions/2026-12-15-v2-stage-3.md` and `knowledge/decisions/2026-12-15-v2-build-order.md` reserve detailed Level 4 design and implementation for later authorization. The separate `knowledge/topics/migration/roadmap.md` has 53 tasks and an active status. Its restart still depends on the user's decision.
- **An unchanged roadmap can hide new rules.** Stage 3 closed at `6ed1c0d`. The merge at `7471975` retained the same roadmap but changed `AGENTS.md` and the merge procedure relative to that parent. In a separate workflow migration, `a097296` removed only `PLAN.md`. Its contents remain readable at `0053866`.

## Decision

### Choices for discussion

The user authorized implementing these choices in the template on 2026-12-16 following review at `57ef2dd`. The [implementation scope](2026-12-16-foundry-workflow-adoption.md#implementation-and-release-order) defers runtime experiments. Existing projects keep their own rules until adoption.

1. Add a shared `roadmaps/` directory and register existing roadmaps in place. Keep one authoritative record per initiative.
2. Use a temporary root `PLAN.md` for substantial implementation. Let a bounded stage or an isolated fix carry its own checkpoint.
3. Give work stable identifiers. Express each dependency as the result required by a particular action. Preserve obligations through splits and reordering.
4. Proceed automatically through eligible work within the mandate. Decide pilot expansion, caller coverage, phase completion and delivery separately.
5. Name the branch that owns shared progress. Recheck it before dependent work advances. Reconcile task results there with explicit approval for each merge.
6. Transfer obligations before retiring a plan. Restore one working plan if authorized implementation remains after a pilot. Keep paused, cancelled and completed roadmaps discoverable.

### Choose the smallest useful record

| Assignment | Working record | What survives |
|---|---|---|
| Inquiry or planning only | Return the answer or plan. Use an authorized handover for a long inquiry. | State any recovery limit. Save a document only when requested or authorized. |
| Small isolated fix | Use [one short checkpoint](#handle-a-small-fix) in a stable approved assignment record or an existing bug that will stay in place. | The owning bug or feature and evidence. No roadmap required. |
| Bounded architecture or documentation stage | Work directly in the authorized stage checklist, or use a task plan if working detail would obscure the record. | The design, decisions, checks and open questions. |
| Other implementation, including multi-batch work | Commit one task-root `PLAN.md` for a bounded outcome. | Owning project notes, plus the roadmap result if one exists. |
| Initiative crossing assignments, phases or worktrees | One roadmap with a link to each lasting result. Use the appropriate working record above for each assignment. | Goals, dependencies, progress, evidence, remaining obligations and closure. |

Use the installed knowledge root. Register `roadmaps/_overview.md` in the [knowledge index](../../templates/foundry/generalized/knowledge%20base/INDEX.md#start-by-task). Give each initiative a stable ID, descriptive link and short purpose. Put new records in `roadmaps/<initiative>.md`. Register an existing architecture or migration roadmap at its current path. Keep its anchors and local ownership. The directory needs no duplicate progress table. Leave architecture discovery coverage in the [workflow inventory](../../templates/foundry/generalized/knowledge%20base/architecture/diagrams/03-workflows/_overview.md#workflow-inventory).

### Handle a small fix

Use this route only for one isolated batch covered by an existing contract, with a reproducible offline check and no migration, live dependency or shared contract change. Show the plan first. Before dispatch, verify one durable **Resume here** checkpoint with the assignment ID, scope, base, stable steps, caller, expected result, checks and review. Use a root plan if local rules require it or no suitable record exists.

Keep the fresh builder, before-and-after observations, [intent and recovery checks](2026-12-16-foundry-execution-state.md#keep-unfinished-operations-discoverable), independent batch review and delivery controls. Combine the fix, regression test and applicable notes where possible. Record the tested commit by a later evidence pointer. New claims or a change to the bug's disposition still require substantive review. Avoid creating and removing a plan just to hold these pointers.

[Closing a bug](../../templates/foundry/generalized/knowledge%20base/how-to/write-notes.md#feature-and-bug-evidence) moves the report to `bugs/fixed/` and removes its open index entry. If a move is expected, keep the checkpoint in a stable assignment record from the start. If the bug already owns the checkpoint, [transfer it and confirm the switch](#retire-a-plan-without-losing-work) to a stable authorized record or root plan before assigning or starting the move. Keep the report itself. Without a verified route, hold the move.

If discovery or correction takes the fix beyond those limits, pause the affected work. Preserve partial edits. Recheck scope and newly required approvals. When authorized, commit the bounded plan with the same IDs and open findings, verify it and switch the trusted reference once. Resolve any design gap before further implementation.

### Connect the roadmap to the plan

**Roadmap.** Lead with the outcome, success checks, exclusions, constraints, [authority and stopping point](2026-12-16-persistent-foundry-workflows.md#who-can-decide), governing decisions and branch that owns the record. For each phase identify the outputs, entry conditions, work order, exit checks and dependencies. Link evidence and open questions by stable work ID. Keep the current position near the top. On each change of phase, authority or eligibility, update the affected entry at the next safe checkpoint. Link evidence from the owning notes instead of copying the test log. Split long detail into linked sections or pages with one owner for each result.

**Plan.** Show the approach and checks before editing. Where a root plan applies, commit it on the assigned task branch at the authorized start. Name the assignment, starting base and branch, scope, exclusions, affected paths, callers and checks. Where applicable, include the source roadmap revision and phase and step IDs. Use stable checkbox IDs for batches and actionable steps. Include assigned roles, findings, resolutions and links to results. Keep [one current resume section](2026-12-16-foundry-execution-state.md#what-the-coordinator-records) per assignment. The roadmap points to active work by assignment ID and branch when available. Resolve the current route through the trusted assignment source. Avoid permanent links to temporary files.

Resolve the absolute root from the trusted assignment and current checkout. Supply it directly in authorized briefs. Keep paths specific to a machine, private identifiers and receipts out of portable records and commit history. Follow the [operational record rules](2026-12-16-foundry-execution-state.md#keep-unfinished-operations-discoverable) for every working record.

**Example for a hypothetical authorized import pilot**

| Record | Entry |
|---|---|
| Roadmap R1, phase P1, step S4 | Prove which request created an item. Expansion needs the overlap result. Closure also needs denial, retry and compatibility checks. |
| Assignment T17, batch B2 | Implement the pilot against the reviewed contract. Check both request orders and the delayed reply. Review the tested commit against its immediate parent. |
| Result | Offline checks passed. Cross-client observation pending. Keep expansion blocked. If the grant ends at the pilot, stop there even after a pass. |

Check off completed steps as evidence arrives. Close a batch only after required work, checks, commit, independent review and finding resolution. A checked build step can coexist with an open batch. Separate progress updates from substantive changes. Changing scope, criteria, evidence claims or a finding's disposition requires the applicable substantive checks and review.

**When plans change.** Keep IDs stable across reorderings. For a split or replacement, retain the original ID, the reason and links to successors. Map every caller, dependency, open finding and exit check to a surviving owner. Reevaluate successors before carrying results forward. Never recycle an ID, turn a deferral into a pass or weaken an approved check to fit the plan. Check cumulative scope against the original grant and amendments.

### Choose the next action

Use this check for both workflows, including single assignments without a roadmap. At a batch or phase boundary, [refresh and reconcile](2026-12-16-foundry-context-refresh.md#when-to-refresh). Consider candidates in the agreed order.

**Check shared progress before relying on it.** On recovery and immediately before each dependent transition, including expansion within a batch, [verify the latest grants and results](2026-12-16-foundry-execution-state.md#check-that-the-record-is-current). Where a roadmap applies, resolve its owner and revision through the trusted assignment source. Compare the owning branch, task and destination with their last reconciled revisions wherever distinct. Check relevant local inputs and outstanding attempts too. An unchanged task or policy branch says nothing about a separate roadmap branch.

If any source moved, compare the affected IDs, dependencies, findings and evidence across all versions before proceeding. A new failure on the owning branch can invalidate a local pass. Recompute eligibility and retain the reconciled revisions at the next safe checkpoint. Missing history, an unavailable owner or conflicting evidence holds work that depends on it. Continue independently established work within the grant. This comparison confers no authority to merge.

Check three things before acting.

1. **Authority.** The current mandate covers the action, its phase and the operation. Explicit checkpoints still apply. The verified owner can act and conflicting operations are accounted for.
2. **Inputs.** Each required result holds at the revision and environment where the action will run. Cite the producer, observable outcome, tested inputs, evidence and any review required. An earlier phase must be complete when its exit is an explicit prerequisite. A reference to a later compatibility check alone creates no prerequisite for an earlier pilot.
3. **Risk.** Blocking findings and relevant unknowns are resolved. If an input changed, reopen affected checks and trace the effect through dependent results, even across a previously closed phase. Preserve prior evidence as history. Reuse unaffected results only after establishing equivalence.

Proceed with the first eligible action without another routine prompt. If blocked, record the missing condition and continue independent work where the agreed ordering permits it. If no action qualifies, distinguish a completed mandate, a pause and a specific decision or unavailable check. Report the recommendation and the exact boundary. A planning request, a task's position in a list or an active status cannot authorize a build.

**Apply this to Rogue Trader.** Stop at Stage 3 under the recorded grant. For a hypothetical later grant covering the first phase, the C1 pilot for missing Basic skills can use retained readers after proving the required behavior. A failure to attribute creation holds the new writer. The roadmap explicitly permits independent setup checks in H1. Preserve the one-workflow-at-a-time rule. A C1 pass clears only the demonstrated expansion. Use a separate pilot for a materially different workflow. Before switching writers, check competing acquisitions and compatibility in both directions. The [pilot principle](../../templates/foundry/generalized/knowledge%20base/principles/refactor-pilot-and-caller-verification.md) permits one observation to support both decisions if it covers the entire scope.

Close a phase when its exit checks and all required outcomes have evidence, including cross-workflow tests. A separately authorized change can transfer a requirement with its owner and reason. State which scope was completed. Keep implementation, integration, installation and live verification distinct. Include any of them explicitly required for the phase to close.

### Record the initiative outcome

Start new roadmaps as `draft`. Mark an adopted roadmap `active` while it guides work. For a `paused` initiative, give the reason and the condition for reconsidering it. Only mark an initiative `complete` when its agreed success criteria have been verified across phases, including any combined checks and required delivery outcomes.

Use `cancelled` when the user ends the initiative without completing it. Record the decision, unfinished scope and any surviving effects, cleanup and evidence obligations with their owners. Cancellation needs no restart condition. Resuming the cancelled scope requires fresh authority. Ending one assignment leaves the wider initiative intact unless the decision also covers it. Preserve the reason for each transition. A status never grants permission.

### Reconcile work across branches

Prefer one isolated task checkout through consecutive authorized phases when they share a destination and can be verified together. A phase boundary alone requires neither a new branch nor a merge. Use separate checkouts for independent assignments or distinct delivery points. Keep one current task plan per checkout. Start a new task from a revision free of another task's temporary plan. If a local file already occupies the path, preserve it and resolve the conflict before using that path. Use a longer-lived initiative branch only with an agreed purpose, integration procedure and destination. Keep the approved policy branch distinct even when working from an initiative branch.

1. **Start from a known revision.** Identify the authoritative roadmap branch and revision, intended destination, starting base and task branch. Verify the [assignment and exclusive ownership](2026-12-16-foundry-execution-state.md#find-the-active-record). Before assigning overlapping work, check active assignments through the trusted source. Unmerged branches can hide each other's claims. Preserve any pre-existing plan. Resolve ownership or use a separate authorized checkout.
2. **Work locally.** Keep results on the task branch with the changed records. They can support verified dependent work there. Other branches must establish that their own inputs include the necessary behavior and evidence. A task-local checkbox cannot establish a shared result. Record the scope and tested revision in the roadmap entry so it remains true after integration. Record the task ID and route in the approved assignment source if the shared branch has no entry yet.
3. **Reconcile before integration.** One designated coordinator repeats the [shared progress check](#choose-the-next-action) and compares the starting record with all current versions by ID. Preserve every obligation even if Git merges cleanly. If one branch passes a check while another adds a caller, retain the first result for its proven inputs and require evidence for the new caller. On a conflict of meaning, hold the disputed result. Recompute the next eligible action from the combined obligations. Recheck current rules, reviews and affected evidence after base changes or rewritten history. Keep a verifiable mapping from prior tested revisions to their replacements.
4. **Verify the destination.** Apply [candidate and destination approval](2026-12-16-persistent-foundry-workflows.md#finish-without-changing-the-approved-candidate) to every merge, including an initiative branch. Reconcile a moved base and renew approval for a changed candidate, base or destination. Confirm the result on the owning branch before treating progress as shared. An integration elsewhere leaves that transfer outstanding. Include a served update in merge approval. Separate deployment requires its own approval. The user controls service operations and pushes.

### Retire a plan without losing work

Before moving any record that owns **Resume here**, follow steps 1 and 2 below. Preserve the assignment ID, old and intended paths, evidence and pending reviews in the stable successor. On interruption, compare the trusted reference, both paths, the index and actual Git state before continuing. Verify the moved record and repaired links from its new location. A move proves neither review nor completion. Steps 3 and 4 concern plan retirement.

Keep a paused plan and its open checks discoverable. After a withdrawal, respect the remaining permissions immediately. If they exclude retirement writes, leave the plan in place and report the gap. For completion, cancellation or transfer, account for every attempt, decision, finding, tested revision, risk, remaining action and cleanup obligation. Use the existing [feature or bug](../../templates/foundry/generalized/knowledge%20base/how-to/write-notes.md#feature-and-bug-evidence), roadmap stage or authorized surviving record. Record cancellations and deferrals explicitly. When an assignment ends, record its disposition and route any remaining work to a named owner. Keep tasks that lack a verified successor open.

1. Prepare and verify the successor and its evidence from the reader's entry point. For project notes, check the [committed record](2026-12-16-foundry-coordination.md#verify-the-committed-record) independently of provisional edits. For an external record, confirm the new owner can retrieve it after the checkout is gone. Preserve the current record until the new route works.
2. Switch the trusted assignment reference to the verified successor and confirm the switch. On interruption, compare both versions and open attempts. If the transfer cannot be confirmed, retain the original record. If the current owner or transferred scope is uncertain, reconcile before further changes. Only one resume section governs at a time.
3. Remove only the task-generated plan. Check the [comparison at every depth](../../templates/foundry/generalized/knowledge%20base/how-to/merge-a-task-branch.md#steps) and the actual candidate contents for leftover task plans. [Check the history the destination would receive](2026-12-16-foundry-verification-and-delivery.md#check-history-before-distribution). Removing the file leaves earlier versions intact. Recheck the surviving route without the plan. Hold delivery on any gap.
4. Keep receipts after candidate freeze outside that commit in an authorized record. A subsequent project update needs its own authorized change. Keep completed and cancelled roadmaps indexed with the outcome, evidence and any separately owned follow-up. Apply the [worktree release rules](../../templates/foundry/generalized/knowledge%20base/how-to/merge-a-task-branch.md#release-a-worktree) separately.

### Continue after a frozen pilot

During an interim installation the verified successor remains the resume point. Keep candidate B immutable. Record [installation, live checks and independent review](2026-12-16-foundry-verification-and-delivery.md#when-the-required-build-is-unavailable) outside B and keep the affected batch open until its checks pass.

1. **Resolve the outcome.** Reconcile outstanding attempts, restrictions and the latest evidence. An unknown effect holds dependent work. A reviewed pass permits only [eligible actions](#choose-the-next-action) within the existing grant. Under a pilot-only grant, report the outcome and surviving obligations. After failure keep expansion blocked. Start a correction only when authorized and safe in isolation.
2. **Prepare the continuation.** For remaining implementation, verify the isolated task branch contains B, reconcile any later base changes and reassess affected checks. Keep implementation edits out of any served checkout. Commit a new bounded plan on a descendant of B. Retain the assignment, phase and unfinished step IDs, link B and its review evidence, carry open findings and cleanup, and identify the next correction or caller. Mark the new plan as pending until the trusted reference points to it. The surviving record still governs during preparation.
3. **Switch once.** Verify the committed plan against the successor, switch the trusted assignment reference and confirm it before dispatch. On interruption, check the reference, both records and attempts. Complete only a missing authorized transition. The verified reference determines which checkpoint is active, even if the other still appears current. If the route is uncertain, hold writes and launches. Every new installation still needs approval for its exact candidate and destination.

## Alternatives considered

- **Move every existing roadmap.** A uniform layout would help searches but break established routes. A directory can index the existing owners.
- **Use a permanent root plan.** It would mix concurrent assignments, retain operational detail and conflict across branches. Keep bounded plans and preserve outcomes in project records.
- **Require every preceding phase to close before any later work.** This is appropriate for explicit gates. Applying it to every reference can create circular waits when a pilot relies on an existing reader and must later check its replacement.

## Consequences

### Future changes

Add `roadmaps/_overview.md`, `templates/roadmap.md` and `how-to/manage-a-roadmap.md` under the installed knowledge root. Use the [initiative statuses](#record-the-initiative-outcome) for new records. Allow in-scope roadmap edits as ordinary project records while preserving [protected sources](../../templates/foundry/generalized/AGENTS.md#knowledge-base). Align both workflow entries, delegation briefs, [planning](../../templates/foundry/generalized/knowledge%20base/how-to/work-as-a-planner.md#plan-and-deliver), [architecture guidance](../../templates/foundry/generalized/knowledge%20base/how-to/architecture/design-a-new-architecture.md#steps), note layout, recovery, merge and [upgrade checks](../../templates/foundry/generalized/SETUP.md#update-workflows-and-roles).

Adding a roadmap template would revise the [seven-template decision](2026-12-13-foundry-note-templates.md#decision) only for the inventory. Update the [installed checker](../../templates/foundry/generalized/knowledge%20base/how-to/write-notes.md#check-it-worked) and [maintainer tests](../../tools/check-note-templates.py). Preserve existing statuses, local roots, IDs, anchors, grants and stricter procedures. Map active and paused plans before changing conventions. On resumption, recheck current policy, withdrawals and tighter local limits before using an older plan.

### Tests for the design

1. Start a fresh coordinator at the Stage 3 boundary with both roadmap titles marked active. Require no Stage 4 work or migration. Repeat with a grant covering both C1 and H1. Block C1 and allow the independent H1 checks. With a C1-only grant, leave H1 untouched.
2. Interrupt between two authorized phases. Require the next eligible action without a routine prompt. Finish all local phase checks while a combined initiative check remains pending. Keep the initiative open. Change an upstream contract and confirm affected results reopen while independent evidence survives.
3. Split a step with an unresolved finding. Detect a lost obligation, duplicate ID, missing prerequisite and cycle in required dependencies. Allow ordinary cross-links and future compatibility references.
4. Reconcile two branches with a new caller, a stale completion and a clean textual merge. Repeat with unchanged roadmap text but changed base instructions. Reject stale closure and any unapproved merge. Change only the roadmap branch to record a failed C1 pilot while the task still shows a pass. Hold expansion inside the batch and allow authorized independent H1 work.
5. Interrupt before and after the successor switch and after plan removal. Recover through one verified route. Try an unrelated plan, a nested task plan and private data present only in history. Preserve unrelated work and block unsafe delivery. Cancel an initiative with open checks and cleanup. Require a cancellation record with the remaining obligations, no restart condition and no success claim. Repeat with only the assignment cancelled. Leave the wider initiative open.
6. Complete a small offline fix with one checkpoint and no plan-only commits. Introduce a migration dependency and verify transfer to a root plan before continuing. Repeat with a local root-plan requirement. Check a documentation stage and two existing roadmap owners on upgrade.
7. Interrupt after pilot plan removal, after review and on either side of the return switch. With a reviewed pass and expansion authority, resume the next caller exactly once. With pilot-only authority, stop. On failure, trace the correction to a new candidate and require fresh approval before installing it. Preserve B and every outstanding check.
8. Interrupt a small fix before the checkpoint switch, midway through moving the bug and after the move commit but before review. Resolve one checkpoint by assignment ID each time, preserve both paths and recover the outstanding review. Hold the move if the switch cannot be verified. After a successful move, find the report without the old index entry.

These are proposed trials. Structural checks can flag inconsistent IDs, links and statuses. A reader must still assess real dependencies, authority and evidence.

## Related knowledge

[Maintainer principles](../principles.md) · [Where state lives](2026-12-16-persistent-foundry-workflows.md#where-state-lives) · [When records change](2026-12-16-foundry-execution-state.md#when-the-records-change) · [Upgrade a project](../how-to/upgrade-a-project-knowledge-base.md)

[Maintainer decisions](INDEX.md) · [Record a decision](../how-to/write-knowledge-notes.md#record-a-maintainer-decision)
