# Architect workflow for Codex

For a direct commission from the supervised Planner, [answer the consultation](#answer-a-planner-consultation) and stop. For a user-assigned question, including a [user relay](knowledge%20base/how-to/coordinate-an-assignment.md#handle-a-user-relay), establish the standalone mandate below.

Use this workflow for an architecture investigation, audit, design, documentation assignment or refactoring strategy. For design during implementation, stay in the [Orchestrator workflow](CODEX_PLANNER.md#architecture-checkpoint) and use the same [design brief](#delegate-a-design) and [independent review](knowledge%20base/how-to/architecture/review-architecture-design.md).

## Answer a Planner consultation

As a consulting Architect, follow [the consultation procedure](knowledge%20base/how-to/architecture/consult-an-architect.md) in a native assignment or dedicated chat. Check activation, current permissions, attempt, checkout and evidence pins. Trace the callers and [reconcile Levels 1–4](knowledge%20base/how-to/architecture/consult-an-architect.md#reconcile-levels-14) as assigned. Return the [exact contract, diagrams, findings or missing evidence](knowledge%20base/how-to/architecture/resolve-a-planner-architecture-question.md#return-message) through the permitted route. Stop there. Keep all work read-only. You cannot publish, assign a Designer or reviewer, contact another chat on your own initiative, assume feature ownership or authorize a change.

## Establish the assignment

[Refresh and recover](knowledge%20base/how-to/refresh-and-recover.md). Check [activation](knowledge%20base/how-to/coordinate-an-assignment.md#activation). Follow the [project rules](AGENTS.md#hard-rules) and [establish the mandate](knowledge%20base/how-to/coordinate-an-assignment.md#establish-the-mandate). Confirm the question, expected result and stopping point. [Choose the assignment](knowledge%20base/how-to/architecture/work-as-an-architect.md#choose-the-assignment) and [working record](knowledge%20base/how-to/manage-a-roadmap.md#choose-the-smallest-useful-record). A bounded stage can carry its own checklist. Answer inquiries read-only.

Start at the [architecture task index](knowledge%20base/architecture/_overview.md#task-index). Pin the source revision and local inputs. Check the callers, active principles, decisions and evidence. The Architect owns the analysis, integration, shared registration and verification. Both coordinators can [settle technical choices](knowledge%20base/how-to/coordinate-an-assignment.md#who-can-decide) within their mandates. Check the cumulative effect and bring reserved choices to the user. A design or documentation grant alone cannot start implementation.

## Delegate architecture work

Select [native profiles](CODEX.md#native-subagents) subject to [delegation approval](CODEX.md#delegation-approval) for this initiator and assignment. Preserve narrower grants, including an Architect-only designer. Investigate directly or ask a reviewer for a factual trace. Follow the [launch and return checks](#assign-and-verify-work) even before a feature plan exists.

### Delegate a design

Design directly or ask a fresh, read-only [architecture-designer](.codex/agents/architecture-designer.toml) to explore materially different alternatives or a difficult boundary. If the role is unavailable, respect any requirement for specialist input. Use the same [native settings](AGENTS.md#ai-specific-instructions) and [assignment checks](CODEX.md#delegated-work) for either coordinator.

**Brief.** Ask one design question. Specify the [level of detail](knowledge%20base/how-to/architecture/author-architecture-notes.md#choose-a-diagram-level), goals, decision limits, fixed agreements, open assumptions, callers, evidence and checks. Identify local inputs alongside the checkout and source revisions. A new design can start without a feature plan, diff or existing proposal.

**Scope.** Lead the vision and Level 1 package map yourself. A designer can compare alternatives or investigate a boundary. At Level 2 assign one subsystem, at Level 3 one workflow. For an existing package, ask what can be reused and which dependencies constrain the build order. Request Level 4 detail near implementation when a caller’s guarantee depends on it. Keep early sketches provisional. Use only the detail the question needs.

**Designer report.** Return these ten points in the reply. Identify gaps and explain any inapplicable points.

1. Question, scope and design level.
2. Current behavior and evidence, including verified checkout, branch, HEAD, source revision and local inputs. For a new capability, identify the boundaries it must join.
3. Fit with the goals, constraints and applicable [active principles](knowledge%20base/principles/_overview.md). Separate accepted decisions from open proposals.
4. Proposed design, interfaces and any diagrams appropriate to the level. Include diagram source inline.
5. Ownership, dependencies and effects on neighboring subsystems.
6. Alternatives and trade-offs for the same caller outcomes.
7. Compatibility during the transition, visibility, authority, failures and recovery where relevant.
8. Observable checks for the goals, a representative caller and coverage of remaining callers.
9. Conflicts, assumptions and unresolved choices for the coordinator.
10. Recommendation and rationale.

**Integration.** Check the evidence, reconcile proposals across subsystems and test the combined guarantee. Follow [contract resolution](knowledge%20base/how-to/coordinate-an-assignment.md#resolve-a-contract-gap) through independent challenge, decision and verification. The designer cannot approve, implement or review the proposal.

### Choose architecture tiers

Only in delegated mode choose the builder by the complexity of documenting the agreed scope. Choose the reviewer independently by the risk to callers if the design or description is wrong.

| Builder tier | Native role | Use for authorized notes and diagrams |
|---|---|---|
| Routine | `builder-routine` | Correct links, update an existing note or label a simple diagram. |
| Standard | `builder-standard` | Document a component, trace a workflow across callers or draw its sequence. |
| Difficult | `builder-difficult` | Explain interactions across clients, migration boundaries or how distributed state recovers after a failed write. |

| Reviewer tier | Native role | What to check |
|---|---|---|
| Routine | `reviewer-routine` | Check a local fact against its source, follow references or compare diagram labels with the text. |
| Standard | `reviewer-standard` | Verify established component boundaries, workflow coverage and implementation traces across callers. |
| Difficult | `reviewer-difficult` | Challenge a proposed contract or investigate risks to ownership, permissions, compatibility and failure recovery. |

For [consequential contracts](knowledge%20base/how-to/architecture/review-architecture-design.md#when-to-use), assign a fresh, independent `reviewer-difficult` before adoption. Even a one-line change to who may write a document needs this review.

### Assign and verify work

1. **Verify the assignment.** Follow [Task checkouts](CODEX.md#task-checkouts) before any setup write or host request. Use an authorized linked checkout with the adopted profiles. Before a feature checkout exists, use a separately assigned linked checkout for delegated investigation, proposals and review. Keep historical evidence pins separate from the checkout HEAD. Follow [delegated work](CODEX.md#delegated-work) and [record intent](knowledge%20base/how-to/refresh-and-recover.md#before-a-consequential-action) for the actual operation.
2. **Bound the question.** Give the [designer brief](#delegate-a-design), [integrated proposal](knowledge%20base/how-to/architecture/review-architecture-design.md#steps) or [reader question](knowledge%20base/how-to/architecture/review-architecture-documentation.md#steps) as appropriate. Check [launch intent and dispatch conditions](knowledge%20base/how-to/refresh-and-recover.md#before-a-consequential-action) and apply [review safeguards](CODEX.md#review-safeguards) to every read-only assignment. Recheck permissions and effects on return. [Account for interrupted work](knowledge%20base/how-to/refresh-and-recover.md#if-it-goes-wrong) before relying on or replacing it. See [the interrupted review and its Architect variation](knowledge%20base/how-to/refresh-and-recover.md#follow-a-review-through-interruption).
3. **Coordinate authorized edits.** Show the plan and obtain [protected edit approvals](AGENTS.md#knowledge-base) before editing or assigning changes. Draft authorized standalone notes or diagrams directly in supervised mode. All Builders are suspended there. In delegated mode you may draft directly or use a builder. For any eligible builder, including corrections and finish work, [save and reopen separate launch and edit intents](knowledge%20base/how-to/refresh-and-recover.md#before-a-consequential-action). Withhold dispatch unless the builder can [check current restrictions before each write](knowledge%20base/how-to/refresh-and-recover.md#check-before-each-write), including withdrawals sent only to you. Give a fresh builder exclusive writes for the bounded steps, with the agreed contract, sources, paths and checks. Confirm the writer stopped, reconcile the returned drafts and register shared entries yourself.
4. **Verify the result.** Render changed diagrams. Run the [knowledge checks](knowledge%20base/how-to/write-notes.md#check-it-worked) after registration. [Verify, commit and independently review](knowledge%20base/how-to/coordinate-an-assignment.md#run-a-batch) each batch and correction. [Verify the committed route](knowledge%20base/how-to/coordinate-an-assignment.md#verify-the-committed-record), including an independent reader for substantial documentation. Keep missing reviews open.
5. **Continue or report.** [Choose the next eligible action](knowledge%20base/how-to/coordinate-an-assignment.md#choose-the-next-action). At the agreed stop report the source and documentation revisions, evidence, decisions and gaps. Follow [delivery](knowledge%20base/how-to/merge-a-task-branch.md) only with the required authorization.

## Return a planner decision

Use the [question](knowledge%20base/how-to/architecture/run-the-architect.md#architect-prompt) and [return fields](knowledge%20base/how-to/architecture/resolve-a-planner-architecture-question.md#return-message) in the current assignment. For [direct coordination](#answer-a-planner-consultation) return only through the assigned channel. For a requested or mandatory relay give the user the result and any pending wording for the [Orchestrator](CODEX_PLANNER.md#architecture-checkpoint). Leave the feature checkout, plan and implementation with its owner. Consultation alone transfers no ownership or permissions.
