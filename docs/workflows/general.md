# When just starting with no worktree and plan

1. Create a new worktree is the task doesn't have one yet
2. Write down the settled plan in `PLAN.md` and commit the worktree

# Overall workflow

## There are still batches in the plan

1. Propose amount of batches you suggest to do in the current run
2. Do the approved amount
3. After finishing the approved work, run the reviewer sub-agent [reviewer](../../.codex/agents/reviewer.toml)
4. Report to user the findings and propose fixes
    1. Fix if approved
5. mark corresponding checkboxes in `PLAN.md` and commit
6. Repeat until there are batches left

## All the batches are don

1. When no batches are left, report to the user
2. Propose fast-forward and merge to `master`

