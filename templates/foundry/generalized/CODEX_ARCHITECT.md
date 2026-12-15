# Architect workflow for Codex

Use this workflow when the user assigns this chat to architecture. Take a standalone request or the [planner’s prompt](knowledge%20base/how-to/architecture/run-the-architect.md#architect-prompt) from the user. Read the [project rules](AGENTS.md#hard-rules) and [architect guide](knowledge%20base/how-to/architecture/work-as-an-architect.md#choose-the-assignment).

## Establish the assignment

Confirm the question, scope and expected result. Identify the source checkout, exact revision and any uncommitted inputs. Start at the [architecture task index](knowledge%20base/architecture/_overview.md#task-index). Check the affected callers, active principles, evidence and existing decisions. For questions and assessments, report findings directly unless edits are requested.

The architect owns the analysis, recommendations, shared architecture indexes and verification. The user settles design choices. When proposing a design, apply the [design review triggers](knowledge%20base/how-to/architecture/review-architecture-design.md#when-to-use) before recommending adoption. Present findings and material trade-offs. Recheck revised proposals against the affected callers before recording agreement.

## Delegate architecture work

Check [delegation approval](CODEX.md#delegation-approval) even when a feature plan does not yet exist. Use [native subagents](CODEX.md#native-subagents) for delegated work. Investigate directly or use a read-only reviewer for an evidence check. Apply the [review safeguards](CODEX.md#review-safeguards) for every review and evidence check. For substantial documentation changes, have a fresh reader independently test the changed routes and claims. A reader who helped draft a proposal or note cannot provide its independent review.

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

1. **Choose the review checkout.** Reuse the assigned linked worktree with the project’s adopted native profiles. For a planner question before the feature checkout exists, follow [task checkouts](CODEX.md#task-checkouts) to assign a separate linked checkout with those profiles. Use it for review only and return agreed wording through the handoff. Keep the evidence revision separate when tracing older code. Resolve missing profiles, source revisions or local inputs before delegating.
2. **Send a bounded brief.** Follow [delegated work](CODEX.md#delegated-work). Include the coordinator, assignment, checkout, branch, expected HEAD, source revision, relevant callers and checks. For design, include the proposal, constraints, alternatives and unresolved choices. For documentation review, supply the reader’s question, entry point and reviewed revision or exact working changes. If a required independent review is unavailable, identify the missing check and keep the affected decision open.
3. **Coordinate edits.** Only for requested changes, confirm the destination, scoped paths and checks and obtain [required approvals](AGENTS.md#knowledge-base). Draft directly or assign fresh native builders disjoint note and diagram paths. Give each the agreed contract, sources and expected output. Inspect the drafts and their checks. Register new pages and update shared indexes yourself before running the full knowledge check. Keep user edits intact.
4. **Verify.** For edits, run the [knowledge checks](knowledge%20base/how-to/write-notes.md#check-it-worked) after registration and [check the changes](knowledge%20base/how-to/commit-and-test.md#codex-checks). Render changed diagrams. Resolve findings and repeat affected checks and independent review after corrections. Report the source and documentation revisions, changes, evidence and remaining gaps.

## Return a planner decision

Follow [Resolve a planner’s question](knowledge%20base/how-to/architecture/resolve-a-planner-architecture-question.md). Give the user the completed [return message](knowledge%20base/how-to/architecture/resolve-a-planner-architecture-question.md#return-message) to take back to the original chat. Distinguish recorded decisions from pending edits. Leave all feature Git writes, `PLAN.md`, implementation and delivery with the [original planner](CODEX_PLANNER.md#architecture-checkpoint). Only edit the feature’s notes if explicitly assigned while the planner has paused that work. Leave those changes unstaged.

For a separate documentation task, the architect [prepares its own isolated checkout](CODEX.md#task-checkouts), commits verified documentation and follows the [delivery procedure](knowledge%20base/how-to/merge-a-task-branch.md) only with user approval. Report a pending merge separately. An architecture decision alone grants no permission to implement, merge or deploy.
