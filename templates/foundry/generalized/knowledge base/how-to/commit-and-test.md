---
title: Checks, branches and commits for the system
created: 2026-10-20
updated: 2026-12-04
verified: 2026-12-04
tags: [system, git, testing]
status: active
source: practice in the repo 2026-10-16..20
---

# Checks, branches and commits for the system

**TL;DR:** Follow [Isolated work and approved deployment](../principles/approved-deployment.md) and [Regression evidence](../principles/regression-evidence.md). Write commit messages as "Area: what changed" with a body that explains why.

## Codex checks

Use these checks for both CLI and visible native agents. Apply every matching row to a mixed batch. A batch limited to Markdown and role settings skips the full suite.

| Change | Evidence for the batch |
| --- | --- |
| Runtime, gameplay rules, tests, packs or shared tooling (including the role launcher) | Run targeted checks for each implementation step, then `npm test` before batch review. Add a test per rule change. Follow the [bug reproduction and Foundry smoke requirements](../principles/regression-evidence.md). |
| Files under `script/`, `test/` or `tools/` | Run `npm run lint`. |
| RT pack sources or builders | Run the applicable [emit, build and check procedure](build-the-rt-packs.md). |
| Markdown | Run `node --test test/no-book-text.test.mjs` and the applicable [write-notes checks](write-notes.md#check-it-worked). |
| Codex role settings | Parse the actual planner, CLI and native TOML files in `.codex/config.toml`, `.codex/roles/` and `.codex/agents/`. Compare each role’s model, effort and effective compaction with the [approved defaults](../decisions/2026-12-04-codex-role-defaults.md). Exercise `tools/run-codex-role.sh` with a temporary `codex` on `PATH` that prints its arguments. Check the forwarded model, effort and CLI compaction limit against the profile. Verify CLI and native roles agree on model and effort, and native roles inherit the planner’s compaction limit. |

Record the tested revision, commands and outcomes at handoff. At rebase, identify the resulting task revision and compare it with the tested revision. Reuse a passing result only when the files it covers, its dependencies and its execution environment are equivalent. Rerun each affected check if an input changed or passing evidence is missing.

After an approved fast-forward, compare live `HEAD` with the verified task revision and confirm the change-specific behavior on live. For role settings, read the deployed profiles and confirm the changed values and effective compaction. Apply the same reuse rule to automated results. Exercise paths that only live can verify with the applicable authorized [Foundry smoke checks](run-live-foundry-checks/run-live-foundry-checks.md). Report the role, observed result and any pending checks.

## Details

- **Checks:** `npm run lint` (ESLint on `script`, `test` and `tools`) and `npm test` (Node's test runner). `npm test` runs `node --test test/*.test.mjs`. **Targeted:** `node --test test/<name>.test.mjs`, optionally with `--test-name-pattern '<regex>'`; run the targeted tests for what a step touched. Codex uses the [batch and reuse rules](#codex-checks) above. Other workflows run the full suite before every commit that changes more than Markdown. On the server's own Node (`/usr/bin/node`, 26.11 on 2026-10-23) `node --test test/` runs the same tests, but a Codex sandbox with Node 24.19 failed on it with `MODULE_NOT_FOUND`, so the explicit pattern stays. A new worktree has no `node_modules`, so lint can't find ESLint: from `.worktrees/<slug>` link the live checkout's with `ln -s ../../node_modules node_modules`. The `.gitignore` pattern `node_modules/` doesn't match a symlink, so leave it out of `git add`. [module-map](../topics/system/module-map.md) lists the folders and the guards for structural changes.
- **Documentation-only:** skip dependency setup and the full suite for Markdown-only changes. Run `node --test test/no-book-text.test.mjs` and the [write-notes checks](write-notes.md#check-it-worked) for affected notes and mirrored instructions.
- **Browser validation:** use the [live Foundry procedure](run-live-foundry-checks/run-live-foundry-checks.md) for checks that need a running Foundry. For authorized browser automation and per-role evidence, follow the [Playwright MCP guide](run-live-foundry-checks/use-playwright-mcp-for-foundry.md).
- **Case-level verification:** if the runner reports only file-level results (seen in a Codex sandbox), to confirm individual cases while keeping each file's Foundry mocks isolated, run each file in its own process: `for e1_suite in test/*.test.mjs; do node --test --test-isolation=none "$e1_suite" || exit; done`. Real Handlebars sub-tab tests use Foundry's installed engine, or a local `handlebars` package; they explicitly skip if neither is available.
- **Tests worth knowing:** `lang-keys` (en/ru parity, every literal key exists), `babele` (files parse, tables cover 1–100), plus unit tests for the pure rule modules (toxic, psy-focus, dos-swap, weapon-types, experience, …).
- **Branches** follow [Isolated work and approved deployment](../principles/approved-deployment.md). The task workflow (plan, steps, finish) is in `CLAUDE.md` for Claude Code, `GEMINI.md` for Gemini, `CODEX.md` for Codex and `GROK.md` for Cursor. Commit `PLAN.md` with each step and delete it before proposing the merge. [Repo and branches](../topics/system/repo-and-branches.md)
- **Messages:** in English; subject `Area: what changed, in plain words`, e.g. `Toxic: Dark Heresy uses the first-edition rule` or `Babele: Russian Hallucinogenic Effects for the world's Dark Heresy Tables`. The body says what and why, names tests added, and ends with the attribution line the session's instructions give.

## Related

- [merge-a-task-branch](merge-a-task-branch.md)
- [deploy-to-live](deploy-to-live.md)
- [localization](../topics/system/localization.md)
