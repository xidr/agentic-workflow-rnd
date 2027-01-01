# General workflow

The Lead coordinates these steps. Sub-agents perform only their assigned work.

## 1. Discovery

- Understand the task, its purpose and constraints
- Inspect relevant code and project knowledge
- Delegate technical investigation to the Architect when needed
- Clarify uncertainties with the user

## 2. Planning

- Define scope, acceptance criteria and dependencies
- Reference existing principles and decisions
- Split work into batches with actionable steps
- Identify opportunities for parallel execution
- Select [verification methods](../how-to/verify-changes.md) for each acceptance criterion
- Present the plan, first batch and applicable live QA decision together for approval

## 3. Preparation

- Create a dedicated branch and worktree unless already available
- Save the approved plan as `.plans/<task-slug>.md` using a unique, descriptive name
- Include planned checks, simulations and the live QA decision
- Commit the plan and link it in a progress update
- Include the plan link and commit hash in the first execution summary
- Repeat the link only after substantive plan changes

## 4. Execution

Repeat for each batch.

### 4.1. Assignment

- Obtain batch approval unless already granted
- Implement directly or delegate to Developers
- Assign independent tasks in parallel when appropriate

### 4.2. Implementation

- Implement approved changes following the [principles](../principles.md)
- Write and run relevant automated tests
- During parallel edits, run checks independent of ongoing changes
- Integrate delegated work and resolve conflicts
- Update affected architecture and project knowledge

### 4.3. Verification

- Follow [Verify changes](../how-to/verify-changes.md)
- Run the Reviewer with the task plan, review scope and base commit
- Include relevant commits, staged, unstaged and untracked changes
- Assign independent QA only for planned simulations or approved live checks
- Run QA and Reviewer in parallel when practical
- Evaluate and report findings

### 4.4. Resolution

- Propose fixes and wait for approval
- Implement approved fixes
- Repeat affected checks until findings are resolved or accepted

### 4.5. Commit

- Update progress in the task plan
- Commit completed work

## 5. Completion

- Verify acceptance criteria and affected architecture documentation
- Summarize changes, verification results and remaining concerns
- Follow [Merge a task branch](../how-to/merge-a-task-branch.md)

## Multi-repository tasks

- Identify repositories, responsibilities, dependencies and integration order
- Keep one task plan in the main repository
- Use the same task slug for branches, worktrees and symlinks
- Record checkout paths, branches and base commits
- Assign ownership by repository and file
- Commit separately and track progress in the shared plan

## General rules

- Use checkboxes and keep the task plan updated
- Reuse a plan only when resuming the same task
- Obtain approval before changing the plan
- Report blockers and propose solutions
- When recovery would be difficult, maintain a temporary “Current state”
  section containing information unavailable from Git or existing notes
- When resuming, inspect the plan or merge report and Git state
  of every affected repository

## Delegation rules

- Use unique agent names across tasks, milestones and batches
- Provide scope, acceptance criteria, permitted files and expected results
- Specify each assigned checkout’s path, branch and HEAD
- Keep sub-agents within assigned checkouts
- Wait for dependencies and review results before integration
- Release sub-agents when their assignments are complete
