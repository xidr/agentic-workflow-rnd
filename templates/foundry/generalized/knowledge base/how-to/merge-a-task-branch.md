---
title: "Merge a task branch"
updated: 2026-12-17
tags: [procedure, git, deploy, workflow]
status: draft
source: Foundry generalized template, AGENTS.md delivery rules at the installed revision
---

# Merge a task branch

## When to use

Use this for candidate preparation and approval, including an initiative branch, an installation without a merge or a [conditional pilot](commit-and-test.md#when-the-required-build-is-unavailable). Identify the base, destination and deployment method in [project settings](../../AGENTS.md#what-this-is). At intake establish which history the intended recipients already have.

## Steps

1. **Reconcile the base.** From the task root, locate the base checkout with `git worktree list`. Verify roots, branches and changes with `git rev-parse --show-toplevel` and `git --no-optional-locks status --short --branch --ignored --untracked-files=all`. In the task checkout set `base` to the agreed local branch and record its full tip. Require `git merge-base --is-ancestor "$base" HEAD`. Resolve movement in the task checkout and [reconcile records](manage-a-roadmap.md#reconcile-work-across-branches) even after a clean merge.
2. **Transfer open work.** If a temporary plan exists, [transfer its obligations and retire it](manage-a-roadmap.md#retire-a-plan-without-losing-work). Verify the surviving report without the plan. Inspect `git diff "$base"...HEAD` and `git diff --name-status --no-renames "$base"...HEAD -- ':(top,glob)**/PLAN.md'`. Check actual candidate and release contents at every depth for task-generated plans. Preserve unrelated work.
3. **Freeze the candidate.** [Check distribution](#check-history-before-distribution). Confirm [applicable checks](commit-and-test.md#codex-checks) and review coverage on the final candidate. Only [conditional pilot cases](commit-and-test.md#when-the-required-build-is-unavailable) may remain pending for that exposure. [Reassess previous results](commit-and-test.md#reuse-a-result). Pin `git rev-parse HEAD` and any release's source revision and immutable artifact identity. Use a digest for reusable identifiers.
4. **[Approve each operation](#approve-each-operation).** For workflow changes apply the [switch controls](deploy-to-live.md#switch-coordination-workflows) before changing any policy branch or installation. For a directly served checkout include the live update and finish [destination preparation](deploy-to-live.md#prepare-the-destination) before merging. For installation without a merge continue at [destination preparation](deploy-to-live.md#prepare-the-destination) and skip step 5.
5. **Merge only when authorized.** In the base checkout set `verified_commit` to the approved full commit ID. [Revalidate the operation](#approve-each-operation), including the exact approved base tip and ancestry. Run `git merge --ff-only --no-overwrite-ignore "$verified_commit"`.

### Check history before distribution

At freeze and whenever the destination or audience changes, examine the tree, release and every newly reachable commit, including merged side branches and deleted plans. A private checkout path can survive deletion. If it occurs only in history already available to the same recipients, report it privately and preserve restrictions. That alone need not block an unrelated clean change for them.

Hold delivery for private material in delivered files, new disclosure in history or uncertain recipients. Preserve originals and evidence under existing controls. Obtain authorization before preparing any sanitized successor. Map old commits to replacements and repeat affected checks, review and approval. Never rewrite history or discard paused work automatically.

### Approve each operation

Recommend a specific operation. Name the project and package, base and tip, frozen candidate, destination and current installed state where applicable. Include the artifact identity, pending cases, exposure, operator prerequisites and recovery. Obtain explicit user approval for each merge and installation at the named base tip, exact candidate and destination. Group known operations while distinguishing their grants, including [live cases](run-live-foundry-checks/run-live-foundry-checks.md#steps), migration and wider access. A directly served merge installs once. A separate clone or release needs its own installation approval.

Before any fast-forward, set `verified_commit` to the full approved commit ID. Compare the destination's `git --no-optional-locks status --short --branch --ignored --untracked-files=all` with `git diff --name-only --no-renames HEAD "$verified_commit"`. Include ignored and untracked files, local edits and file or directory collisions. Protect local settings and outputs. Resolve overlaps before proceeding. Require the same protection from other installation methods.

Immediately before **each effect**, [refresh and record intent](refresh-and-recover.md#before-a-consequential-action). Confirm exclusive use through verification and an authorized surviving [report](deploy-to-live.md#record-the-outcome). Recheck current grants, outstanding attempts, evidence, operator conditions, actual roots, branches, ancestry, destination contents and local edits. Stop if existing work or the target cannot be protected. Reconcile any movement. Renew approval for a changed base, candidate, artifact or destination. Reuse an existing explicit grant only within its verified limits.

## Check it worked

TODO: unverified in this project. Record the checked revision, outcome and remaining gaps.

Record the actual destination branch and compare `git rev-parse HEAD` there with the verified commit in the [surviving report](deploy-to-live.md#record-the-outcome). For a directly served checkout, continue at [verify the installation](deploy-to-live.md#check-it-worked). For a separate installation, [deploy](deploy-to-live.md) only with its own approval. Report merge, installation and live results separately.

Leave the push to the user. Keep the worktree and its local link while the chat still uses them.

### Release a worktree

Confirm the surviving record remains accessible and [check each operation](refresh-and-recover.md#before-a-consequential-action). Release only this task’s merged branch and clean worktree after the chat has moved away. A merge alone never retires a link. From the main checkout, follow these steps.

1. Confirm the real task path (`root`) in `git worktree list`. Verify the branch and check for local work with `git -C "$root" status --short --branch --ignored --untracked-files=normal`. Inspect ignored entries (`!!`), including directory contents, for local settings or evidence. Release only when the checkout is clean and all ignored content is disposable. Stop if anything needs preservation or its purpose is unclear.
2. For an external checkout with a [local link](../../CODEX.md#link-an-external-worktree), verify the parent directory and the link against `root` before release. Record its path (`link`) and exact `readlink -- "$link"` value. Stop and report any conflict. Skip link handling for a local checkout or an absent entry.
3. Follow the host’s release procedure or use `git worktree remove "$root"` for a Git-managed checkout. Only after successful removal, use `unlink -- "$link"` on the recorded link if `.worktree` is still a real directory, the entry is still a symlink with the same target and the checkout path is gone. On failure or mismatch, leave the entry alone and report it.

## If it goes wrong

- Stop on a wrong branch, a changed base, overlapping edits, a failed fast-forward or an unexpected revision.
- For a lost reply [reconcile the original attempt](refresh-and-recover.md#if-it-goes-wrong) against the destination history and files. A served merge may already have installed the build. Follow [deployment recovery](deploy-to-live.md#if-it-goes-wrong) for partial or uncertain results. Report the actual state before any retry.
- Once the destination is accounted for, check both branch tips and resolve conflicts in the task checkout. Repeat affected checks and obtain approval for a changed candidate.
