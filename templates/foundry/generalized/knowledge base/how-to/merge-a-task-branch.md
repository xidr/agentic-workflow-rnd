---
title: "Merge a task branch"
updated: 2026-12-15
tags: [procedure, git, deploy, workflow]
status: draft
source: Foundry generalized template, AGENTS.md delivery rules at the installed revision
---

# Merge a task branch

## When to use

Use this after the assigned coordinator has verified the delivery candidate. Read the base branch and deployment details in [project settings](../../AGENTS.md#what-this-is). The user authorizes the merge, controls the service and pushes changes.

## Steps

1. From the task root, use `git worktree list` to locate the base checkout. Verify both roots and branches with `git rev-parse --show-toplevel` and `git status --short --branch`. Identify separately any installed clone or release artifact.
2. In the task checkout, set `base` to the agreed local branch. Run `git merge-base --is-ancestor "$base" HEAD`. If the base has advanced beyond the candidate, reconcile it in the task checkout and preserve both sides of knowledge conflicts. Stop if the base cannot be resolved.
3. Inspect `git diff "$base"...HEAD`. Check `git diff --name-status --no-renames "$base"...HEAD -- ':(top,glob)**/PLAN.md'` for changed plans at any depth. Exclude task-generated plans and preserve existing work.
4. Run the [applicable checks](commit-and-test.md#codex-checks) on the final candidate. Confirm any required reviews cover it. Record `git rev-parse HEAD` as the verified commit.
5. Obtain approval for the base and verified commit. When Foundry serves that checkout, include the live update and complete [deployment preparation](deploy-to-live.md#prepare-the-destination) before merging.
6. In the base checkout, recheck the branch and local changes. Confirm its tip is still the base you checked. If the update can preserve local work, set `verified_commit` to the approved commit ID and run `git merge --ff-only "$verified_commit"`.

## Check it worked

TODO: unverified in this project. Record the checked revision, outcome and remaining gaps.

Compare `git rev-parse HEAD` in the base checkout with the verified commit. For a directly served checkout, continue at [verify the installation](deploy-to-live.md#check-it-worked). For a separate installation, [deploy](deploy-to-live.md) only with its own approval. Report merge, installation and live results separately.

Leave the push to the user. Keep the worktree and its local link while the chat still uses them.

### Release a worktree

Release only this task’s merged branch and clean worktree after the chat has moved away. A merge alone never retires a link. From the main checkout, follow these steps.

1. Confirm the real task path (`root`) in `git worktree list`. Verify the branch and check for local work with `git -C "$root" status --short --branch --ignored --untracked-files=normal`. Inspect ignored entries (`!!`), including directory contents, for local settings or evidence. Release only when the checkout is clean and all ignored content is disposable. Stop if anything needs preservation or its purpose is unclear.
2. For an external checkout with a [local link](../../CODEX.md#link-an-external-worktree), verify the parent directory and the link against `root` before release. Record its path (`link`) and exact `readlink -- "$link"` value. Stop and report any conflict. Skip link handling for a local checkout or an absent entry.
3. Follow the host’s release procedure or use `git worktree remove "$root"` for a Git-managed checkout. Only after successful removal, use `unlink -- "$link"` on the recorded link if `.worktree` is still a real directory, the entry is still a symlink with the same target and the checkout path is gone. On failure or mismatch, leave the entry alone and report it.

## If it goes wrong

- Stop on a wrong branch, a changed base, overlapping edits, a failed fast-forward or an unexpected revision.
- If an update was attempted in a served checkout, first inspect the installed revision and affected files. Follow [deployment recovery](deploy-to-live.md#if-it-goes-wrong) for partial or uncertain results. Report the actual state before any retry.
- Once the destination is accounted for, check both branch tips and resolve conflicts in the task checkout. Repeat affected checks and obtain approval for a changed candidate.
