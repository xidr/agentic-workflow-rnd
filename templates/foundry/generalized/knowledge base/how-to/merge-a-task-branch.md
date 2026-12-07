---
title: Merge a task branch
created: 2026-11-18
updated: 2026-12-04
tags: [git, deploy, process]
status: active
source: KB setup v11 (2026-11-18), with the live-side steps from deploy-to-live (done repeatedly since 2026-10-16)
---

# Merge a task branch

TODO: unverified as a whole until its first use, the `task/kb-v11` merge; set `verified:` after that merge succeeds.

**TL;DR:** Only after the user approves. Rebase the task branch onto `master`, check that `PLAN.md` is gone, deal with Foundry's own pack rewrites in the live checkout, fast-forward `master` to `refs/heads/task/<slug>`, run the checks there, tell the user what to reload, and remove the worktree and the branch. The user pushes.

## When to use

Only when the user has approved the merge. The live checkout is what Foundry serves, so a merge there goes live at once: players get the new files on their next reload.

Below, `L` is the live checkout (`<dataPath>/Data/systems/rogue-trader-x`, see `~/SERVER.md`) and `W` the task worktree (`$L/.worktrees/<slug>`).

## Steps

1. **Rebase and verify the resulting revision.**
   ```bash
   git -C "$W" rebase master
   ```
   Codex follows the [evidence reuse rule](commit-and-test.md#codex-checks). Other workflows run `npm test` in the worktree, or `node --test test/no-book-text.test.mjs` for a Markdown-only branch.
   For conflicts in `knowledge base/`, keep both sides' entries and restore the alphabetical order. Then check that `PLAN.md` is gone; this prints nothing:
   ```bash
   git -C $L ls-tree --name-only task/<slug> PLAN.md
   ```
   If it prints `PLAN.md`, stop: the finish deletes it, and Foundry would serve it.
2. **Look at the live checkout.**
   ```bash
   git -C $L status --short
   git -C $L diff --stat master task/<slug>
   ```
   Changed, deleted or untracked files under `packs/` are expected (Foundry rewrites and compacts its LevelDB files while it runs), and so are untracked `.idea/` and other `.claude/` content. Anything else is someone's uncommitted work: stop and ask. If the branch touches `packs/`, the world must be closed; compare the live packs with the committed ones and restore them first, as [deploy-to-live](deploy-to-live.md) step 3 shows.
3. **Fast-forward.**
   ```bash
   git -C $L merge --ff-only refs/heads/task/<slug>
   ```
   The `refs/heads/` prefix matters: a tag of the same name would otherwise win.
4. **Check the live checkout.** For Codex, compare live `HEAD` with the verified task revision and follow the [change-specific live checks](commit-and-test.md#codex-checks). For other workflows, run `npm test && npm run lint` in the live checkout. These commands are safe with the world open.
5. **Tell the user what to reload** ([deploy-to-live](deploy-to-live.md) step 2): every connected client presses F5, every GM account included; a new actor or item type needs the world relaunched.
6. **Remove the worktree and the branch.**
   ```bash
   rm -f $W/node_modules   # the symlink, if the task had one
   git -C $L worktree remove .worktrees/<slug>
   git -C $L branch -d task/<slug>
   ```
   `-d` refuses an unmerged branch; then stop and ask.
7. **The user pushes** `master` to GitHub (`origin`). Never push for them.

## Check it worked

Confirm the branch’s commits appear on live `master` with `git -C "$L" log --oneline -3`. For Codex, report the verified revision and the outcome of the applicable live checks from step 4. Other workflows require a passing live suite and lint. For a served file, check the deployed version with `curl -s http://localhost:<port>/systems/rogue-trader-x/<changed file>` when the server is running ([deploy-to-live](deploy-to-live.md) step 4). After cleanup, `git -C "$L" worktree list` no longer lists the slug.

## If it goes wrong

- `--ff-only` refuses: `master` moved. Go back to step 1 and rebase again.
- The packs fail to open after a branch switch in the live checkout: recovery is in [deploy-to-live](deploy-to-live.md).
- `worktree remove` refuses because of untracked files: look at them first; the `node_modules` link is the usual one.

## Related

- [deploy-to-live](deploy-to-live.md)
- [repo-and-branches](../topics/system/repo-and-branches.md)
- [commit-and-test](commit-and-test.md)
