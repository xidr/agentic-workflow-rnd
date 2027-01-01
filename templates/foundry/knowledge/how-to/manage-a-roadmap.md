# Manage a roadmap

## Creating

1. Define the goal and scope.
2. Identify milestones and dependencies.
3. Define completion criteria.
4. Create a record using the [roadmap template](../templates/roadmap.md).
5. Obtain user approval before activating the roadmap.

## Execution

- Select the next milestone with the user
- Create task-specific plans through the selected workflow
- Link relevant features and decisions
- Update progress after completing work

## Major milestone review

Review architecture and code health across affected repositories.

- Oversized files and mixed responsibilities.
- Circular dependencies and unnecessary coupling.
- Duplicated logic and growing utility collections.
- Inconsistent ownership and extension contracts.
- Outdated or duplicated documentation.

Record actionable findings and propose follow-up work.
Avoid unrelated refactoring during the review.

## Completion

- Verify completion criteria
- Record outstanding limitations
- Update the roadmap status

## Rules

- Keep implementation steps in `.plans/<task-slug>.md` when using the General workflow
- Keep long-term goals and deliverables in the roadmap
- Obtain approval before changing the agreed scope or priorities
