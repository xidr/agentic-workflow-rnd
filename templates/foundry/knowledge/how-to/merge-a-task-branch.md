# Merge a task branch

## Prerequisites

- All approved work is committed
- Required verification is complete
- The user has explicitly approved the merge

## Steps

1. Verify the repository, branches and working tree state.
2. Review the commits and changes being merged.
3. Use the checkout for the default branch.
4. Perform a fast-forward merge with `git merge --ff-only <task-branch>`.
5. Verify the resulting Git state.

## Cleanup

Ask the user before removing the task branch, its worktree or the associated symlink.

## Rules

- Stop if the default branch has conflicting changes
- If a fast-forward merge is impossible, discuss alternatives
- Preserve unrelated changes
- Push only with explicit approval
