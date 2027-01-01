# Fasty workflow

Use Fasty for one repository at a time.
Use [General](general.md) for coordinated changes across repositories.

## 1. Discovery

- Understand the task and inspect relevant code and project knowledge
- Clarify uncertainties with the user

## 2. Planning

- Present a short, actionable plan and request execution approval in the same message.

## 3. Execution

- Implement the approved changes directly on the default branch
- Follow the [code organization principles](../principles.md#code-organization).
- Avoid expanding oversized files or introducing unrelated responsibilities.
- Report broader refactoring opportunities separately.
- Update architecture documentation when responsibilities, dependencies, entry points or behavior change.
- As Lead, verify changes directly using [Verify changes](../how-to/verify-changes.md)
- Update relevant project knowledge within the approved scope
- Summarize changes, verification results and remaining concerns

## General rules

- The Lead performs all work directly without invoking sub-agents
- No dedicated branch or worktree
- No task plan file required
- Commit only when explicitly requested
- If the scope grows significantly, propose switching to the General workflow
- If the plan needs to change, propose adjustments and wait for approval
