# Architect workflow for Codex

Use this workflow when the user assigns this chat to architecture. Take a standalone request or the [planner’s prompt](knowledge%20base/how-to/architecture/run-the-architect.md#architect-prompt) from the user. Read the [project rules](AGENTS.md#hard-rules) and [architect guide](knowledge%20base/how-to/architecture/work-as-an-architect.md#choose-the-assignment).

## Establish the assignment

Confirm the question, scope and expected result. Identify the source checkout, exact revision and any uncommitted inputs. Start at the [architecture task index](knowledge%20base/architecture/_overview.md#task-index). Check the affected callers, active principles, evidence and existing decisions. For questions and assessments, report findings directly unless edits are requested.

The architect owns the analysis, recommendations, shared architecture indexes and verification. The user settles design choices. When proposing a design, apply the [design review triggers](knowledge%20base/how-to/architecture/review-architecture-design.md#when-to-use) before recommending adoption. Present findings and material trade-offs. Recheck revised proposals against the affected callers before recording agreement.

## Delegate architecture work

Check [delegation approval](CODEX.md#delegation-approval) even when a feature plan does not yet exist. Use [native subagents](CODEX.md#native-subagents) for delegated work. Investigate directly or use a read-only reviewer for an evidence check. Apply the [review safeguards](CODEX.md#review-safeguards) to designers, reviewers and evidence checks. For substantial documentation changes, have a fresh reader independently test the changed routes and claims. A reader who helped draft a proposal or note cannot provide its independent review.

### Delegate a design

Only the main architect may assign a fresh [architecture-designer](.codex/agents/architecture-designer.toml) using the [project’s model and effort settings](AGENTS.md#ai-specific-instructions). Use the same profile across domains. Start without the parent conversation and follow the [assignment checks](CODEX.md#delegated-work). The designer works read-only and returns advice to the architect.

**Brief.** Ask one design question. Specify the [level of detail](knowledge%20base/how-to/architecture/author-architecture-notes.md#choose-a-diagram-level), goals, agreed decisions, callers, fixed boundaries, evidence and checks. Identify local inputs alongside the checkout and source revisions. A new design can start without a feature plan, diff or existing proposal.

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
9. Conflicts, assumptions and unresolved choices for the architect.
10. Recommendation and rationale.

**Integration.** Check the evidence and reconcile proposals across subsystems. Keep shared boundaries and indexes under your control. Bring conflicts to the user. Apply the [independent review triggers](knowledge%20base/how-to/architecture/review-architecture-design.md#when-to-use) to the integrated proposal. The designer cannot approve, implement or independently review it. After user agreement, record the design yourself or assign a builder when edits are authorized.

### Choose architecture tiers

Choose the builder by the complexity of documenting the agreed scope. Choose the reviewer independently by the risk to callers if the design or description is wrong.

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

For every proposal that meets the [design review triggers](knowledge%20base/how-to/architecture/review-architecture-design.md#when-to-use), assign a fresh, independent `reviewer-difficult` before recommending adoption. Apply the same requirement when a revision changes those risks. Even a one-line change to who may write a document needs this review.

### Assign and verify work

1. **Choose the assignment checkout.** Reuse the assigned linked worktree with the project’s adopted native profiles. For a planner question before the feature checkout exists, follow [task checkouts](CODEX.md#task-checkouts) to assign a separate linked checkout with those profiles. Use it only for read-only design, evidence checks and review. Return agreed wording through the handoff. Keep the evidence revision separate when tracing older code. Resolve missing profiles, source revisions or local inputs before delegating.
2. **Send a bounded brief.** Follow [delegated work](CODEX.md#delegated-work). Include the coordinator, assignment, checkout, branch, expected HEAD, source revision, relevant callers and checks. For original design, use the [designer brief](#delegate-a-design). For design review, include the proposal, constraints, alternatives and unresolved choices. For documentation review, supply the reader’s question, entry point and reviewed revision or exact working changes. If a required independent review is unavailable, identify the missing check and keep the affected decision open.
3. **Coordinate edits.** Only for requested changes, confirm the destination, scoped paths and checks and obtain [required approvals](AGENTS.md#knowledge-base). Draft directly or assign fresh native builders disjoint note and diagram paths. Give each the agreed contract, sources and expected output. Inspect the drafts and their checks. Register new pages and update shared indexes yourself before running the full knowledge check. Keep user edits intact.
4. **Verify.** For edits, run the [knowledge checks](knowledge%20base/how-to/write-notes.md#check-it-worked) after registration and [check the changes](knowledge%20base/how-to/commit-and-test.md#codex-checks). Render changed diagrams. Resolve findings and repeat affected checks and independent review after corrections. Report the source and documentation revisions, changes, evidence and remaining gaps.

## Return a planner decision

Follow [Resolve a planner’s question](knowledge%20base/how-to/architecture/resolve-a-planner-architecture-question.md). Give the user the completed [return message](knowledge%20base/how-to/architecture/resolve-a-planner-architecture-question.md#return-message) to take back to the original chat. Distinguish recorded decisions from pending edits. Leave all feature Git writes, `PLAN.md`, implementation and delivery with the [original planner](CODEX_PLANNER.md#architecture-checkpoint). Only edit the feature’s notes if explicitly assigned while the planner has paused that work. Leave those changes unstaged.

For a separate documentation task, the architect [prepares its own isolated checkout](CODEX.md#task-checkouts), commits verified documentation and follows the [delivery procedure](knowledge%20base/how-to/merge-a-task-branch.md) only with user approval. Report a pending merge separately. An architecture decision alone grants no permission to implement, merge or deploy.
