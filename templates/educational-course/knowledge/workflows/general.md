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

- Create a dedicated branch and worktree unless they already exist. Link each new worktree from `.worktrees/`.
- Create `.plans/` at the worktree root if needed. Save and commit the approved plan as `.plans/<task-slug>.md` using a unique, descriptive name
- Reuse an existing plan only when resuming the same task
- Link the task plan in a progress update when you create it
- Include the plan link and its commit hash in the first execution summary
- Repeat the link in later summaries only when the plan changes. Routine checkbox updates don’t count

## 4. Execution

Repeat until all batches are complete:

1. Request approval for batches unless their execution was explicitly approved during planning.
2. Implement the approved batches
3. Verify the changes against their intended outcome. Check affected learner materials and delivery paths where applicable.
4. Run the [independent review](#independent-review) for each batch.
5. Report findings and propose fixes
6. Apply approved fixes and verify again
7. Update the task plan and commit the changes

## 5. Completion

- For long-running tasks, check the default branch for workflow changes and resolve any differences before proposing a merge
- Verify all acceptance criteria
- Summarize changes and remaining concerns
- Move lasting findings into the appropriate documentation and update any links to the task plan
- Delete only the current task’s `.plans/<task-slug>.md` and commit its removal on the task branch
- Propose a fast-forward merge to the default branch
- After merging, ask for approval to clean up the branch and worktree

## General rules

- Use checkboxes for batches and steps in the task plan
- If the plan needs to change, propose adjustments and wait for approval
- If blocked, explain the blocker and propose possible solutions
- If recovery would be difficult, keep a temporary “Current state” section in the task plan. At useful checkpoints, record only what Git and existing notes cannot show, such as confirmed decisions, pending findings, completed checks and remaining work.
- When resuming work, inspect the matching plan in `.plans/` and the current Git state first

## Independent review

Follow the [course review guide](../how-to/review-course.md) to select and justify the mode, brief independent reviewers and consolidate findings. Apply the [mandatory checkpoints](../how-to/review-course.md#mandatory-checkpoints) at prototype completion and before release. A batch review can also satisfy a checkpoint when it covers the full checkpoint scope with all five perspectives.

Keep the approved plan and internal evidence out of the [initial learner walkthrough](../how-to/review-course.md#learner-walkthrough-exception). Record the reviewed version, perspectives, findings and remaining limitations in the execution summary.
