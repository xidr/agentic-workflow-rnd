# Merge a task branch

Use this procedure when delivering a task in the template repository. For an upgrade to another repository, use that project’s delivery procedure.

1. **Identify both checkouts.** Run `git worktree list`. Identify the primary checkout on `main` and the task’s assigned checkout and branch. Confirm the assignment against the [worktree rules](../../AGENTS.md#hard-rules). For [Codex Desktop](../../CODEX.md#desktop-worktrees), check the chat attachment.
2. **Inspect the delivery.** In the task checkout, run `git status --short --branch`, `git log --oneline main..HEAD`, and `git diff --stat main...HEAD`. Inspect the actual diff. Account for uncommitted work. Run `git diff --name-status --no-renames main...HEAD -- ':(top,glob)**/PLAN.md'` to find changed plans at any depth. Inspect each result to exclude task-generated plans and preserve existing work.
3. **Verify the candidate.** Confirm that current `main` is an ancestor of the candidate with `git merge-base --is-ancestor main HEAD`. If the branches diverged, reconcile them in the task checkout, preserve both sides’ intended changes, and recheck the result. Record the verified commit with `git rev-parse HEAD`. [Verify a knowledge-base change](verify-a-knowledge-base-change.md)
4. **Fast-forward the primary checkout.** Inspect its branch and local changes with `git status --short --branch`. Once delivery is authorized and the update can preserve local work, run `git merge --ff-only <verified-commit>` on `main`. If it refuses, inspect the new branch tips and revisit step 3.
5. **Confirm delivery.** Compare `git rev-parse HEAD` on `main` with the verified commit. Open the changed entry point there. Keep an active chat’s checkout and [local symlink](../../CODEX.md#desktop-worktrees) in place.

Report the delivered commit, the checks that cover it, and any pending work.

## Release a worktree

Release only a finished, unassigned task checkout. A merge alone never retires a link. From the main checkout, follow these steps.

1. Confirm the real path (`root`) in `git worktree list` and verify the task branch and clean status with `git -C "$root" status --short --branch`.
2. For an external checkout with a [local link](../../CODEX.md#desktop-worktrees), verify the link against `root` before removal. Record its path (`link`) and exact `readlink -- "$link"` value. Stop and report a conflict. Skip link handling for a local checkout or an absent entry.
3. Run `git worktree remove "$root"`. Only after success, use `unlink -- "$link"` on the recorded link if `.worktree` is still a real directory, the entry is still a symlink with the same target and the checkout path is gone. On failure or mismatch, leave the entry alone and report it.
