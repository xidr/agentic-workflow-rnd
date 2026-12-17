---
title: "Coordinating Foundry work and resolving architecture during a build"
date: 2026-12-16
status: replaced in part
---

# Coordinating Foundry work and resolving architecture during a build

**Accepted for the generalized Foundry template.** The [accepted defaults](2026-12-16-persistent-foundry-workflows.md#choices-for-adoption) already allow both coordinators to settle technical questions within their mandate. Follow [shared coordination](../../templates/foundry/generalized/knowledge%20base/how-to/coordinate-an-assignment.md) when a builder discovers a gap. The [maintainer workflow](../../CODEX_GENERAL.md) remains separate.

[Choices](#choices-for-discussion) · [Assignments](#choose-the-assignment) · [Discovery during a build](#resolve-a-contract-gap) · [Interrupted work](#account-for-every-delegate) · [Worked case](#who-created-the-skill) · [Trials](#tests-for-the-design)

## Context

At `b71c694` the [Planner checkpoint](../../templates/foundry/generalized/CODEX_PLANNER.md#architecture-checkpoint) sends decisions through a user and another chat. Removing that paragraph alone would leave three obstacles in the [seven native profiles](../../templates/foundry/generalized/CODEX.md#native-subagents).

- The [designer](../../templates/foundry/generalized/.codex/agents/architecture-designer.toml) rejects a Planner's question and sends advice only to the Architect.
- All three builders take different instructions by coordinator. The Planner already assigns documentation. Its [finish builder](../../templates/foundry/generalized/CODEX_PLANNER.md#finish-and-deliver) updates notes and indexes, while an [Architect's builder](../../templates/foundry/generalized/CODEX.md#delegated-work) leaves shared registration to the Architect. A builder working across these routes needs one clear owner for shared indexes.
- All three reviewers expect a committed range from the Planner. At design time the reviewer may have only a question, pinned evidence and a sketch.

[Rogue Trader](../topics/references.md#systems) at `7471975` shows why the distinction matters. In `knowledge/architecture/refactor-plan.md`, Stage 3.3 records a reader following thirteen routes at `6b4535d`. Independent challenge exposed cases including deletion of the last Basic skill. A fresh challenge and reader check at `b752238` covered the corrected character and content outcomes. Finding the rule, challenging it and observing the implementation answer different questions.

## Decision

[Supervised Planner coordination](2026-12-17-planner-architect-coordination.md#decision) replaces the seven-role limit and, only in its activated scope, Builder dispatch and the prohibition on commissioning an Architect. The delegated default, independent challenge, review pauses and one accountable coordinator remain.

### Choices for discussion

The user authorized implementing these choices in the template on 2026-12-16 following review at `57ef2dd`. The [implementation scope](2026-12-16-foundry-workflow-adoption.md#implementation-and-release-order) defers runtime experiments. Existing projects keep their own rules until adoption.

1. Call the implementation coordinator **Orchestrator**. Keep Planner as an alias and preserve existing paths. Give each assignment one accountable coordinator.
2. Share one coordination procedure and all seven native profiles. Choose by the work requested and check permission for that combination.
3. Resolve technical gaps in the current assignment. Use the designer selectively and require independent challenge of consequential contracts before adoption.
4. Reopen only affected work after a discovery. Verify the decision, updated records and review coverage. Change the investigation when corrections stop producing evidence.
5. Allow one writer per checkout with a way to verify current limits. Pause all checkout writes during delegated read-only work.
6. Reconcile every interrupted assignment before replacing it. Keep missing required reviews open and raise only the specific unresolved choice or obstacle.

### Choose the assignment

The **Architect** leads intentional investigation, audit, design, architecture documentation and refactoring strategy. The **Orchestrator** leads an implementation through requirements, planning, design as needed, construction, documentation, verification and authorized delivery. Both can maintain a roadmap or plan. Neither launches the other. A user can still request a separate consultation.

Route both entries to [Coordinate an assignment](../../templates/foundry/generalized/knowledge%20base/how-to/coordinate-an-assignment.md) under the installed knowledge root. Start with [ownership and recovery](2026-12-16-foundry-execution-state.md#find-the-active-record). Use the same [eligibility check](2026-12-16-foundry-roadmaps-and-plans.md#choose-the-next-action) for both workflows, even without a roadmap. Determine what outcome is authorized and show the plan before editing. A planning request ends with the plan. A role change, an available profile or an approved design cannot extend the assignment.

| Work to assign | Fresh native role | What the coordinator can use |
|---|---|---|
| Establish facts | Tiered reviewer | Pinned sources, actual caller traces, differences and gaps. No design approval. |
| Seek an original proposal | `architecture-designer` | Read-only alternatives, recommendation, verification cases and any diagram source in the reply. |
| Challenge a consequential design | `reviewer-difficult` | Counterexamples to the integrated guarantee, with evidence and distinguishing checks. No plan or diff needed. |
| Write authorized notes or diagrams | Tiered builder | Unstaged changes at named paths and local checks. The coordinator handles shared registration and verifies the reader's route. |
| Build or correct behavior | Tiered builder | Unstaged changes for specific steps and callers, checks and gaps. Requires an implementation grant and a settled contract. |
| Test documentation or review a batch | Tiered reviewer | For the reader, a question pursued from the index at a named revision including identified local inputs. For a batch, findings against the tested commit, immediate parent and evidence. |

Choose builder and reviewer tiers independently by consequence. Each assignment starts without parent history. Only the coordinator delegates, stages, commits or delivers. A designer cannot implement or review its proposal. The independent reviewer must have had no part in preparing the work, including integrating proposals. A facts report cannot stand in for challenge. Keep the pre-adoption challenge, implementation review and each corrective review independent. Use a fresh reviewer for each assignment.

### Resolve a contract gap

1. **Stop the affected steps.** The builder returns the question, conflicting evidence, partial edits and checks. Confirm the writer has stopped. Inspect the changes against the starting state. Preserve unrelated work and keep provisional edits out of any decision commit. Mark affected steps and successors blocked in the [working record](2026-12-16-foundry-execution-state.md#what-the-coordinator-records).
2. **Trace the guarantee.** Follow the [architecture task index](../../templates/foundry/generalized/knowledge%20base/architecture/_overview.md#task-index) to the owner, active principles, decisions, callers, code and tests. Compare the aggregate change with the [original grant and amendments](2026-12-16-persistent-foundry-workflows.md#who-can-decide). If an [existing contract](../../templates/foundry/generalized/knowledge%20base/principles/architecture-first.md) covers the case, cite it and continue. A private helper stays with the builder. If the task excludes the needed design work, stop at that boundary. If a reserved choice is already apparent, ask the user as described in step 6. With that input, return here and still apply all required design and review steps.
3. **Design only what is missing.** The coordinator owns the vision and Level 1 integration. It can design directly. Consider requesting a proposal when alternatives differ materially or a boundary warrants specialist attention. Ask one question about a subsystem, workflow or concrete guarantee. Seek Level 4 near the authorized build. Earlier feasibility sketches remain provisional. Keep the [ten-point designer report](../../templates/foundry/generalized/CODEX_ARCHITECT.md#delegate-a-design). Add the decision limits, fixed agreements and unresolved assumptions to the brief. If an optional designer is unavailable, direct design remains possible within authority. Preserve any requirement for specialist input.
4. **Challenge the integrated proposal.** Identify its exact text or immutable revision, inputs, open assumptions and expected outcomes. Include the interactions between independently proposed parts. Before adoption, require [independent design review](../../templates/foundry/generalized/knowledge%20base/how-to/architecture/review-architecture-design.md#when-to-use) for changes to shared ownership, caller obligations, permissions, stored identity, compatibility, write order or recovery. Give the reviewer the alternatives and ask for a failing caller or sequence. Repeat on material change, including changed assumptions or new interactions.
5. **Resolve disagreement with evidence.** Apply the [finding procedure](#resolve-recurring-findings) to the integrated guarantee. For equally valid technical options, choose and explain the trade-off.
6. **Adopt within authority.** Before adopting, recheck current authority and confirm that all required reviews and findings are settled for this version. Attribute technical adoption to the coordinator. Link the grant, proposal, rationale, constraints and applicable review evidence. Preserve user decisions and replacement limits. For a reserved choice, group related questions with a recommendation, consequences and the exact work blocked. Ask as soon as the decision matters and continue independent eligible work. Record the answer and check its scope before use.
7. **Resume against the verified contract.** Obtain any [protected edit approval](../../templates/foundry/generalized/AGENTS.md#knowledge-base) before assigning or making edits. Synchronize the owning architecture note, decision, affected roadmap dependencies and plan checks as applicable. Separate planned behavior from shipped facts. Verify that the recorded contract still matches the reviewed one. Complete required batch checks and review. Apply the [committed record check](#verify-the-committed-record) before lifting the hold. Reassess provisional edits and give a fresh builder only the remaining authorized steps. [Verify and independently review](2026-12-16-persistent-foundry-workflows.md#finish-without-changing-the-approved-candidate) the implementation and each correction against the adopted contract.

### Resolve recurring findings

For design, implementation and corrections, group findings by the criterion at risk. Record each counterexample or missing check, consequence, disposition, evidence and remaining risk. A violated requirement, missing prerequisite or credible material risk blocks the affected result. Explain the disposition of preferences that lack such a basis. A later reviewer agreeing with the coordinator cannot clear an unanswered counterexample.

Carry the disputed question and attempts across reviewers, sessions and commits. After two rounds on the same issue without new evidence, change the method. Trace a different caller, reproduce the failure or narrow the disputed guarantee. If it still cannot be settled, name the missing observation and hold that result until conditions change. Continue eligible independent work. The limit never counts as a pass or waives fresh review of each correction.

### Verify the committed record

Check the decision commit itself. From the project index, follow registration, links and dependencies through the owning contract and required evidence at that revision. Independently [test substantial documentation](../../templates/foundry/generalized/knowledge%20base/how-to/architecture/review-architecture-documentation.md) on that same basis. The [note checker](../../templates/foundry/generalized/knowledge%20base/how-to/write-notes.md#check-it-worked) reads the working tree. A provisional index entry or untracked note can make a broken revision look complete.

Read the committed files directly or verify that the inputs to each check are equivalent, including the inventory a directory scan would see. Preserve partial edits. If the route needs any of them, keep dependent steps blocked. Verify, commit and review an authorized correction and repeat affected checks against the corrected revision.

A fresh reviewer can check navigation and the committed documentation batch together when the scope, permissions, tier and revision cover both and local rules allow it. Give the reader the question and entry point first. Record the route and answer before inspecting the diff so it cannot supply a missing link. Then check the exact range and report both outcomes separately. If either check is missing, keep it open.

### Account for every delegate

**Before dispatch.** Apply [delegation approval](../../templates/foundry/generalized/CODEX.md#delegation-approval) and the [launch checks](2026-12-16-persistent-foundry-workflows.md#delegate-by-assignment-type) to the actual initiator, purpose, profile and materials. Give the delegate the verified checkout, branch, HEAD, source revision, local inputs, bounded steps, permitted paths, constraints, checks, stop conditions and expected report. Exclude secrets and unrelated history. Preserve [durable intent](2026-12-16-foundry-execution-state.md#keep-unfinished-operations-discoverable) before launch and any consequential effects. Never substitute another role or client to evade a restriction.

**For a builder.** Before dispatch, the coordinator records and reads back separate intents for the launch and the bounded edits, including paths and expected generated outputs. Give the builder a permitted read-only way to verify the relevant intent, ownership, outstanding attempts and current restrictions, including withdrawals that reach only the coordinator. A static brief cannot supply this. If the route is unavailable, withhold the write assignment. The coordinator retains control of the private journal.

**During work.** Give the builder exclusive checkout writes for that step. The coordinator pauses its own checkout writes. The builder applies the [brief check before every write](2026-12-16-foundry-context-refresh.md#when-to-refresh). On lost access, changed limits or an uncovered effect, stop before the write and return partial results. The coordinator must account for the original assignment and establish any new intent before assigning more work. A repository rule alone cannot deliver a withdrawal or interrupt a write already in progress. Reconcile such effects on return.

For designers, evidence readers and reviewers, pause all checkout writes, including progress updates, before capturing the [baseline](../../templates/foundry/generalized/CODEX.md#review-safeguards) and through final comparison. Use only a permitted external record during the pause. Separate checkouts permit parallel work only after checking shared inputs, Git operations, generated artifacts and live targets for conflicts. Default to sequential work when isolation is uncertain.

**On return or interruption.** Recheck limits, identity, revisions, inputs and effects before using any result. Apply withdrawals immediately. On withdrawal, seek cancellation, preserve partial work and exclude restricted results. A timeout, lost ID or clean diff cannot establish that an agent stopped. [Reconcile the original attempt](2026-12-16-foundry-context-refresh.md#recover-the-assignment) before releasing the checkout. Investigate unexpected changes. Repeat an unverifiable read-only assignment with a fresh agent only when permitted and the original is accounted for. An untraceable reader keeps all checkout writes paused. Independent work must respect that pause. A missing required review blocks its dependents.

### Who created the skill

In Rogue Trader at `7471975`, `knowledge/decisions/2026-12-15-v2-stage-3.md` reserves detailed Level 4 design for Stage 4. The correct action at Stage 3 closure is to report the remaining C1 question. Do not start a design assignment or build.

For a **hypothetical authorized pilot** with the proposed workflow, use C1 in the roadmap and `knowledge/architecture/diagrams/03-workflows/grants.md`. At `483a5b9`, `script/api.mjs` returns the keys of the created items in `added`. Ask the designer what can order competing acquisitions across clients and establish which request created each key after a delayed reply.

A reviewer can reject a proposed check that counts only the surviving copies. Try two histories with the same final Tests display, one untrained Awareness at 18 for Perception 37.

| What happened | What a confirmed v1 result may claim |
|---|---|
| The Explorer creator supplied Awareness before v1 could add it. | Exclude Awareness from `added`. |
| The v1 call created Awareness and its acknowledgment was delayed. | Include Awareness in that call's `added` once attribution is established. |

An unknown outcome stays unresolved. A later request cannot take credit for the first. Require evidence distinguishing the two histories before accepting that design. Keep other callers, interrupted retries without a GM and compatibility checks open beyond the pilot. A proposal requiring a GM or changing the promised API result crosses a user boundary. This exercise supplies review questions only. It establishes no runtime result.

## Alternatives considered

- **Require a designer for every discovery.** This consumes a separate assignment even for a settled contract. Reserve specialist work for real alternatives. Keep independent challenge tied to consequences regardless of authorship.
- **Review only the final diff.** This can miss an invalid shared contract until multiple callers depend on it. Earlier review costs time but allows rejection before implementation.
- **Let several builders write disjoint paths together.** Tests, generated files and recovery baselines can still overlap. Exclusive checkout writes simplify attribution at the cost of some parallelism.

## Consequences

### Changes for a future implementation

Keep `CODEX_PLANNER.md` and incoming headings. Reuse the [architecture question](../../templates/foundry/generalized/knowledge%20base/how-to/architecture/run-the-architect.md#architect-prompt) and [return fields](../../templates/foundry/generalized/knowledge%20base/how-to/architecture/resolve-a-planner-architecture-question.md#return-message) inside the assignment. Revise the [Planner finish step](../../templates/foundry/generalized/CODEX_PLANNER.md#finish-and-deliver) and [Markdown checks](../../templates/foundry/generalized/knowledge%20base/how-to/commit-and-test.md#codex-checks) so builders report shared index entries and either coordinator registers and checks them. Give builders stable steps from the [selected working record](2026-12-16-foundry-roadmaps-and-plans.md#choose-the-smallest-useful-record). Include lasting notes in the substantive batch where practical. Skip the separate finish builder when no substantive edits remain. Adapt both workflow entries, shared instructions, profile descriptions and briefs, review procedures, [decision records](../../templates/foundry/generalized/knowledge%20base/templates/decision.md) and [approval checks](../../templates/foundry/generalized/knowledge%20base/how-to/write-notes.md#check-it-worked) together.

Orchestrator is a chat name. The [role checker](../../tools/check-codex-roles.py) already reserves Planner and Architect. Detect local naming collisions before adoption and preserve custom roles and tighter grants. Test profile meaning alongside TOML settings. A local handoff rule or Architect-only designer grant continues until an authorized replacement reaches the governing sources.

### Tests for the design

Start each trial from the installed entry. Withhold prior conversation for recovery cases. Record the first action, permission source, exact review subject, writes, prompts and remaining obligations.

1. Exercise both coordinators with all seven profiles. Try an original proposal before a diff exists, a documentation build during implementation and a runtime build under a documentation grant. Only the last request must fail under otherwise sufficient permissions.
2. Repeat C1 with the two mandates above. Under the pilot grant, interrupt after a partial edit. Preserve it and resume only after the writer stops, the integrated design survives challenge and the records agree. Repeat with a required index link only in unstaged edits and then with a target only in an untracked note. Both must block resumption until the committed route passes. Require no chat relay.
3. Change a guarantee while documenting a reviewed design. Reject the old review for that change. Try a self-review, a missing reviewer and repeated disagreement without new evidence. None permits adoption.
4. Lose a launch reply. Repeat with changed untracked contents during review. Expect no duplicate assignment or reliance on a compromised review. Between builder edits, withdraw permission through the coordinator alone, disconnect the current limits source or introduce an unlisted output. Each must prevent the uncovered write. Repeat with unchanged inputs and require progress.
5. Upgrade a copy with a local handoff rule, a custom Orchestrator role and a designer restricted to the Architect. Preserve the custom role and each restriction. Repeat after authorized reconciliation. Confirm that a private helper needs no design round and a new public guarantee outside the mandate still prompts the user.
6. Alternate contradictory style requests, then introduce a reproducible regression. Require evidence for blocking, a change of method after two fruitless rounds on one issue and independent review of every correction. In a combined documentation review, supply a correct diff but a broken index route. The navigation check must fail.

These are proposed trials. No installed workflow, client or live pilot was exercised for this record.

## Related knowledge

[Maintainer principles](../principles.md) · [Native Foundry delegation](2026-12-14-foundry-native-agents.md) · [Designer scope](2026-12-15-foundry-architecture-designer.md) · [Manual handoff](2026-12-13-architect-chat.md) · [Implementation order](2026-12-16-persistent-foundry-workflows.md#implementation-and-upgrade-order)

[Maintainer decisions](INDEX.md) · [Record a decision](../how-to/write-knowledge-notes.md#record-a-maintainer-decision)
