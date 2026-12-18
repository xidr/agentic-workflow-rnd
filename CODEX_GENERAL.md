# General workflow for Codex

## Understand the request

Use the [knowledge index](knowledge/INDEX.md) to find the relevant guidance. Check the source and identify its revision when available.

For a question or investigation, answer with what you found, where you checked and any uncertainty. Stop here unless the user also asked for a change.

## Plan and implement a change

Plans can stay in chat. When using `PLAN.md`, give each batch and each actionable step a Markdown checkbox (`- [ ]`). The planner checks off each step (`- [x]`) as it finishes, including delegated work. The planner marks a batch complete only after implementation, verification, commit and independent review, with all findings resolved.

1. **Agree on the outcome.** Follow the [planning and worktree rules](AGENTS.md#hard-rules). Name the destination and the checks that will demonstrate success. Check [delegation approval](CODEX.md#delegation-approval) for planned assignments and reviews of corrections. When design choices arise, [discuss the trade-offs directly with the user](knowledge/decisions/2026-12-13-maintainer-planner.md) and include the agreed choice in the plan.
2. **Prepare the checkout.** Confirm the [assigned checkout](CODEX.md#check-a-task-checkout), starting revision and local changes. Repeat after any change or interruption. For work in a receiving project, follow its own instructions for changes and commits and preserve its local decisions in its own knowledge base.
3. **Implement a verifiable batch.** Keep related changes together. [Record significant maintainer decisions](knowledge/how-to/write-knowledge-notes.md#record-a-maintainer-decision) alongside the affected instructions. For larger tasks, split the work where each result can be checked independently. Implement the batch or [assign a builder](#delegated-work).
4. **Verify and commit.** Follow the [verification guide](knowledge/how-to/verify-a-knowledge-base-change.md) from the reader’s entry point. Check working inputs, inspect the diff and commit the verified batch. Confirm what the commit actually contains. Repeat affected checks at that pin before review, including [committed assembly](knowledge/how-to/verify-a-knowledge-base-change.md#verify-the-assembled-commit) for a template, producer or consumer change. Record the tested commit.
5. **Review each committed batch.** Use the [tier criteria](#choose-a-tier) to select a reviewer [independently of the builder tier and diff size](knowledge/decisions/2026-12-11-independent-builder-and-reviewer-tiers.md). Send the [review assignment](#delegated-work). Resolve findings against the request and evidence. Verify and review any corrective batch before delivery.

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
