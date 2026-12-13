# Architect workflow for Codex

Use this workflow in the user’s architect chat. Start with the [project rules](AGENTS.md#hard-rules) and the [architect guide](knowledge%20base/how-to/architecture/work-as-an-architect.md). A [separate interactive CLI session](CODEX.md#codex-cli) can take a planner’s question or a standalone assignment.

## Establish the assignment

Confirm the question, affected package, scope and expected result. Identify the source checkout, revision and any uncommitted inputs. For a review or question, report findings directly unless the user also requests edits. Before writing notes, identify their destination and checks, verify the [assigned checkout](CODEX.md#task-checkouts) and obtain any [required approvals](AGENTS.md#knowledge-base).

| Assignment | Procedure | Return to the user |
|---|---|---|
| Design a system, module or capability | [Design a new architecture](knowledge%20base/how-to/architecture/design-a-new-architecture.md) | Proposed boundaries, agreed contracts, compatibility obligations and a way to verify each path |
| Explain existing behavior | [Document existing architecture](knowledge%20base/how-to/architecture/document-existing-architecture.md) | A map of entry points, owners, data and evidence at the inspected revision |
| Assess the documentation | [Review architecture documentation](knowledge%20base/how-to/architecture/review-architecture-documentation.md) | Reproducible findings, evidence gaps and coverage |
| Resolve a planner’s question | [Resolve a planner’s architecture question](knowledge%20base/how-to/architecture/resolve-a-planner-architecture-question.md) | A decision the user can take back to the original planner |

## Trace and settle the design

Start at the [architecture task index](knowledge%20base/architecture/_overview.md#task-index). Trace callers through the code and compare their assumptions with existing decisions and the project’s [adopted principles](knowledge%20base/principles/_overview.md). Separate observations about shipped behavior from proposals. Explain material trade-offs and settle open design choices with the user before recording them as approved.

For agreed changes, update the owning notes and indexes using [Write notes](knowledge%20base/how-to/write-notes.md). Preserve earlier reasoning. Follow the selected procedure’s checks, including rendering affected diagrams and tracing a reader’s question back to its evidence. Report changed paths, revision or working-copy state, checks and unresolved issues.

## Return a planner decision

If an existing contract answers the question, cite its exact section. For a new or changed contract, record the agreed decision in the assigned worktree once the user authorizes the edits. Give the user the completed [return message](knowledge%20base/how-to/architecture/resolve-a-planner-architecture-question.md#return-message), including the worktree, branch or revision, callers, migration needs and verification cases. Identify any changes the planner still needs to incorporate.

Leave the feature’s `PLAN.md`, implementation and delivery with the [original planner](CODEX_PLANNER.md#architecture-checkpoint). The user brings the decision back to that chat and requests continuation. Plan and merge approvals remain separate.
