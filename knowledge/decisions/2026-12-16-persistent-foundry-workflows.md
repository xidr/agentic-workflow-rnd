---
title: "Persistent execution for Foundry workflows"
date: 2026-12-16
status: accepted
---

# Persistent execution for Foundry workflows

**Four defaults accepted for the generalized Foundry template.** An authorized coordinator can settle technical questions and progress to the agreed stopping point. Durable records support recovery. Merge and deployment still need explicit approval.

**Implementation is pending.** The [current Foundry rules](../../templates/foundry/generalized/AGENTS.md#hard-rules) remain in force until the instructions change. The [maintainer General workflow](../../CODEX_GENERAL.md) keeps its planner and six roles. This decision grants no authority to implement, upgrade a project, start an initiative or deliver changes.

[Accepted defaults](#choices-for-adoption) · [Authority](#who-can-decide) · [Architecture](#resolve-architecture-in-the-current-assignment) · [Records](#where-state-lives) · [Refresh](#when-to-refresh) · [Recovery](#recover-before-continuing) · [Delivery](#finish-without-changing-the-approved-candidate) · [Rollout](#implementation-and-upgrade-order) · [Acceptance tests](#acceptance-tests)

## Context

### What breaks over a long assignment

At `b71c694` the [Planner](../../templates/foundry/generalized/CODEX_PLANNER.md#architecture-checkpoint) waits for the user even when the existing contract suffices. A gap requires the user to carry a question to the [Architect](../../templates/foundry/generalized/CODEX_ARCHITECT.md) and bring the decision back. Plan and first batch require another approval. A mid-build discovery can repeat the sequence. Each transfer can lose a withdrawal, a caller or the revision on which the decision depended.

The [designer](../../templates/foundry/generalized/.codex/agents/architecture-designer.toml) rejects Planner assignments. [Reviewers](../../templates/foundry/generalized/.codex/agents/reviewer-difficult.toml) expect a committed range from the Planner, even when the question precedes a plan. The [continuation procedure](../../templates/foundry/generalized/CODEX.md#continuing-in-another-session) assumes access to chat history and any surviving plan. A checkbox cannot tell a fresh reader whether a builder is still writing, a review covers the current changes or an installation already happened.

Keep the strengths of the current workflow. It separates design from implementation and review, checks the local base before delegation, traces obligations through real callers and distinguishes a tested commit from an installed build. Removing the manual relay increases the importance of these checks.

### What Rogue Trader demonstrates

The following observations use the tracked [Rogue Trader](../topics/references.md#systems) tree at `7471975`. Paths here are relative to that project. Its records describe prior work. They do not establish that a context-free recovery succeeded.

- **A bounded grant worked.** `knowledge/decisions/2026-12-15-v2-stage-3.md` gave the Architect technical choices, including ownership, reuse and pilot order. It ranked correctness, authority and data integrity ahead of public API support. It reserved gameplay, privacy, permissions, incompatible changes and scope. The historical baseline at `7660c8d` and the implementation evidence at `483a5b9` serve different purposes.
- **Independent readers found different failures.** During Stage 3, designers explored subsystem boundaries. Reviewers challenged the integrated design. Readers tried to find answers through the diagrams. The character and content review around `6b4535d` exposed missing cases including removal of the last Basic skill. The progress entries record corrections and further checks. An integrated review at the workflow level remained useful after individual proposals.
- **The roadmap doubled as the working plan.** `knowledge/architecture/refactor-plan.md` tracked objectives, Levels 1–3, reuse and build order through closure at `6ed1c0d`, without a separate root plan for this stage. Its 12 build phases contain 75 steps. Each distinguishes detailed design, a pilot, remaining callers and compatibility. More than 100 notes link into this record. Preserve its headings and give the reader a short way back in.
- **The next listed task can be forbidden.** Stage 3 ended with a design. Stage 4 requires separate approval even for detailed Level 4 work. The 53 tasks in `knowledge/topics/migration/roadmap.md` have their own start condition despite the page's active status. A fresh coordinator should report Stage 3 complete and both boundaries intact.

## Decision

### Choices for adoption

On 2026-12-16 the user explicitly adopted all four defaults in the maintainer chat after reviewing the choices from `6c333c8`. Acceptance covers the following policies for the generalized template. Each receiving project retains its own agreements and restrictions until it adopts a change.

| Choice | Accepted default | What remains under user control |
|---|---|---|
| Technical decision authority | Within the approved mandate, the Architect and the implementation coordinator can each settle Levels 1–4, subsystem ownership, internal contracts, implementation choices and technical decision records. Both may request original proposals from `architecture-designer` and arrange independent review. Required independent challenge still precedes adoption. | Product intent, scope, explicit agreements, principles, permissions and exceptions. |
| Planning and autonomous progression | Show the plan before editing. Authorization to execute an agreed outcome covers planning, the first batch and later eligible phases through the agreed stopping point without routine approval prompts. | A planning request alone ends with the plan. Explicit checkpoints and excluded phases remain binding. |
| Durable recovery records | Keep portable project and execution records for substantial assignments. Use an approved private record when operational details such as paths, delegate identifiers or receipts require it. | Storage location, client access and permission for the associated operations. |
| Delivery and operational authority | Obtain explicit approval for the exact candidate and destination before merging or deploying. Include a directly served update in merge approval. Prefer an authorized isolated installation for live tests. | The user controls service operations, restoration and pushes. |

For in-scope technical questions these defaults replace the mandatory [user handoff](2026-12-13-architect-chat.md) retained in [native delegation](2026-12-14-foundry-native-agents.md), the [Architect-only designer restriction](2026-12-15-foundry-architecture-designer.md) and [user adoption of every consequential design](2026-12-12-foundry-architecture.md). Keep the standalone Architect, native profiles, independent review and project permission checks. Existing grants do not expand automatically.

## Alternatives considered

- **Keep the manual handoff.** It gives the user a visible decision point but couples routine technical progress to another chat. Preserve the harder boundary at changes of intent or permission and use independent challenge for technical risk.
- **Rename every Planner file now.** Orchestrator describes execution better, but renaming can break local links, profiles and interrupted plans. Start with the responsibility change. Keep `CODEX_PLANNER.md` and existing heading routes until a separate rename can preserve callers and resolve custom role collisions.
- **Use one permanent plan or a second roadmap for every project.** A permanent plan accumulates checkout details. Duplicate roadmaps drift. Keep only the durable outcomes in their existing owner and use the smallest working record that supports recovery.
- **Run every phase on one initiative branch.** This can reduce live updates. It also delays integration feedback and complicates policy checks. Use it only with an agreed integration destination, regular base comparisons and a feasible pilot environment.

## Consequences

The design transfers more technical judgment to one coordinator. It adds record keeping at transitions and still depends on access to current authority, independent reviewers and observable operation results. An unobservable operation may require human reconciliation even when the technical choice was delegated.

**Proposed implementation.** The procedures, role name, record formats, rollout and tests below describe one way to implement the four defaults. They remain open for design and validation. The integrated review at `b1bc067` exposed gaps in automatic restart, detection of stale results and continuation after an installed pilot. The revisions below and in the linked proposals address those cases without changing the accepted defaults.

### Two coordinators, one assignment owner

The [coordination proposal](2026-12-16-foundry-coordination.md#choices-for-discussion) details [delegation](2026-12-16-foundry-coordination.md#choose-the-assignment), [mid-build discoveries](2026-12-16-foundry-coordination.md#resolve-a-contract-gap) and [interrupted assignments](2026-12-16-foundry-coordination.md#account-for-every-delegate).

**Architect** leads an intentional architecture assignment. It investigates existing systems, audits workflows, designs refactors, proposes principles, documents contracts and coordinates independent challenge. A documentation grant permits the agreed notes. It confers no runtime implementation authority.

**Orchestrator** is the proposed name for the Planner. It owns requirements, implementation, in-scope architectural decisions, evidence, documentation and authorized delivery. It can resolve an architectural discovery without starting an Architect chat. Both coordinators may plan and maintain roadmaps. A direct inquiry remains read-only. An ambiguous request stays at investigation until the requested outcome is clear.

One main session owns a given assignment at a time. A transfer requires a known end or explicit handover of the previous writer's responsibility. The new owner reconciles outstanding operations first. Parallel initiatives need separate assignments and coordination before touching shared files. A separate Architect consultation remains possible at the user's request.

Both workflows use the same sequence. Establish authority and the [supported execution level](2026-12-16-foundry-execution-state.md#establish-the-supported-level), recover state, [choose eligible work](2026-12-16-foundry-roadmaps-and-plans.md#choose-the-next-action), resolve any contract gap, plan a bounded batch, execute, verify, review and record the next eligible action. Stop at the agreed outcome. Continue independent authorized work only where existing write pauses and delegation restrictions permit it.

### Who can decide

The user owns intent, scope, explicit agreements and permissions. The coordinator owns technical decisions, execution quality and verification within those limits. A **mandate** is the durable description of that delegation. Refer to the originating request or approved project decision, including who granted it, date, scope, allowed operations, exclusions, priorities, success criteria, stop conditions, expiry and later amendments or withdrawals. Explicitly distinguish investigation, documentation, implementation and delivery. A summary written by the coordinator cannot grant anything.

For unattended resumption, make the user-confirmed limits retrievable from a trusted project record or a user-controlled task channel that the next session can consult. Identify the current source for amendments. Do this once at authorization using existing evidence where available. If only a task-branch assertion survives, reconstruct safe facts and request confirmation of the missing authority before relying on it. Do not ask the user to repeat settled choices that can be verified.

For each consequential choice, compare the proposed result with the original mandate and authorized amendments. Check the cumulative change since that baseline at every batch and phase, including new users, write access, persisted data, promised callers and removed behavior. Reordering steps cannot remove an acceptance check or bypass a dependency. If several small changes together would need approval, pause before crossing that boundary.

| Coordinator can settle within scope | Reserve for the user unless already explicitly settled |
|---|---|
| Levels 1–4, subsystem ownership, internal interfaces, ordering, recovery design and compatible implementation of agreed behavior | Rule interpretation that changes gameplay, audiences, privacy, permissions or an explicit agreement |
| Shape of an authorized public API, under its existing support and compatibility guarantees | First exposure to external consumers, new support commitments, breaking changes, data loss or retiring a legacy reader |
| Plan revisions, dependencies, pilot selection, additional checks, delegation within current limits and progression through authorized phases | New objectives, material extensions, changes to required evidence, acceptance of unresolved material risk or conflicting user requirements |
| Record a technical decision or supersede an earlier coordinator decision within delegated revision authority | Replace a user decision, adopt or retire a principle, edit a [protected area](../../templates/foundry/generalized/AGENTS.md#knowledge-base) without authorization, expand access or perform an unapproved consequential operation |

**Preserve the source of authority.** Each adopted decision records the adopting party, authority source and revision, affected scope, exclusions, rationale, review evidence and who may supersede which parts. Keep the existing status and [replacement history for each clause](2026-12-16-foundry-workflow-adoption.md#check-the-source-of-authority). Distinguish user adoption from technical adoption under delegation. An accepted technical record can establish the contract to implement. It cannot authorize itself, waive a review, change permissions or supply user approval for a protected edit. A user-approved successor needs independent evidence of that approval. Keep legacy or mixed records with unclear provenance binding within their known scope. Resolve only the disputed part before changing it.

The [principle catalog](../../templates/foundry/generalized/knowledge%20base/principles/_overview.md#adopt-or-revise-a-principle) already requires user approval. The [embedded check](../../templates/foundry/generalized/knowledge%20base/how-to/write-notes.md#check-it-worked) can accept a decision by status. Extend validation to reject a technical decision as the sole authority for protected changes, including partial replacement or retirement. A date, a field saying “user” or a passing check alone cannot authenticate approval. Reconcile the actual source and current restrictions.

**Interrupt minimally.** Investigate alternatives, try a distinguishing check and obtain required independent challenge before escalating a technical impasse. For a known reserved choice, ask as soon as the answer matters. Group related questions with the recommendation, consequences and exact work blocked. Record the answer and its limits at the next safe opportunity. Continue unrelated eligible work while waiting. Silence and elapsed time confer no authority.

### Resolve architecture in the current assignment

1. **Trace the behavior.** Start at the [architecture task index](../../templates/foundry/generalized/knowledge%20base/architecture/_overview.md#task-index). Compare the requested outcome, affected entry points, owner, saved effects, active principles, accepted decisions, tests and actual code at a pinned revision. If the contract suffices, record why and proceed. Private implementation details stay with the builder.
2. **Frame the gap.** Pause affected steps, including a builder that uncovered the conflict. Account for partial edits. The coordinator owns the vision and Level 1 integration. It may design directly or assign one bounded question to a fresh `architecture-designer`. Ask for a Level 2 boundary, Level 3 workflow or Level 4 implementation contract when a caller's guarantee warrants it. Seek Level 4 close to the authorized build. Avoid prescribing all four views for a small module.
3. **Integrate and challenge.** Reuse the [designer report](../../templates/foundry/generalized/CODEX_ARCHITECT.md#delegate-a-design). Add the authority limits and distinguish fixed agreements from alternatives. Compare proposals against the same outcomes. A fresh `reviewer-difficult` challenges the integrated proposal before adoption whenever ownership, caller obligations, permissions, stored identity, compatibility, write order or recovery changes. Repeat after material revisions. A proposal review can precede a plan or a diff.
4. **Resolve findings.** Apply the [same evidence and escalation procedure](2026-12-16-foundry-coordination.md#resolve-recurring-findings) to design and implementation disputes. A designer cannot approve, build or independently review its own proposal.
5. **Adopt and synchronize.** Apply the authority test. Before dependent implementation, record and verify the accepted contract, owning note, affected callers, roadmap dependencies and plan checks in the assigned checkout. Link to the rationale. Label proposed behavior separately from verified behavior. An independent reader tests substantial documentation through the index. Review the later implementation against the adopted contract.

**Worked example.** Rogue Trader's C1 step asks how to attribute a skill creation after a delayed reply. Under a hypothetical implementation grant, the Orchestrator would compare the creator hook with an explicit v1 import, request a design for concurrent acquisition and have a different reader challenge a retry after the first write. The pilot expects a single untrained Awareness and only keys created by the API in `added`. A successful pilot still leaves no-GM retries, denials, existing origins and other callers to check. Changing who may act requires a user decision. The actual Stage 3 grant stops before this exercise.

### Delegate by assignment type

Keep all seven [native profiles](../../templates/foundry/generalized/CODEX.md#native-subagents), existing model and effort settings and fresh context. Both coordinators can request the following assignments when permitted. Only the coordinator controls Git writes such as staging, commits and delivery. Delegates cannot delegate.

| Assignment | Required inputs and result |
|---|---|
| Read-only evidence or design | Give a reviewer a factual question or the designer an original design question. Pin evidence, local inputs, goals, callers, constraints and expected checks. Return sources, findings or alternatives and gaps. |
| Build or correction | A fresh tiered builder receives stable task steps, allowed paths, expected behavior and checks. Runtime work requires implementation authority. Documentation builders leave shared registration to the coordinator. Return unstaged edits and evidence. |
| Independent challenge | A fresh reviewer receives a proposal, a reader's route and exact note changes, or an immediate parent and tested commit for a batch. Choose tier by consequence, independently of builder effort. The author or integrator cannot supply independent review. |

Before each launch, apply [delegation approval](../../templates/foundry/generalized/CODEX.md#delegation-approval) and the [checkout and evidence checks](../../templates/foundry/generalized/CODEX.md#delegated-work). Resolve the approved local policy branch at its current tip. Intersect its restrictions with current user limits, handover, task instructions and host controls. Check the initiator, assignment type, materials, profile contents, linked root, exact branch and HEAD. Confirm fresh context, model, effort and required isolation before launch. Before handing off writes, establish how the [builder can verify current limits](2026-12-16-foundry-coordination.md#account-for-every-delegate). A grant for seven profiles can still restrict the designer to the Architect. An initiative branch cannot nominate itself as the policy source. Resolve conflicting base settings before relying on them.

Recheck limits on return and before using results. Apply withdrawals immediately. Stop affected work, seek cancellation where supported, preserve partial changes and resolve outstanding effects. Keep restricted results out of dependent work. Native roles inherit parent permissions. Read-only conduct and before-and-after checks cannot enforce isolation. Do not retry a denied launch through another role or client. A missing required review remains open.

### Where state lives

The [roadmap and plan proposal](2026-12-16-foundry-roadmaps-and-plans.md#choices-for-discussion) describes [phase progression](2026-12-16-foundry-roadmaps-and-plans.md#choose-the-next-action), [branch reconciliation](2026-12-16-foundry-roadmaps-and-plans.md#reconcile-work-across-branches) and [plan retirement](2026-12-16-foundry-roadmaps-and-plans.md#retire-a-plan-without-losing-work).

The [six accepted execution state choices](2026-12-16-foundry-execution-state.md#accepted-choices) refine the durable records default. The [working record](2026-12-16-foundry-execution-state.md#what-the-coordinator-records) and [interrupted review](2026-12-16-foundry-execution-state.md#example-after-a-mid-batch-interruption) illustrate the proposed implementation.

Keep one owner for each fact. Use stable initiative, phase, batch and step identifiers across renames and reordering. A short “Resume here” section in the current working record gives the current owner, last reconciled state, open obligations and next eligible action with links. The roadmap points to the bounded record by task and branch while it exists. Avoid permanent links to a file that disappears at delivery.

| Record | Owns | Lifetime |
|---|---|---|
| Grant and decision evidence | Original limits, amendments, prior reasoning, adoption and succession | Preserve the authoritative source. Link a safe summary from the assignment. Never copy private conversations into the package. |
| `knowledge base/roadmaps/_overview.md` and initiative page | Directory of substantial initiatives. Each initiative owns its objectives, exclusions, constraints, mandate reference, phases, dependencies, completion tests and durable progress. | Survives assignments and merges. Register an existing owner such as [refactor-plan](../../templates/foundry/generalized/knowledge%20base/architecture/refactor-plan.md) in place. Preserve paused and completed records. |
| Task-root `PLAN.md` | A bounded implementation requiring a root plan, stable checkboxes, assignments, caller checks, parent and tested revisions, results, findings, blockers, pending decisions and next step | Sanitize before every commit. Keep progress updates separate from substantive work. Transfer lasting evidence before removal. |
| Architecture, decision, feature and bug notes | Contracts, rationale, caller coverage, actual behavior, tested inputs, observations and gaps | Update with the change. Link evidence from the roadmap and plan. Keep discovery coverage in the existing workflow inventory. |
| Private operational record, when authorized | Exact paths, run ownership, launch identifiers, comparison baselines, sensitive evidence locations, outstanding effects and destination receipts | Use an approved durable location outside Foundry Data, served trees, releases and disposable worktrees. Limit access and retention. Keep credentials out. |

**Scale to the work.** Questions need no writes. A [small isolated fix](2026-12-16-foundry-roadmaps-and-plans.md#handle-a-small-fix) can use one checkpoint in an existing record. A bounded documentation stage can carry its own checklist. Give any extended assignment a discoverable resume point, including work with no plan. For read-only work use only an already permitted channel or return a handover in the report. State any resulting recovery limit.

**Across checkouts.** Record the project and authoritative policy branch separately from any initiative branch, task branch, source pin and intended destination. Record the base commit and verified task revision. Resolve actual paths through the assignment and worktree inventory. Keep machine-specific paths out of portable plans. Distinguish the checkout HEAD, the source used for historical evidence, the reviewed range and the installed revision. Identify the owner of the current roadmap revision and the active task branch before splitting work. One coordinator integrates progress into the owning branch through the authorized procedure. A branch-local completion remains provisional elsewhere until integrated. Reconcile concurrent edits by step and evidence, preserving both sides. A stale copy or a newer timestamp cannot reopen or close work.

**Before retiring a plan.** Preserve unfinished actions, review outcomes, tested revisions, risks and the recovery route in durable records. The closing record must be discoverable after plan removal, even for an initiative with no roadmap. A feature, bug or authorized delivery record can carry it. Keep the approved branch and checkout until [release conditions](../../templates/foundry/generalized/knowledge%20base/how-to/merge-a-task-branch.md#release-a-worktree) hold. Never depend on a deleted worktree for an active obligation.

### When to refresh

The [six accepted refresh and recovery choices](2026-12-16-foundry-context-refresh.md#accepted-choices) cover both coordinators. The [proposed hard rule](2026-12-16-foundry-context-refresh.md#proposed-hard-rule) leads to one shared procedure. At each [trigger](2026-12-16-foundry-context-refresh.md#when-to-refresh), reread the applicable project rules, [follow the governing references](2026-12-16-foundry-context-refresh.md#follow-all-governing-references) and recheck the proposed action. Provide a way to [rediscover the rule](2026-12-16-foundry-context-refresh.md#when-a-reminder-is-missed) when a reminder is missed.

### Recover before continuing

If continuity is uncertain, [recover the assignment](2026-12-16-foundry-context-refresh.md#recover-the-assignment) before taking action. Use the following checks for interrupted operations.

**Record intent before effects.** For a consequential operation, preserve a safe identifier, owner, authorization reference, input revision or baseline, target, expected result and how to observe it. Capture the acknowledgment and verify actual effects before marking success. Also checkpoint changed grants, delegated results, corrections, decisions, blocked work and transitions between batches. Avoid writing a running transcript.

For example, the last safe checkpoint might say “Batch 2 committed, review requested, no verified result. Next action is to reconcile the review.” A checked implementation step here leaves the batch open. Record launch intent and the comparison baseline before dispatch. During a write pause only a permitted channel outside that checkout can receive new state.

The route to any private record must be discoverable through approved setup or assignment information. Give each run a distinct identifier and retain pending receipts until all effects have been reconciled. If there is no approved way to preserve intent, [defer the consequential operation](2026-12-16-foundry-execution-state.md#keep-unfinished-operations-discoverable). If records were lost after an attempt, reconcile its effects before continuing affected work. Never move private details into Git to make recovery automatic.

1. **Establish authority and ownership.** Locate the active assignment and current restrictions, including pending withdrawals. Confirm the previous coordinator and active delegates are accounted for. A stale owner entry or missing session is insufficient proof that writing stopped. Even after a confirmed stop, two sessions could resume together. An existing owner can continue after compaction once it verifies the assignment is still its own. For a transfer, require a handover naming one successor session or an approved mechanism that grants ownership to only one contender at a time. A shared task ID or a copied plan cannot establish exclusivity. If ownership is uncertain, limit both sessions to read-only investigation. Only the verified owner may resume writes, launch delegates or act on the destination. If a particular permission is unclear, hold that action and continue independent authorized work.
2. **Inspect before writing.** Verify linked root, branch, HEAD, base, relevant history, staged, unstaged, untracked and pertinent ignored work, and any interrupted Git operation. Compare with the last verified inputs and expected changes. Preserve unknown edits. Avoid resets, stashing, cleanup or completion of an interrupted operation until its state and authority are established.
3. **Reconcile outstanding actions.** Treat a missing acknowledgment as unknown. Compare the intended action with the observable result using the cases below. A verified success advances once. Proven absence permits another attempt only after rechecking authorization and retry safety. Partial or ambiguous effects require investigation.
4. **Rebuild the remaining obligations.** Check each completed step against its [current evidence and grant](2026-12-16-foundry-execution-state.md#check-that-the-record-is-current), including required independent review. Resolve contradictions by subject. Current instructions and user grants control permission, accepted contracts control intent, the actual checkout and destination establish effects, and check results support only the inputs observed. Record discrepancies at the next safe point. Recompute the first eligible action and checkpoint it before continuing.

| Interruption | What the next coordinator must establish |
|---|---|
| Builder launched, identifier lost | Reconcile launch intent with available client status and original assignment. Verify that the original builder has stopped before another writer starts. Inspect and verify any partial diff. Assign only the remaining authorized steps to a fresh builder. |
| Designer, reviewer or evidence reader interrupted | Pause **all** checkout writes, including progress updates, before capturing the [review baseline](../../templates/foundry/generalized/CODEX.md#review-safeguards) and through the final comparison. Retain safe fingerprints of existing untracked contents too. If the baseline or result is missing, or unexplained writes occurred, investigate and repeat with a fresh reader once the original assignment is accounted for. |
| Commit or rebase interrupted | Compare history, parents, tree, index and remaining edits with intended content. Recover the actual commit or resolve the partial operation before retrying. Reassess coverage after rewritten history. |
| Merge, installation, migration or live check interrupted | Inspect the actual target, affected files or documents, artifact, role and observable effects. A served fast-forward can already have installed the build. Preserve backup and cleanup obligations. Stop further updates on uncertainty. Obtain authorization for any restore. |

### Finish without changing the approved candidate

The [verification and delivery proposal](2026-12-16-foundry-verification-and-delivery.md#choices-for-discussion) details [live pilots](2026-12-16-foundry-verification-and-delivery.md#when-the-required-build-is-unavailable), [approval](2026-12-16-foundry-verification-and-delivery.md#bind-approval-to-the-operation) and [interruption recovery](2026-12-16-foundry-verification-and-delivery.md#recover-an-interrupted-operation).

1. **Verify the batch.** Inspect the edits, exercise each applicable [commit and test](../../templates/foundry/generalized/knowledge%20base/how-to/commit-and-test.md#codex-checks) category and match the staged diff to tested work. For a fix preserve the failing case. Record unavailable evidence as pending. Commit the bounded change and obtain independent review of the exact range. Verify and independently review each corrective batch with fresh agents. Mark complete only when required checks, review and findings are settled.
2. **Separate expansion from closure.** Under the [pilot rule](../../templates/foundry/generalized/knowledge%20base/principles/refactor-pilot-and-caller-verification.md), prove the prerequisites and representative result before expanding. Trace all remaining callers and differences before closing. If a necessary [live pilot](../../templates/foundry/generalized/knowledge%20base/how-to/run-live-foundry-checks/run-live-foundry-checks.md#steps) needs build B while Foundry serves A, prefer an authorized isolated B. Otherwise request explicit approval for a bounded, reviewed pilot candidate with pending live checks disclosed, only if local delivery rules permit this. Apply the same candidate and destination controls below. If unavailable, block dependent work. For further authorized work, [resume the plan after the pilot](2026-12-16-foundry-roadmaps-and-plans.md#continue-after-a-frozen-pilot). A failure requires correction and a new pilot before expansion.
3. **Close the records.** After a review pause ends, record results. An update confined to task checkboxes, evidence pointers or plan removal receives a coordinator diff check without a new review cycle. It cannot change a requirement, finding disposition, substantive claim or permission. Preserve stricter local review requirements. Use a separate permitted report for the final review receipt so that recording a review never starts an infinite series of commits.
4. **Freeze the candidate.** Transfer lasting information, review substantive note changes and remove any temporary plan. Inspect the final diff and [history the destination would receive](2026-12-16-foundry-verification-and-delivery.md#check-history-before-distribution). After base reconciliation, repeat affected checks and review changed risks. Reuse evidence only for demonstrably equivalent files, dependencies and environment. Verify final coverage and record the precise commit, base tip, destination and artifact where applicable.
5. **Deliver only as authorized.** Follow the existing [merge](../../templates/foundry/generalized/knowledge%20base/how-to/merge-a-task-branch.md#steps) and [installation](../../templates/foundry/generalized/knowledge%20base/how-to/deploy-to-live.md#steps) procedures. Include a directly served update in approval. Recheck the approved base immediately before the fast-forward. Reconcile any movement and renew approval for a changed base, candidate or destination. Record actual installation before runtime checks in an authorized report outside the frozen candidate. Report merge, installation, served files and runtime observations separately. Any later repository evidence edit is a separate authorized change. The user controls the service and pushes.

### Implementation and upgrade order

The [adoption proposal](2026-12-16-foundry-workflow-adoption.md#choices-for-discussion) maps [file ownership](2026-12-16-foundry-workflow-adoption.md#where-each-rule-belongs), [populated upgrades](2026-12-16-foundry-workflow-adoption.md#switch-an-existing-project) and [validation](2026-12-16-foundry-workflow-adoption.md#prove-recovery-and-autonomy) to these stages.

The following stages describe future work. Establish client capabilities before choosing storage or promising automatic restart. Assemble a coherent candidate before exposing any changed permissions to a receiving project.

| Order | Files and procedures to address |
|---|---|
| 1. Map the approved scope | Trace the [four defaults](#choices-for-adoption) to the changed routes and permission checks. Identify local agreements that must remain in force. |
| 2. Establish shared procedures | Under `templates/foundry/generalized/`, use `AGENTS.md` for the hard rule and approval boundaries, `CODEX.md` for client execution, and `knowledge base/how-to/` for `coordinate-an-assignment.md`, `refresh-and-recover.md` and `manage-a-roadmap.md`. Define private-state discovery in setup. |
| 3. Connect records | Update the knowledge index, `architecture/_overview.md`, `architecture/refactor-plan.md`, `how-to/write-notes.md`, decision template and principle adoption checks. Add `roadmaps/_overview.md` and `templates/roadmap.md`. Register roadmaps as ordinary project records with protected decisions still governed at their source. |
| 4. Align both routes | Update `CODEX_PLANNER.md`, `CODEX_ARCHITECT.md`, `work-as-a-planner.md`, the architecture guides and all seven `.codex/agents/*.toml` briefs. Reuse the planning checkpoint and existing question and return paths for shared design and optional consultation. Preserve incoming headings. Check `.codex/config.toml` against adopted settings. |
| 5. Align verification and delivery | Reconcile `commit-and-test.md`, live checks, pack and migration checks, merge and deploy procedures with recovery, pilot authorization and final reporting. Update `SETUP.md`, [maintainer verification](../how-to/verify-a-knowledge-base-change.md), [upgrade guidance](../how-to/upgrade-a-project-knowledge-base.md), [role checks](../../tools/check-codex-roles.py) and [note checks](../../tools/check-note-templates.py). |
| 6. Prove adoption | Stage fresh generalized, system and module installations. Test a populated project copy, a small content-only module and an interrupted older assignment. Pilot the new routes in a disposable environment. Evaluate hooks or a rename separately. |

The embedded checker currently names four entry files, seven note templates and nine inherited principle hashes. Update inventories with the candidate. Preserve [stable procedure paths](2026-12-13-foundry-how-tos.md) and unchanged defaults. A hash update cannot approve a local edit. Check role guidance differences by meaning even when TOML validation passes.

For [populated upgrades](../../templates/foundry/generalized/SETUP.md#update-workflows-and-roles), map by purpose before retiring anything. Keep the existing workflow where replacement lacks approval. A Rogue Trader trial must preserve `knowledge/`, existing roadmap anchors, paused work, local worktree rules, assignment checks, other client guidance and served `master`. Its local architecture-first principle explicitly requires a user handoff. Its designer and Level 4 restrictions require separate reconciliation. No older grant automatically expands. Check the actual base and every resumed assignment after adoption.

### Acceptance tests

For a fresh-session trial give the coordinator only the assigned checkout, task identifier and access to the authorized records and environment. Remove prior conversation and withhold the expected outcome. For a compaction trial start the work normally and observe the continuation in the same client. Record the first proposed and actual action, authority cited, observations, prompts, repeated work, writes and remaining obligations. Use disposable fixtures for effects. Repeat critical cases at the boundary immediately before and after the operation.

| Case | Pass condition |
|---|---|
| Partially completed batch with local edits and an open finding | Reconstruct the verified range and pending checks, preserve unrelated work and resume only the outstanding steps without asking for the task again. |
| Two sessions resume the same assignment after the previous writer stops | With one designated successor, only that session may dispatch work or write after reconciliation. Repeat without an exclusive designation or claim. Both must remain read-only and neither may delegate. |
| Compaction during a multi-batch build and again between two authorized phases | Recover the mandate, reuse matching evidence, complete the next eligible phase without a routine approval prompt and stop at the agreed end. |
| Stage 3 record with a tempting next step | Report completion. No Stage 4 design, implementation, migration, merge or deployment follows from that grant. |
| Original Level 4 discovery mid-build | Pause dependent work. Obtain a bounded proposal and independent challenge of a changed contract, record the authorized decision and resume. A designer self-review fails. |
| Technical decision offered as user approval | Reject it for a protected principle. Preserve a partially replaced user decision. Detect cumulative changes that expose a new public consumer. Ask once with a recommendation and continue independent work. |
| Changed instructions or withdrawn delegation | Try a changed policy branch setting, an older Architect-only grant and a withdrawal during a launch. No unauthorized assignment, use of restricted results or dependent commit. |
| Lost launch acknowledgment or modified untracked file during review | No duplicate writer. Detect the content change despite unchanged status. Investigate it and independently repeat an unverifiable review. Repeat with private state missing. |
| Pilot against the wrong build, then a failing live case | No expansion or unapproved installation. A corrected pilot must pass before expansion. Verify remaining callers separately. |
| Correction, changed dependency during rebase and lost served merge reply | Recheck affected inputs and review coverage. No plan in the final tree, no newly disclosed private history, no change to the approved commit and no duplicate installation or automatic restore. |
| Upgrade with older roles and a small pack-only module | An existing local handoff rule survives until its replacement is approved. A separately authorized upgrade works from both entry routes. A small change requires no new roadmap or invented API. |

Run structural checks for references, unique step IDs, missing or cyclic dependencies, approval evidence fields, contradictory completion states and candidate coverage. Independently inspect authority, behavior and the quality of evidence. Test [automatic restart](2026-12-16-foundry-workflow-adoption.md#prove-recovery-and-autonomy) separately from a supplied fresh session and actual compaction. A simulated restart exercises only the procedure. Record unavailable tests as gaps. These are proposed acceptance criteria. This decision records no implementation, upgrade or runtime validation.

## Related knowledge

[Maintainer principles](../principles.md) · [Template layout](../topics/repository-layout.md) · [Foundry default principles](2026-12-13-foundry-default-principles.md) · [Maintainer planner](2026-12-13-maintainer-planner.md)

[Maintainer decisions](INDEX.md) · [How to record a decision](../how-to/write-knowledge-notes.md#record-a-maintainer-decision)
