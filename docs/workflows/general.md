# General workflow

## 1. Discovery

- Understand the task and its purpose
- Inspect relevant code and documentation
- Clarify uncertainties with the user

## 2. Planning

- Define scope and acceptance criteria
- Split the work into batches with actionable steps
- Present the complete plan and proposed first batch together for approval.

## 3. Preparation

- Create a dedicated branch and worktree unless they already exist
- Create `.plans/` at the worktree root if needed. Save and commit the approved plan as `.plans/<task-slug>.md` using a unique, descriptive name
- Reuse an existing plan only when resuming the same task
- Link the task plan in a progress update when you create it
- Include the plan link and its commit hash in the first execution summary
- Repeat the link in later summaries only when the plan changes. Routine checkbox updates don’t count

## 4. Execution

Repeat until all batches are complete:

1. Request approval for batches unless their execution was explicitly approved during planning.
2. Implement the approved batches
3. Verify the changes
4. Run the reviewer sub-agent with the absolute checkout path, branch, HEAD commit, approved plan and review scope (batches and changes to inspect).
5. Report findings and propose fixes
6. Apply approved fixes and verify again
7. Update the task plan and commit the changes

## 5. Completion

- For long-running tasks, check the default branch for workflow changes and resolve any differences before proposing a merge
- Verify all acceptance criteria
- Summarize changes and remaining concerns
- Move lasting findings into the appropriate documentation and update any links to the task plan
- Delete only the current task’s `.plans/<task-slug>.md` and commit its removal on the task branch
- Propose a fast-forward merge to `master`
- After merging, ask for approval to clean up the branch and worktree

## General rules

- Use checkboxes for batches and steps in the task plan
- If the plan needs to change, propose adjustments and wait for approval
- If blocked, explain the blocker and propose possible solutions
- If recovery would be difficult, keep a temporary “Current state” section in the task plan. At useful checkpoints, record only what Git and existing notes cannot show, such as confirmed decisions, pending findings, completed checks and remaining work.
- When resuming work, inspect the matching plan in `.plans/` and the current Git state first
