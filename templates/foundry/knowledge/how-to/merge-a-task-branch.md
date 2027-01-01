# Merge a task branch

## Preparation

- Confirm approved work and required verification are complete
- For long-running tasks, reconcile workflow changes on the default branch
- Move lasting findings into project knowledge and update task plan links
- Commit removal of only the current task plan on the task branch
- If the plan contains unrelated local edits, remove it from Git tracking,
  preserve the working copy and report it before cleanup
- Confirm all intended changes are committed

## Merge

1. Verify repositories, branches, revisions and working tree state.
2. Review outgoing commits and confirm fast-forward eligibility.
3. Obtain explicit merge approval.
4. From the default branch checkout, run `git merge --ff-only <task-branch>`.
5. Verify the resulting Git state.

## Multiple repositories

- Confirm prerequisites across all repositories before merging
- Request approval for all merges and their dependency order together
- Merge in the approved order
- Stop and reassess if a merge or verification fails
- Verify integrated revisions together before cleanup

## Cleanup

- Report merged and pending repositories, commit hashes,
  verification results and remaining work
- Obtain separate approval before removing task branches,
  worktrees and associated symlinks
- Preserve unrelated changes

## Rules

- Stop if the default branch has conflicting changes
- Discuss alternatives if a fast-forward merge is impossible
- Push only with explicit approval
