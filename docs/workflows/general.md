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
- Save the approved plan in `PLAN.md` and commit it

## 4. Execution

Repeat until all batches are complete:

1. Request approval for batches unless their execution was explicitly approved during planning.
2. Implement the approved batches
3. Verify the changes
4. Run the reviewer sub-agent with the absolute checkout path, branch, HEAD commit, approved plan and review scope (batches and changes to inspect).
5. Report findings and propose fixes
6. Apply approved fixes and verify again
7. Update `PLAN.md` and commit the changes

## 5. Completion

- Verify all acceptance criteria
- Summarize changes and remaining concerns
- Propose a fast-forward merge to `master`
- After merging, ask for approval to clean up the branch and worktree

## General rules

- Use checkboxes for batches and steps in `PLAN.md`
- If the plan needs to change, propose adjustments and wait for approval
- If blocked, explain the blocker and propose possible solutions
- When resuming work, inspect `PLAN.md` and the current Git state first
