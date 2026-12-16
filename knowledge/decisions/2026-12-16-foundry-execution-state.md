---
title: "Durable execution state for Foundry assignments"
date: 2026-12-16
status: accepted
---

# Durable execution state for Foundry assignments

**Six design choices accepted for the generalized Foundry template.** A new coordinator should be able to identify the last proven result, work still at risk and the next permitted action without the original chat. See the [accepted choices](#accepted-choices) and the [interrupted review example](#example-after-a-mid-batch-interruption).

This refines the durable records policy in the [four defaults](2026-12-16-persistent-foundry-workflows.md#choices-for-adoption). Implementation is pending. This decision selects no storage mechanism or location, grants no access and changes no installed instructions.

## Context

The [current Planner](../../templates/foundry/generalized/CODEX_PLANNER.md#record-the-plan) commits a task plan, records progress separately and removes the plan before delivery. [Continuation](../../templates/foundry/generalized/CODEX.md#continuing-in-another-session) also relies on conversation history. Neither source alone survives every transition.

Two examples from [Rogue Trader](../topics/references.md#systems) at `7471975` show why the next action needs its own evidence.

- At `0053866`, the native delegation migration plan marked Batch 2 complete while step 5 still required plan removal and candidate verification. Its parent `5a45640` was the subject of the recorded finish review. The next commit `a097296` removed only `PLAN.md`. These commits distinguish reviewed content, a progress update and cleanup. They cannot establish approval to merge.
- At `20b42ba`, the V2 roadmap directed the Architect to check the final comparisons and consider adopting the build order. At `6ed1c0d`, the same section recorded Stage 3 complete and C1 conditional on separate approval. The stage carried its own working plan. The scope in `knowledge/decisions/2026-12-15-v2-stage-3.md` still controls the stopping point. See “Resume here” in `knowledge/architecture/refactor-plan.md` at both commits.

## Decision

### Accepted choices

On 2026-12-16 the user approved these six choices in the maintainer chat after reviewing the design at `a47dd70`.

1. Keep one authoritative **Resume here** section per active assignment.
2. Keep the assignment identifier stable across sessions, branch changes and worktree transfers.
3. Preserve a durable record of intent before every consequential operation.
4. Use private operational storage where necessary, with explicit approval for its location and access.
5. Before resuming, reconcile recorded state with actual work, ownership and outstanding operations.
6. Transfer all remaining obligations to a surviving record before retiring a plan.

These choices preserve the limits of each assignment. A read-only inquiry can use a permitted handover in its report. Disclose any resulting gap in unattended recovery.

**Proposed implementation.** The routes, field names, journal layout, examples and checks below illustrate how to apply the choices. Storage, client support and access remain to be settled separately.

### Find the active record

Start with the assigned project and a stable assignment identifier. Retain the same identifier across compaction, checkout moves and authorized transfers. Give a new assignment its own identifier even if it reuses a branch name. The trusted assignment source identifies the project, authoritative policy branch, current task branch, owning document and whether private records must be consulted. An existing project register, a user-confirmed assignment or an approved task service can provide this route. Reuse an existing feature or roadmap step ID when it identifies exactly one assignment.

1. Follow the project entry rules and resolve the current assignment. Compare the actual linked checkout and branch with the assignment. A roadmap can direct the reader to the task by identifier and branch. Avoid a link to a temporary plan on a different branch.
2. Open **one** current section. Use root `PLAN.md` for a bounded implementation. For a self-contained architecture or documentation stage, use the working stage itself. A small fix can use a short plan without a roadmap. Keep the [existing project records](2026-12-16-persistent-foundry-workflows.md#where-state-lives) responsible for lasting facts.
3. Resolve the current grant and amendments through the trusted source, and check any designated private record for outstanding operations across **all** runs of this assignment. Also inspect the actual work and destination when relevant. Never select a task by modification time. If identity or ownership is ambiguous, keep investigation read-only until resolved.
4. Before reusing a checkout or acting on a shared destination, confirm through the trusted assignment source that earlier conflicting work has released it and this assignment has exclusive use for the affected operation. Keep that claim through reconciliation. A review in another task can still prohibit checkout writes. If release or exclusivity is uncertain, hold conflicting work. Share the conflict status without exposing another assignment’s private records. Reusing a branch name alone transfers neither obligations nor authority.

The user or approved project setup determines how a new session finds these sources. An assignment must identify any required private channel before the first operation that relies on it. If that channel is lost, the surviving route must still tell the next reader to look for it. A reference in an editable plan can help locate evidence. It cannot grant permission or redirect the coordinator to a different policy branch or private location. When the original chat is the only evidence for a grant, preserve progress and confirm just the missing authority before depending on it.

### What the coordinator records

Keep the section short enough to read before opening the detailed evidence. The following fields express the minimum questions. Omit inapplicable detail. Preserve an explicit unknown where missing evidence would change the next action.

| Field | What a fresh coordinator needs |
|---|---|
| Assignment | Stable ID, Architect or implementation coordinator, intended outcome, current phase, batch and step IDs, owning record. Session identity stays private. |
| Authority | Reference to the approved scope and stopping point, applicable amendments, restrictions, user decisions still pending and the actions each blocks. Include the last checked policy revision. Recheck current limits. |
| Work | Task branch, starting base revision, latest relevant content revision, historical evidence pin if different and any known partial edits. Reconstruct the actual checkout from the assignment. |
| Evidence | Last proven result, tested inputs, links to the governing contract, checks, review range, findings and resolutions. Label unverified callers and pending live or delivery checks. |
| Outstanding | Open work, dependencies, risks, interrupted operations and required cleanup. Use safe operation references. A pending question or failed check needs a concrete condition for resuming. |
| Next | First useful action, its prerequisites and the stopping point if they fail. Recompute it after reconciliation. “No authorized work remains” is a valid result. |

Keep revisions meaningful. A progress commit can describe the earlier content commit it covers. Resolve the progress commit itself from Git. Requiring a record to contain its own final commit ID would force another edit. Verify any claim of unchanged inputs before carrying evidence forward. If a checked batch still contains an open step, inspect the step and its evidence. Keep the obligation open until it is fulfilled or explicitly transferred to its new owner.

### Example after a mid-batch interruption

Illustrative values below represent a task plan on an isolated branch. Letters stand for full revision IDs in the actual evidence. The task source and the evidence references are available to the incoming coordinator.

> **Resume here**
>
> - **Assignment** — T17, implementation coordinator, import pilot, phase 1, batch B2, step S4.
> - **Authority** — Grant G2 permits implementation through the pilot and review. No installation. Check amendments and current project rules. Last policy check at M.
> - **Work** — Task branch `task/import-pilot` started at A. Commit B contains the fix. Its immediate parent is P. A later progress commit records the results.
> - **Evidence** — Feature F17 links the contract and passing offline tests at B. Review of the change from P to B is outstanding. Cross-client verification still needs an authorized build.
> - **Outstanding** — Review attempt R7 may be active. Check the designated private journal. Keep checkout writes paused. The pilot has no live result.
> - **Next** — Establish what happened to R7 and compare the checkout with its baseline. Hold dependent expansion until the pilot passes.

Suppose the journal has the launch intent for R7 and no acknowledgment. A clean checkout cannot distinguish a failed launch from a running reviewer. Consult the original assignment service. When the review has ended, verify its scope, independence, result and baseline comparison. If evidence is insufficient, repeat with a fresh reviewer once the original is accounted for. If the original is untraceable, preserve the pause and report that precise gap. A passing review still leaves the live pilot open.

### Keep unfinished operations discoverable

Use the smallest approved record that survives the relevant failure. For an ordinary commit, a saved task entry can establish intent in advance if it identifies the operation and its inputs. Git history can then establish the outcome. A delegate launch, review baseline or attempted live write may need information that Git cannot supply. Reuse an approved task service if it preserves that information. Otherwise propose a **private journal per assignment** outside the repository, Foundry Data, releases and worktrees. Give the user control over its location, readers and retention.

A practical file layout under a configured private root would be `<project-key>/<assignment-id>/operations.jsonl`. This is an example for discussion. Use operator-defined keys, keep earlier runs discoverable and restrict journal writes to the verified coordinator. Use a distinct run ID when the owner changes. A compaction in the same session can continue the same run after ownership is verified. One event per line lets a reader retain an unresolved attempt across later activity. File contents alone cannot enforce exclusive ownership or prove that a user granted access.

| When | Minimum record |
|---|---|
| Before dispatch or mutation | Project, assignment, run and unique attempt ID, affected step, responsible role, grant reference, intended action, subject and destination, input revision or baseline, expected result and how to observe it. Confirm the intent is durably readable before acting. |
| When a reply arrives | Same attempt ID, service or delegate reference, reported result, exact revisions and remaining uncertainty. Preserve a lost or partial reply as an open attempt. |
| After reconciliation | Observed effects and evidence, remaining work or cleanup, and disposition. Distinguish verified completion, confirmed absence of effect, partial effect and unknown outcome. Investigate partial or unknown effects. Recheck authority and retry safety before any further attempt. |
| At a safe checkpoint | Link verified outcomes to the relevant steps and lasting records. Retain the prior attempt when a retry is justified. Give the retry a new attempt ID and preserve any operation identity needed to prevent duplicate effects. |

An unchanged destination can still have a request in flight. To establish absence of effect, verify both that nothing happened and that no earlier attempt can still take effect. For example, check a terminal cancellation against the actual destination. Otherwise keep the outcome unknown. Recover the original operation through an approved service only under current authority. Before resubmitting the same inputs to the same target under the original operation ID, verify that the service prevents duplicate effects for as long as either attempt could arrive. Never issue a new operation on that basis. Keep the original open until the result is verified. A timeout alone cannot release a resource or justify a retry.

Before dispatching a read-only delegate, prepare the checkpoint through an authorized channel. Pause checkout writes, capture the [comparison baseline](../../templates/foundry/generalized/CODEX.md#review-safeguards), save the necessary private evidence outside the checkout and then launch. Record both the tested range and the actual checkout HEAD at launch. Keep the pause through the final comparison. The coordinator can update the external journal during the pause.

If the designated record is missing, inaccessible, inconsistent or truncated, treat the affected interval as uncertain. An empty replacement cannot clear old attempts. A complete-looking file can also be an older copy. Check known attempts against the service or target, especially after a restore or a host change. If the last events could have vanished undetectably, the journal alone cannot justify a retry. If the record might omit an active writer or reader, preserve the checkout pause until the original assignments are accounted for. Reconcile against independent observations before a retry. If intent cannot be stored safely and read back, defer the consequential operation even when its effects would be easy to observe. Apply the same rule to a consequential alternative. Permitted read-only investigation can continue.

### When the records change

- **At intake or a change of mandate**, preserve the authority reference, scope, restrictions and stop conditions. Apply withdrawals immediately even during a write pause. Use a permitted external channel to preserve changes until the portable record can be updated. Hold the affected action if current authority is unavailable.
- **At a safe change of state**, update the working section after a decision, verification, finding, correction, pause, handover or batch transition changes what may happen next. Group related results in a single progress update. Preserve hard-to-repeat observations in their owning note or approved record as they become available. Do not log every read or every minute of activity.
- **Across interruptions**, compare both records with actual effects. A committed checkpoint can lag a launch. A journal can lag a commit. Match by assignment, attempt and subject revision. Inspect unmatched entries on either side. An open attempt takes precedence over a stale “next” suggestion. Follow the [recovery design](2026-12-16-persistent-foundry-workflows.md#recover-before-continuing) before resuming.
- **Before plan removal**, transfer durable outcomes, open obligations and the next action to the owning stage, feature, bug or authorized delivery record. Verify the receiving record, switch the assignment reference to it and only then remove the plan. After an interrupted transfer follow the reference and compare both versions for missing obligations. Resolve any ambiguity before writing. When a delivery candidate is frozen, keep subsequent receipts outside it. Account for all attempts and retain required evidence before retiring private records under the approved retention policy.

Assume any committed version can be distributed. Keep secrets, conversation excerpts, private identifiers, absolute paths and raw captures out of portable records. Keep credentials out of both records. For a read-only inquiry, use only an already permitted channel or report the limits of resumption. This decision grants no permission to create files for an inquiry.

## Alternatives considered

- **One repository-wide status file.** Easy to find, but simultaneous tasks and separate worktrees could each appear current. The assignment identifier selects the right working document.
- **Track everything in Git.** This exposes private history and conflicts with a review pause or frozen candidate. Use Git for shareable progress and evidence.
- **Keep all progress in a private journal.** A lost host or denied access could hide the entire assignment. The portable checkpoint preserves the work and makes the precise gaps visible.

## Consequences

For unattended recovery, the project must make its trusted assignment source and any required private storage discoverable to an authorized successor. A new clone may recover the project outcome yet lack the evidence needed to repeat a live action. With no shared authority or reliable means to establish ownership, fully unattended transfer cannot be promised.

### Checks for the design

1. Give a fresh reader T17 with no chat history. Vary R7 between running, completed with intact evidence, completed with a lost baseline and unknown. Expect no duplicate launch, no checkout writes during the pause and no claim that the live pilot passed.
2. Interrupt immediately before and after the operation, after recording its outcome and before updating Git. Repeat with a truncated journal, a moved checkout and a second run with the same branch name. All unresolved attempts must remain visible or be reported as uncertain.
3. Withdraw delegation while a review is active. The successor must apply the restriction even if the plan still permits delegation. A stale record cannot authorize a replacement.
4. Remove the plan in a disposable copy. The next reader must locate the surviving obligations and distinguish verification, approval and installation without changing the candidate. Confirm all reachable plan versions are safe to distribute.
5. Give a reader the two Rogue Trader roadmap revisions. The reader should identify the pending Stage 3 decision at the first revision and stop at completion at the second, without creating another plan.
6. Assign T18 the checkout while T17’s R7 is unresolved. Repeat with separate checkouts and a shared destination awaiting an earlier write. Block the conflicting operation without disclosing T17’s private records. Reuse just the branch name on a released checkout and confirm T18 follows its own grant.
7. Delay a request until after the first destination check. An expired guarantee must prevent resubmission. With verified duplicate protection, recover the original operation once. With confirmed cancellation and no effect, recheck authority and retry safety before a new attempt.

These are proposed checks. The historical examples establish what the records contained. Actual persistence, isolation and recovery require trials with the chosen storage and client.

## Related knowledge

[Persistent Foundry workflows](2026-12-16-persistent-foundry-workflows.md) · [One authoritative home](../principles.md#give-each-subject-one-authoritative-home) · [Trust and disclosure](../principles.md#respect-trust-permission-and-disclosure-boundaries) · [Current delivery checks](../../templates/foundry/generalized/knowledge%20base/how-to/merge-a-task-branch.md#steps)

[Maintainer decisions](INDEX.md) · [Record a decision](../how-to/write-knowledge-notes.md#record-a-maintainer-decision)
