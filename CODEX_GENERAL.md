# General workflow for Codex

## Understand the request

Use the [knowledge index](knowledge/INDEX.md) to find the relevant guidance. Check the source and identify its revision when available.

For a question or investigation, answer with what you found, where you checked and any uncertainty. Stop here unless the user also asked for a change. For inquiries and planning alone, create no file unless requested. A request to save a proposal gives no permission to implement it.

## Plan and implement a change

For a small, single-batch change the plan can stay in chat. For substantial work in multiple batches, [save the implementation plan](#save-the-implementation-plan) at the start of authorized work.

1. **Agree on the outcome.** Follow the [planning and worktree rules](AGENTS.md#hard-rules). Name the destination and the checks that will demonstrate success. Check [delegation approval](CODEX.md#delegation-approval) for planned assignments and reviews of corrections. When design choices arise, [discuss the trade-offs directly with the user](knowledge/decisions/2026-12-13-maintainer-planner.md) and include the agreed choice in the plan.
2. **Prepare the checkout.** Confirm the [assigned checkout](CODEX.md#check-a-task-checkout) and starting revision. [Check the plan path](CODEX.md#check-the-task-plan-path) before examining local changes. Repeat after any change or interruption. For work in a receiving project, follow its own instructions for changes and commits and preserve its local decisions in its own knowledge base.
3. **Save the plan when required.** Complete the [initial plan commit and review](#save-the-implementation-plan) before the first implementation edit or builder assignment.
4. **Implement a verifiable batch.** Keep related changes together. [Record significant maintainer decisions](knowledge/how-to/write-knowledge-notes.md#record-a-maintainer-decision) alongside the affected instructions. For larger tasks, split the work where each result can be checked independently. Implement the batch or [assign a builder](#delegated-work).
5. **Verify and commit.** Follow the [verification guide](knowledge/how-to/verify-a-knowledge-base-change.md) from the reader’s entry point. Check working inputs, inspect the diff and commit the verified batch. Confirm what the commit actually contains. Repeat affected checks at that pin before review, including [committed assembly](knowledge/how-to/verify-a-knowledge-base-change.md#verify-the-assembled-commit) for a template, producer or consumer change. Record the tested commit.
6. **Review each committed batch.** Use the [tier criteria](#choose-a-tier) to select a reviewer [independently of the builder tier and diff size](knowledge/decisions/2026-12-11-independent-builder-and-reviewer-tiers.md). Send the [review assignment](#delegated-work). Resolve findings against the request and evidence. Verify and review any corrective batch before delivery.

### Save the implementation plan

For substantial, multi-batch implementation in this repository, the planner must write and commit `PLAN.md` at the root of the assigned isolated worktree **before implementation edits or builder dispatch**. If a single batch grows into several, pause the expansion. Preserve partial work, resolve any scope change with the user and complete this step before continuing. [Why the plan comes first](knowledge/decisions/2026-12-18-maintainer-plans.md)

1. **Reconcile existing work.** [Recover the task](CODEX.md#continuing-in-another-session). [Check ownership and the path](CODEX.md#check-the-task-plan-path) before opening or changing a plan. Preserve local changes. Reuse an existing verified plan and review when they still cover the task.
2. **Make progress recoverable.** Record the outcome, boundaries, agreed decisions, dependencies, acceptance checks and findings. Give every batch and actionable step a checkbox (`- [ ]`). Keep exactly one **Resume here** section with the current state, branch, starting revision, latest tested work, open reviews or blockers and next authorized action. Use code formatting for future paths until they exist. Keep private evidence outside Git and refer to it safely.
3. **Check the initial plan.** Check the plan against the request. Stage it and [verify the exact snapshot](knowledge/how-to/verify-a-knowledge-base-change.md#check-maintainer-knowledge). If any other path is staged, run that check on a disposable copy of the expected parent with just the identical plan staged. A mixed index can hide a missing destination even when the check passes. Confirm the parent and the working and staged plan match the checked inputs, including the file mode.
4. **Commit and review.** Commit only the plan (`git commit --only -m "Record the implementation plan" -- PLAN.md`), preserving other staged and unstaged work. Compare the actual parent and committed tree with the checked snapshot. Confirm the plan-only diff and preserved edits. Verify that pin and obtain [independent review](#delegated-work) like any other batch. Resolve findings through verified, independently reviewed corrections before proceeding.
5. **Keep it current.** The planner checks off each completed step (`- [x]`), including delegated work. Reopen affected steps on a finding or changed input. Close a batch only after implementation, verification, commit, independent review and resolution of findings. Record tested revisions and [results](knowledge/how-to/verify-a-knowledge-base-change.md#record-the-result). Save material updates durably at safe transitions, with the next verified batch or as a separate checkpoint before a handoff or planned pause. A standalone progress commit also needs fresh review.

Respect the [review pause](CODEX.md#review-pause) even for progress. When a checkpoint cannot safely be committed, preserve pending information in the [authorized handoff](CODEX.md#continuing-in-another-session) and reconcile it when writes resume. Record the latest checkpoint review in that handoff and carry it into the next substantive update. No extra commit is needed just to record its own review. Follow [plan retirement](knowledge/how-to/merge-a-task-branch.md#retire-a-task-plan) before delivery.

## Delegated work

The planner [chooses a tier](#choose-a-tier), [checks the assignment](CODEX.md#check-a-native-assignment) and starts a [fresh native subagent](CODEX.md#roles-and-execution). Supply the delegate's actual absolute checkout path, branch, expected HEAD, request, scope, result and checks. For readers, [verify the trusted review checkout and evidence separately](CODEX.md#trusted-review). Each delegate verifies and reports the root, branch and revision. Stop on a mismatch. Only the planner may assign further work, commit or deliver.

- **Builder** — Work only on the assigned paths. Raise unresolved questions before editing. Return the changed paths, verification results and remaining gaps. The planner inspects the changes and commits the verified batch.
- **Reviewer** — Use a new reader who did not prepare the work. For a batch, supply the revision immediately before it, the tested commit, risks, affected readers and check results. For a proposal, supply the question, proposal and evidence instead of a commit range. Review read-only against the request and [accepted principles](knowledge/principles.md). Report actionable findings with paths and anything left unchecked.

Keep the [review pause](CODEX.md#review-pause) through the last reader and final comparison. Verify and independently review every corrective batch against its own parent and the original finding.

### Choose a tier

| Tier | Choose a builder for | Choose a reviewer when |
|---|---|---|
| Routine | A local edit with a clear precedent | A direct check covers a local change. |
| Standard | Coordinated edits across notes or templates | Several entry points or installed files must agree. |
| Difficult | Design, migration or compatibility work | A change could break shared workflows, permissions or existing installations. |

## Deliver and report

Once delivery is authorized, follow [Merge a task branch](knowledge/how-to/merge-a-task-branch.md) for this repository or the receiving project’s delivery procedure for an upgrade. Distinguish the checks on the tested commit from what you confirmed at the destination. If delivery is pending, report the verified branch and commit.
