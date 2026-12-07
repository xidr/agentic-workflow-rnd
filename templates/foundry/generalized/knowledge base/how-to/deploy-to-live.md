---
title: Deploy a branch to the live system
created: 2026-10-20
updated: 2026-11-18
verified: 2026-11-18
tags: [system, git, deploy]
status: active
source: done repeatedly 2026-10-16..20
---

# Deploy a branch to the live system

**TL;DR:** The procedure is [merge-a-task-branch](merge-a-task-branch.md); this note is its live-side reference. Only when the user asks. Fast-forward `master` in the live checkout to the work branch. If the branch changes nothing under `packs/`, the world can stay open and players reload. If it touches `packs/`, the world must be closed, and Foundry's rewritten pack files have to be checked and restored first.

## Details

Live checkout: `L=<dataPath>/Data/systems/rogue-trader-x` (branch `master`; see `~/SERVER.md`, or resolve via `node -e 'import("./tools/paths.mjs").then(m => console.log(m.LIVE_PROJECT))'`).

1. **Look first.**
   ```bash
   git -C $L status --short
   git -C $L log --oneline master..<branch>
   git -C $L diff --stat master <branch>
   ```
   **`PLAN.md` must not be on the branch:** `git -C $L ls-tree --name-only <branch> PLAN.md` must print nothing. If it prints `PLAN.md`, stop: the Finish step deletes it before a fast-forward, and Foundry would serve it ([2026-11-11-kb-setup-v4-workflow](../decisions/2026-11-11-kb-setup-v4-workflow.md)).

   Expect changed, deleted or untracked files under `packs/` (Foundry rewrites and compacts LevelDB files while running) and untracked `.claude/` and `.idea/`. Anything else is someone's uncommitted work: stop and ask.
2. **No `packs/` in the diff:**
   ```bash
   git -C $L merge --ff-only refs/heads/<branch>
   ```
   The world can stay open; everyone connected presses F5. **Every GM account must reload**, not just the one you play from: Foundry runs automation (auto-damage, crit cards and injuries, socket requests) on the *active GM*, the connected Gamemaster with the lowest user ID, which may be a second GM tab. In the DH test world `eres-e1-test`, Psihodelix (`8cCq…`) outranks Технонастройщик (`Rhc0…`): on 2026-10-22 a crit wasn't recorded as an injury because Psihodelix's tab still ran the pre-deploy code. The server log's «Vended World data to User […]» lines show who has reloaded since the deploy.

   **A new actor or item type is the exception.** The server reads `template.json` once, caches it on the System package (`_template` in `foundryvtt/dist/packages/system.mjs`), and sends each browser the list of document types (`game.model`). After a deploy that adds a type to `template.json` or `system.json`, F5 still doesn't show it in «Create Actor/Item», and the server would reject a document of that type. Relaunching the world (return to Setup, launch it again) reloads the system and is enough (GM, 2026-10-23); no server restart is needed. The GM does it. First case: the `loot` actor ([lootbox](../topics/system/lootbox.md)), 2026-10-23.
3. **The diff touches `packs/`:** the world must be closed ([foundry-service](../topics/server/foundry-service.md) shows how to check). Then:
   - Compare the live packs with the committed ones, to be sure nobody edited a system compendium in-game (restoring would lose that). Copy both somewhere temporary and diff them:
     ```bash
     T=<scratch dir>; mkdir -p $T/committed
     git -C $L archive HEAD packs | tar -x -C $T/committed
     cp -r $L/packs $T/live
     node $T/compare.mjs $T/committed/packs $T/live   # save script below to $T/compare.mjs, run from repo root
     ```
   - If only Foundry's own rewrites differ: `git -C $L restore packs && git -C $L clean -fq packs`, then `merge --ff-only`. If real documents changed, show the user before going on.
4. **Verify.** With the server running: `curl -s http://localhost:<port>/systems/rogue-trader-x/<path>` (port from `Config/options.json`, default 30000) serves the new file. With it stopped, check the file on disk. To check a pack's documents, copy it first (`cp -r $L/packs/<pack> <scratch>`) and open the copy: opening the live pack with `classic-level` compacts it and rewrites its files like Foundry does (2026-10-23), so `git status` shows them changed; `git -C $L restore packs && git -C $L clean -fq packs` puts them back.
   - **Rebuilt pack:** every build stamps `_stats.createdTime`/`modifiedTime` with the build time, so comparing two builds of the same source reports every document as changed. Diff one document field by field; if only those two fields differ, the content is the same (2026-10-23).
5. **Push:** the user pushes `master` to GitHub (`origin`); never push for them ([repo-and-branches](../topics/system/repo-and-branches.md)).
6. **Clean up the task:** remove the `node_modules` link, the worktree `.worktrees/<slug>` and the branch `task/<slug>` as [merge-a-task-branch](merge-a-task-branch.md) step 6 shows.

## Never switch branches in the live checkout while Foundry runs

A `git checkout` there swaps the tracked pack files (`CURRENT`, `LOG`, manifests, the committed `.ldb`/`.log`) under a running Foundry, which keeps compacting and deleting its own files. Switch back and git restores only the files it tracks: each `CURRENT` names a manifest whose tables are gone, and every pack fails to open ("IO error: …/MANIFEST-…: No such file" or "Corruption: 1 missing files"). A world launched like that has no system compendiums. Test a branch from its worktree, or switch only with the world closed.

First case 2026-11-04: the live checkout went through four commits of `claude/career-advances` and back to `master` (21:35–22:03, see `git reflog`), and all 14 packs broke.

**Recovering** (world closed, nothing written to the originals before step 3):
1. Each pack keeps one `.ldb` from Foundry's last compaction, the newest content. Copy just those: `for p in $L/packs/*/; do mkdir -p $T/live/$(basename $p); cp $p/*.ldb $T/live/$(basename $p)/; done`.
2. Rebuild each copy's manifest with `ClassicLevel.repair(dir)` (from `<foundryvtt>/node_modules/classic-level`, see `~/SERVER.md` or `importFoundryModule` in `tools/paths.mjs`), then run `compare.mjs` against the packs of the commit Foundry last ran (`git archive <commit> packs`).
3. No document differs: `git -C $L restore packs && git -C $L clean -fdq packs` (the `-d` also removes leftovers such as a `lost/` folder from an earlier repair), then deploy as usual. If documents differ, show the user and keep the repaired copy.
4. Copy the packs once more and open the copies to confirm they load.

`compare.mjs` (counts added, removed and changed documents per pack):

```js
import { readdirSync } from "node:fs";
import { join } from "node:path";
import { pathToFileURL } from "node:url";
const { importFoundryModule } = await import(pathToFileURL(join(process.cwd(), "tools/paths.mjs")).href);
const { ClassicLevel } = await importFoundryModule("node_modules/classic-level/index.js");
const [a, b] = process.argv.slice(2);
const load = async dir => { const db = new ClassicLevel(dir, { valueEncoding: "utf8" }); const m = new Map();
  for await (const [k, v] of db.iterator()) m.set(k, v); await db.close(); return m; };
for (const pack of readdirSync(a)) {
  const [x, y] = [await load(`${a}/${pack}`), await load(`${b}/${pack}`)];
  const added = [...y.keys()].filter(k => !x.has(k)), removed = [...x.keys()].filter(k => !y.has(k));
  const changed = [...x.keys()].filter(k => y.has(k) && x.get(k) !== y.get(k));
  console.log(pack, "added", added.length, "removed", removed.length, "changed", changed.length, changed.slice(0, 5));
}
```

## Related

- [merge-a-task-branch](merge-a-task-branch.md)
- [repo-and-branches](../topics/system/repo-and-branches.md)
- [edit-compendium-packs](edit-compendium-packs.md)
- [working-agreements](../reference/working-agreements.md)
