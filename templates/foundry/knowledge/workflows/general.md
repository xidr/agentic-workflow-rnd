# General workflow

The Lead coordinates these steps. Sub-agents perform only their assigned tasks.

## 1. Discovery

- Understand the task, its purpose and constraints
- Inspect relevant code and project knowledge
- Delegate technical investigation to the Architect when needed
- Clarify uncertainties with the user

## 2. Planning

- Define scope and acceptance criteria
- Reference existing principles and decisions instead of repeating them
- Split the work into batches with actionable steps
- Identify dependencies and opportunities for parallel execution
- Select [verification methods](../how-to/verify-changes.md) for each acceptance criterion
- Identify checks that require server-side changes and agree when the intended revision will be available in a disposable test world
- When live QA would add coverage, explain what it would verify and ask for approval alongside the plan
- Ask once per task unless the scope changes significantly
- Present the complete plan, proposed first batch and applicable live QA decision together for approval.

## 3. Preparation

- Create a dedicated branch and worktree unless they already exist
- Create `.plans/` at the worktree root if needed. Save the approved plan as `.plans/<task-slug>.md` using a unique, descriptive name such as `.plans/combat-migration.md`
- Reuse an existing plan only when resuming the same task
- Record the checks, planned simulations and live QA decision (or mark live QA as inapplicable), then commit the task plan
- Link the task plan in a progress update when you create it
- Include the plan link and its commit hash in the first execution summary
- Repeat the link in later summaries only when the plan changes. Routine checkbox updates don’t count

## 4. Execution

Repeat until all batches are complete:

### 4.1. Assignment

- Request approval for batches unless their execution was explicitly approved during planning.
- Decide whether to implement directly or delegate to Developers
- Assign independent tasks in parallel when appropriate

### 4.2. Implementation

- Implement the approved changes
- Follow the [code organization principles](../principles.md#code-organization).
- Assess extraction opportunities when changing oversized files or files with mixed responsibilities.
- Prefer incremental refactoring within the approved scope.
- Separate structural and behavioral changes where practical.
- Preserve existing behavior during refactoring and verify it.
- Propose broader refactoring separately.
- Update affected architecture documentation.
- Write and run relevant automated tests
- During parallel edits, run focused checks that are independent of ongoing changes
- Integrate delegated work and resolve conflicts
- Update relevant project knowledge within the approved scope

### 4.3. Verification

- Run the final test suite after all contributors finish editing and their changes are integrated
- Verify the implementation against acceptance criteria
- Run the Reviewer with the task plan path, review scope and base commit. Include relevant commits, staged and unstaged changes, and untracked files in the review
- Assign independent QA only for planned gameplay simulations or approved live checks. Otherwise skip the QA agent
- Perform approved live QA before merging whenever possible.
- Follow [Test in Foundry](../how-to/test-in-foundry.md) and report unsupported checks as blocked.
- When assigned, run QA in parallel with the Reviewer when practical
- Evaluate findings and report them to the user

### 4.4. Resolution

- Propose fixes and wait for approval
- Implement approved fixes
- Repeat affected verification steps until findings are resolved or accepted

### 4.5. Commit

- Update progress in the task plan
- Commit completed work

## 5. Completion

- For long-running tasks, check the default branch for workflow changes and resolve any differences before proposing a merge
- Verify all acceptance criteria
- Verify architecture documentation across affected repositories.
- Summarize changes, verification results and remaining concerns
- Identify unverified criteria and explain skipped or blocked checks
- Move lasting findings into the appropriate documentation and update any links to the task plan
- Commit removal of only the current task plan on the task branch before merging.
- If the plan contains unrelated local edits, remove it from Git tracking, preserve the working copy and report it before worktree cleanup.
- Propose a fast-forward merge to the default branch
- After merging, ask for approval to clean up the branch and worktree

## Multi-repository tasks

- **Planning** — Identify repositories, responsibilities, dependencies, integration order and shared verification requirements.
- **Preparation** — Keep one task plan in the main repository. Use the same task slug for branches, worktrees and symlinks. Record checkout paths, branches and base commits.
- **Execution** — Assign ownership by repository and file. Commit separately and track progress in the shared plan.
- **Verification** — Check each repository independently and review changes together. Test relevant package combinations through automated tests, simulations or approved live QA.
- **Integration** — Request approval for all merges and their order together. Verify integration before requesting cleanup approval.

## General rules

- Use checkboxes for batches and steps in the task plan
- Keep the task plan updated throughout the task
- If the plan needs to change, propose adjustments and wait for approval
- If blocked, explain the blocker and propose possible solutions
- If recovery would be difficult, keep a temporary “Current state” section in the task plan. At useful checkpoints, record only what Git and existing notes cannot show, such as confirmed decisions, pending findings, completed checks and remaining work.
- When resuming, inspect the task plan or merge report and the Git state of every affected repository.

## Delegation rules

- Provide the task scope, acceptance criteria and each assigned repository’s checkout path, branch and HEAD.
- Specify permitted files and expected results
- Ensure sub-agents work only within assigned checkouts.
- Wait for dependent tasks to finish before proceeding
- Review delegated results before integration
- Release sub-agents when their assignments are complete
