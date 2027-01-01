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

## Multiple repositories

- Confirm every repository meets the merge prerequisites.
- Verify working trees, intended revisions and fast-forward eligibility.
- Merge in the approved dependency order.
- Stop and reassess if a merge or verification fails.
- Verify integrated revisions together before cleanup.
- Report merged and pending repositories, commit hashes, verification results and remaining work in the final response.

## Cleanup

Ask the user before removing the task branch, its worktree or the associated symlink.

## Rules

- Stop if the default branch has conflicting changes
- If a fast-forward merge is impossible, discuss alternatives
- Preserve unrelated changes
- Push only with explicit approval
