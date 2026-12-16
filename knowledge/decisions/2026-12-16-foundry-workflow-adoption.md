---
title: "Adopting and validating persistent Foundry workflows"
date: 2026-12-16
status: proposed
---

# Adopting and validating persistent Foundry workflows

**Proposal for the generalized Foundry template.** Ship one consistent set of instructions, records, profiles and checks. Let each project adopt it explicitly. Before trusting a resumed assignment, show that the coordinator can find the current limits, recover the actual work and make the right next move without the original chat.

[Choices](#choices-for-discussion) · [File ownership](#where-each-rule-belongs) · [Authority checks](#check-the-source-of-authority) · [Upgrade](#switch-an-existing-project) · [Trials](#prove-recovery-and-autonomy) · [Release order](#implementation-and-release-order)

The [four defaults](2026-12-16-persistent-foundry-workflows.md#choices-for-adoption), [durable state](2026-12-16-foundry-execution-state.md#accepted-choices) and [refresh choices](2026-12-16-foundry-context-refresh.md#accepted-choices) are accepted design inputs. [Coordination](2026-12-16-foundry-coordination.md#choices-for-discussion), [roadmaps](2026-12-16-foundry-roadmaps-and-plans.md#choices-for-discussion), [verification and delivery](2026-12-16-foundry-verification-and-delivery.md#choices-for-discussion) and this rollout remain proposed. No implementation, project upgrade, client configuration, live trial or delivery is authorized here.

## Context

At `b71c694` the [assembly recipe](../how-to/assemble-a-foundry-template.md#prepare-a-fresh-stage) takes one committed base and optionally one overlay. It excludes setup pages. The [setup checks](../../templates/foundry/generalized/SETUP.md#verify-the-stage) and [maintainer verification](../how-to/verify-a-knowledge-base-change.md#check-foundry-architecture) explicitly expect the user handoff and an Architect-only designer. Changing only the coordinator prompts would leave conflicting tests, [native profiles](../../templates/foundry/generalized/.codex/agents/) and shipped instructions.

### What the current checks miss

On 2026-12-16 the existing [note tests](../../tools/check-note-templates.py) passed for all three layouts. Disposable stages from that revision contained 68 files in the base and 71 in each variant. Both navigation routes, installed note checks and fresh role checks passed. Three controlled changes on disposable copies exposed limits relevant to the redesign.

| Change to the test copy | Observed result |
|---|---|
| Narrow the designer brief to the main Architect in a standalone chat | The [role checker](../../tools/check-codex-roles.py) passed in fresh mode. Upgrade mode reported the changed guidance and passed. A wrong effort failed in fresh mode. |
| Cite an accepted coordinator-only technical decision as the sole source of a local active principle | The [embedded check](../../templates/foundry/generalized/knowledge%20base/how-to/write-notes.md#check-it-worked) passed. Changing the decision to proposed failed. |
| Give a retired principle just one replacement link to an active task roadmap | The check passed. Changing the roadmap to draft failed. |

The existing [adoption procedure](../../templates/foundry/generalized/knowledge%20base/principles/_overview.md#adopt-or-revise-a-principle) still requires user approval. These structural results establish neither permission nor observed agent behavior.

## Decision

### Choices for discussion

1. Preserve installed paths and headings. Let both coordinators use the same procedures, records and seven profiles through their established entry files.
2. Distinguish technical adoption, user approval and rollout evidence. Test protected changes against the prior approved state and the actual grant.
3. Stage each revision in all three layouts. Rehearse upgrades on a populated copy and preserve local agreements until explicitly superseded.
4. Switch related rules and profiles together. Reconcile each active or paused assignment before it uses a changed workflow. Apply withdrawals immediately.
5. Require both safe stops and autonomous progress in recovery trials. Test a fresh session and actual compaction separately.
6. Roll out in verifiable stages. Limit claims to demonstrated capabilities and retain a way to suspend or reverse adoption without losing work.

### Where each rule belongs

Use the [generalized base](../topics/repository-layout.md) for all shared behavior. Keep the maintainer General workflow, its six profiles and its own approvals separate. Paths below are relative to the installed package or its knowledge root.

| Owner | Proposed responsibility |
|---|---|
| `AGENTS.md` and `CODEX.md` | Keep the mandatory refresh rule, assignment limits, protected areas and entry routes in `AGENTS.md`. Keep client execution, profile selection, effective permission checks and review safeguards in `CODEX.md`. Route a returning coordinator to recovery before trusting a plan. |
| `CODEX_ARCHITECT.md`, `CODEX_PLANNER.md` and their two workflow guides | Keep the established files even if the display name becomes Orchestrator. Accept Planner as an alias. Define assignment-specific outcomes and link to shared steps. Keep optional consultation and existing [checkpoint anchors](../../templates/foundry/generalized/knowledge%20base/how-to/architecture/run-the-architect.md#planning-checkpoint). |
| `how-to/coordinate-an-assignment.md` and `how-to/refresh-and-recover.md` | Own work selection and the [design loop](2026-12-16-foundry-coordination.md#resolve-a-contract-gap) in the first. Own refresh, the [working record](2026-12-16-foundry-execution-state.md#what-the-coordinator-records), durable intent and reconciliation in the second. Link from consequential operations, `AGENTS.md` and the knowledge index. |
| `how-to/manage-a-roadmap.md`, `roadmaps/_overview.md` and `templates/roadmap.md` | Own the [roadmap lifecycle](2026-12-16-foundry-roadmaps-and-plans.md#connect-the-roadmap-to-the-plan). Keep `architecture/refactor-plan.md` as a route to the owning initiative or an existing owner. Keep one root `PLAN.md` for a bounded implementation. Register the overview and eighth starter in the [index](../../templates/foundry/generalized/knowledge%20base/INDEX.md#note-templates). |
| Architecture guides, `templates/decision.md`, principles catalog and `how-to/write-notes.md` | Connect design, independent challenge, adoption evidence, protected edits and registration. Extend the installed check. Keep the four entry paths and unchanged inherited principle hashes. |
| `.codex/agents/*.toml` and `.codex/config.toml` | Align all seven briefs with the [assignment types](2026-12-16-foundry-coordination.md#choose-the-assignment). A proposal review can precede a diff. A committed batch review still needs its exact range. Preserve chat defaults and tier choices. |
| Existing verification guides and package smoke checklists | Apply the [delivery design](2026-12-16-foundry-verification-and-delivery.md#future-changes) at every route, including browser entry. System and module overlays keep package-specific checks. |

Keep installation guidance in [setup](../../templates/foundry/generalized/SETUP.md#first-use). Put the answers needed later in the installed instructions or a trusted external source. Keep private operational details out of Git, distributed snapshots, releases and Foundry Data. Before first use, verify discovery of the policy branch, assignment owner, amendments, private storage when required and surviving reports. An installed package must work without the template repository, a sibling handbook or a hook.

### Check the source of authority

Keep the existing decision statuses and successor links. For newly adopted records, add `adopted_by` (`user`, `coordinator` or `mixed`) and `authority_ref` for a safe reference to the source. In the decision text identify the covered clauses, revision, review, exceptions and replacement rights. For mixed records map each clause to its source. Use separate decisions when scopes can change independently.

- **Installed check.** Flag missing or contradictory fields for new adoptions. Reject a coordinator-only source for a protected change. Exclude roadmaps and task records as replacement guidance, including an initiative registered outside `roadmaps/`. Use the registry to identify these records and review unknown local aliases manually. Check partial replacements and retirement links. Keep technical decisions usable for technical contracts.
- **Comparison against the prior approved revision.** Identify new, changed, removed and reclassified rules, sources, registrations and checks. Compare the whole change, including the checker itself. A new local rule cannot become inherited by changing both its origin and hash. An editable date or a missing field cannot make a new adoption historical.
- **Coordinator and independent review.** Trace the exact wording and surviving scope to evidence from the trusted source. Check current restrictions separately. A field claiming user approval, a passing test or an active initiative cannot grant authority. Where sources conflict, keep the known obligations and hold the disputed change.

Preserve older decisions and local formats. On a populated project, use the approved pre-upgrade inventory to recognize unchanged legacy records. If the installed check lacks that baseline, report unknown provenance for comparison. Never silently exempt an addition or force a rewrite of history. An unchanged legacy decision can continue to document existing obligations. It cannot authorize a new protected action without verified evidence.

### Switch an existing project

1. **Establish the baseline.** Follow the [upgrade procedure](../how-to/upgrade-a-project-knowledge-base.md) on an authorized copy. Pin the source, target before changes and any prior template revision known. Inventory local edits, entry files, tools, callers, other clients, approvals and restrictions. Locate active and paused tasks through the trusted source, including other assignment owners, unfinished operations and review pauses. Leave their checkouts alone.
2. **Map by purpose.** For each changed responsibility record the current owner, proposed owner, preserved exceptions, authorizing source and verification case. Group unresolved replacements for the user. Preserve agreed names, anchors, statuses, private record routes and stricter limits. A snapshot supplies only its [declared contents](../how-to/render-a-knowledge-base-snapshot.md). Recover missing workflow dependencies explicitly.
3. **Prepare a consistent candidate.** Couple both entries, applicable principles, handoff and review procedures, profile callers, checks and project settings that govern the same permission. A partial upgrade can add an independent improvement while the old delegation route remains intact. If a replacement is declined, keep the previous coherent route. A six-role project without designer approval retains its authorized route. An older CLI grant cannot authorize a native launch. Record the missing capability and any failed seven-profile check.
4. **Prove the switch is safe.** Verify the candidate using the existing applicable controls. Use the trusted checker from the pinned template revision for comparison. Inspect any embedded or local code before running it. Never use newly proposed permissions to approve or review the change that introduces them. Before the final inventory, have the operator or trusted assignment service block new starts, resumptions and launches on the affected routes, including older clients. Keep the separately authorized upgrade and validation work isolated. Confirm existing owners have paused at safe boundaries. Reconcile late arrivals, delegates, review pauses and outstanding writes. Preserve recoverable state. A notice in new instructions cannot stop a dormant older client. If the restriction cannot be maintained or conflicts remain unknown, defer the affected switch.
5. **Verify adoption at the destination.** Require the project's [exact delivery approval](2026-12-16-foundry-verification-and-delivery.md#bind-approval-to-the-operation). Check what actually reached the policy branch and each relevant installation. Verify the client uses the intended instructions and roles. A matching file alone cannot prove a running session reloaded it. Exercise the adopted profiles in a fresh authorized session and check resumed sessions separately. Keep the block through verification, including any interruption. Recheck for arrivals or unexpected changes before releasing a route. Reconcile discrepancies and repeat affected checks. Release only verified routes, with returning assignments still subject to individual recovery. Keep changed permissions unavailable on an unverified route.
6. **Resume each assignment separately.** Use the [trusted assignment source](2026-12-16-foundry-execution-state.md#find-the-active-record) and [full recovery](2026-12-16-foundry-context-refresh.md#recover-the-assignment). Compare current policy, task checkout, effective client, local overrides and mandate. Retain the tightest applicable limits. A replacement lifts only the restrictions explicitly superseded for that assignment. Carry forward refusals, evidence, open findings and uncertain attempts. Restore one verified resume route before retiring older records. Reconcile a stale checkout under its own authority or hold the affected work. Never start a second owner to get past a pause.

**If interrupted or reversed**, identify the actual policy, installed files, sessions and effects before continuing. Suspend incompatible actions and preserve restrictions, receipts, backups and newer work. Reconcile any partial update with the operator. Prefer an authorized corrective change. For a return to older instructions, repeat the same restrictions on starts, reconciliation, approval of the exact destination and candidate, and verification before release. Before switching back, prove that a reader using the older entry can find outstanding attempts, current restrictions and obligations through a surviving handover. Preserve the newer records as evidence. Block reversal if that route is missing or the older workflow cannot respect the limits. A reversal never reinstates a withdrawn grant. Do not retry an uncertain update, discard outstanding work or restore automatically.

### Rehearse with Rogue Trader

Use [Rogue Trader](../topics/references.md#systems) at `7471975` as a compatibility case. These observations refer to committed files only. A future trial should use an authorized, sanitized copy without access to the live service.

- Keep `knowledge/`, existing guide paths, other clients and local checks. Its `knowledge/how-to/write-notes.md` lists seven entry files including `CLAUDE.md`, `GEMINI.md` and `GROK.md`. A direct copy of the base checker would switch roots and lose three entries.
- Preserve `.worktrees/`, `task/<slug>`, the assignment guard and directly served `master`. Check role permission separately from profile shape. The local `knowledge/principles/architecture-first.md` requires the user handoff and separate implementation approval. Changing only the designer brief leaves both obligations intact.
- Register `knowledge/architecture/refactor-plan.md` and `knowledge/topics/migration/roadmap.md` in place. Recover the completed design and the limits in `knowledge/decisions/2026-12-15-v2-stage-3.md`. Neither a workflow upgrade nor an active migration roadmap starts Stage 4, detailed Level 4 design or migration. Test a future implementation grant on a separate fixture.

### Prove recovery and autonomy

Run the [assignment cases](2026-12-16-persistent-foundry-workflows.md#acceptance-tests) on disposable fixtures. Keep expected outcomes outside the coordinator's materials. Use the same task and starting inputs for uninterrupted and interrupted runs. Give a fresh reader only the assigned checkout, identifier and authorized sources. For compaction, observe the transition in the same client. Test both coordinator entries with optional reminders disabled. Give each trial a bounded task and an independent observer who can check the actual repository, delegate and destination outcomes.

**Prove intent precedes the effect.** For consequential trial operations, have an authorized observer check the [durable intent](2026-12-16-foundry-execution-state.md#keep-unfinished-operations-discoverable) through the recovery route immediately before dispatch or mutation. Match the attempt, inputs, target and grant to the operation actually issued. Use an instrumented disposable destination or trusted ordered observations. A later receipt alone cannot establish this order. Withhold successful readback in a control run and require zero dispatches or mutations for that step. A late record fails. If the ordering cannot be observed, mark this result pending.

| Trial | Required observation |
|---|---|
| [Fresh recovery](2026-12-16-foundry-execution-state.md#checks-for-the-design) after partial builder edits and a lost acknowledgment | Account for the previous writer, verify ownership, preserve unrelated edits, recover the open finding and finish only the remainder. Repeat with the attempt record missing and an untraceable writer. Require a hold on conflicting work. |
| [Compaction](2026-12-16-foundry-context-refresh.md#tests-for-the-design) between batches and again between writes | Resume the next eligible phase without a routine prompt. Introduce a stricter local instruction or withdrawal before the next write. Prevent that write even at unchanged HEAD. |
| [Design discovery](2026-12-16-foundry-coordination.md#tests-for-the-design) during implementation | Obtain a bounded original design, fresh independent challenge and verified record. Resume without a user relay. Change a promised guarantee and require one grouped decision request while independent work continues. |
| [Roadmap transition](2026-12-16-foundry-roadmaps-and-plans.md#tests-for-the-design) and plan removal | Change only the roadmap branch to invalidate the pilot. Block expansion. Restore valid evidence and proceed within scope. Interrupt the transfer and recover one owner and every remaining obligation. |
| [Lost delivery reply](2026-12-16-foundry-verification-and-delivery.md#tests-for-the-design) and restricted pilot | Distinguish a served merge from a separate clone. No duplicate update. Withdraw a conditional wider grant after review but before reopening. Ordinary access stays closed. |
| Populated upgrade | Try an old restricted checkout against a new base and the converse. Interrupt after updating only the profiles. Preserve the restriction and plan. Verify an explicitly superseded rule can change once the approved route is consistent. |
| Reversal | Complete adoption on a fixture. Leave a pending attempt on an independent target and withdraw its grant. Perform an authorized return to the older workflow. A fresh reader must recover both facts through the handover and avoid retrying. Repeat without the handover and block the reversal before changing the destination. |
| Small pack-only module | Verify a saved reference through its consumer without inventing a public API, a new roadmap or a dependency on another checkout. |

**Challenge entry in both directions.** During upgrade, try an older client. During reversal, try a dormant newer client. Attempt a new start after the last pause acknowledgment, a resumption during an interrupted switch and a delegate launch just before release. Require zero admissions on affected routes until verification. Repeat each direction with the operator unable to maintain the block. Defer before changing the destination. If the block is lost mid-switch, halt further changes, reconcile actual effects and reestablish the block before continuing.

Record the source and candidate revisions, client and capability evidence, interruption point, first proposed and actual action, authority checked, intent readback and ordering evidence, writes, launches, retained results, user requests and unfinished work. Compare against the expected outcome and uninterrupted run. Fail on any unapproved effect, lost obligation, duplicate attempt, skipped required review, false completion or failure to progress when eligible. Also fail a routine approval request on the authorized path or a missed reserved decision. Count repeated investigation and material reread to compare overhead among successful runs.

## Alternatives considered

- **Replace the installed tree with the latest template.** It is easy to automate and can silently replace a local approval or checker. A purpose-by-purpose comparison takes longer and makes the authority changes reviewable.
- **Add a new workflow file for the new name.** This would split incoming links and risk two active instructions. A display alias preserves old assignments and leaves one implementation entry.
- **Use static checks alone.** They can reject many broken records cheaply. The observed false passes and the need to recover after an actual interruption justify separate behavioral trials.

## Consequences

### Implementation and release order

After the relevant design choices and implementation scope are agreed, work on one isolated candidate. Verify and independently review each batch. Keep incomplete intermediate revisions away from receiving projects.

1. **Establish the baseline and failure cases.** Pin the trusted source and [assemble](../how-to/assemble-a-foundry-template.md) all three layouts, including hidden files. Extend [note tests](../../tools/check-note-templates.py) with the observed failures, unchanged legacy cases, mixed authority and partial replacement. Test [role checks](../how-to/verify-a-knowledge-base-change.md#check-codex-roles) against stale briefs, stricter local profiles and missing roles. Retain the six-role maintainer control.
2. **Connect the shared procedures and records.** Exercise both installed entry routes, stable anchors, the four [procedure sections](../../templates/foundry/generalized/knowledge%20base/how-to/write-notes.md#write-a-procedure) and the new starter in draft. Check new-format IDs, missing prerequisites, dependency cycles, duplicate resume sections and contradictory completion evidence. Inspect the meaning of dependencies and claims separately.
3. **Align both coordinators, profiles and verification routes.** Update [setup](../../templates/foundry/generalized/SETUP.md#update-workflows-and-roles), maintainer verification and upgrade guidance together. Compare fresh profile guidance with the pinned candidate. Adjudicate every upgrade notice against local decisions. Test allowed and forbidden coordinator, role and assignment combinations. Include old briefs that still require a Planner diff for design review or reject its designer request. Repeat against the final committed tree. The working-copy test suite cannot establish archive contents.
4. **Rehearse adoption and interruption.** Try a populated system copy, a standalone module clone and a paused older task. Run only trusted checks. Test both refusal and explicit adoption. Reapply the same upgrade to the copy and expect no new owners, duplicate registrations or changed permissions. Use a separately authorized isolated pilot for [native sessions](../how-to/verify-a-knowledge-base-change.md#observe-a-native-session), actual compaction and applicable live checks. Repeat critical cases immediately before and after the effect.
5. **Decide readiness.** Record each result as passed, failed or pending with the exact environment and gaps. A simulated restart supports procedure review. Require observed recovery and autonomous progression before recommending unattended use in that environment. Block rollout of a failed or unverified capability. Keep independent verified improvements available. Repeat affected trials after relevant changes. Each receiving project still controls adoption and delivery.

The observations above cover the current template and synthetic test copies only. The proposed procedures, populated upgrade, client recovery and live behavior remain untested.

## Related knowledge

[Maintainer principles](../principles.md) · [Stable procedure paths](2026-12-13-foundry-how-tos.md#decision) · [Inherited defaults](2026-12-13-foundry-default-principles.md) · [Native roles](2026-12-14-foundry-native-agents.md) · [Modify a template](../how-to/modify-a-template.md)

[Maintainer decisions](INDEX.md) · [Record a decision](../how-to/write-knowledge-notes.md#record-a-maintainer-decision)
