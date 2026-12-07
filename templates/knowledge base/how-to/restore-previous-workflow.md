---
title: Restore the previous (single-model) workflow
created: 2026-11-11
updated: 2026-11-18
verified: 2026-11-11
tags: [knowledge-base, process, models]
status: outdated
source: chat 2026-11-11, when the Opus-plan / Sonnet-build / Opus-review trial began
---

# Restore the previous (single-model) workflow

> **Outdated (2026-11-18):** the v10 trial it describes was replaced by [2026-11-18-kb-and-workflow-setup](../decisions/2026-11-18-kb-and-workflow-setup.md). The files it names have changed since; to go back, start from git history (the commits before the KB setup v11 merge). Kept as history.

**TL;DR:** The trial ([2026-11-11-opus-plans-sonnet-builds-opus-reviews](../decisions/2026-11-11-opus-plans-sonnet-builds-opus-reviews.md)) changed three things: `.claude/settings.json`, `.claude/agents/Reviewer.md`, and two sections of `CLAUDE.md`. The old `CLAUDE.md` is saved whole in `knowledge base/archive/workflow/claude-md-2026-11-11-single-model.md`. Going back is a normal task in its own worktree, about ten minutes.

## What the trial changed

| Piece | Trial | Before |
| --- | --- | --- |
| `.claude/settings.json` | `effortLevel: high`, `permissions.defaultMode: plan` (`model: opusplan` was tried and removed: no effect in the app, [run-a-task-session](run-a-task-session.md)) | the file didn't exist; the model came from the app's picker |
| `.claude/agents/Reviewer.md` | Opus review subagent | didn't exist |
| `CLAUDE.md` | sections *Models and agents* and *Workflow* §1–6 | sections *Tools* and *Workflow* §1–5 |
| Order of work | plan (read-only) → approval → worktree and `PLAN.md` → build → review → finish | worktree → plan and `PLAN.md` → approval → build → finish |

Not part of the trial, so not undone here: `AGENTS.md` merged into `CLAUDE.md` ([2026-11-11-claude-md-sole-entry-point](../decisions/2026-11-11-claude-md-sole-entry-point.md)).

## Steps

1. Worktree: `git worktree add .claude/worktrees/restore-workflow -b claude/restore-workflow master`. Docs-only, so no setup command.
2. **Settings:** `git rm .claude/settings.json`. If it has gained other keys since, remove only `effortLevel` and `permissions.defaultMode`.
3. **Reviewer:** `git rm .claude/agents/Reviewer.md`. To keep reviews under the old workflow, leave the file and keep the review step (§5.2–5.3 of the trial's `CLAUDE.md`) when doing step 4.
4. **`CLAUDE.md`:** replace everything from `## Models and agents` up to, not including, `## At the end of a session` with the saved file's text from `## Tools` up to the same heading. Don't copy the saved file over `CLAUDE.md` whole: the sections above *Tools* (banner, commands, hard rules) will have moved on since 2026-11-11.
   ```bash
   S="knowledge base/archive/workflow/claude-md-2026-11-11-single-model.md"
   { sed '/^## Models and agents/,$d' CLAUDE.md
     sed -n '/^## Tools/,/^## At the end of a session/p' "$S" | sed '$d'
     sed -n '/^## At the end of a session/,$p' CLAUDE.md; } > CLAUDE.new && mv CLAUDE.new CLAUDE.md
   git diff --stat CLAUDE.md
   ```
5. **Notes:** in [roadmap](../topics/migration/roadmap.md), "How to work a task" step 2 goes back to "worktree first, then write `PLAN.md`". Write a decision record that replaces [2026-11-11-opus-plans-sonnet-builds-opus-reviews](../decisions/2026-11-11-opus-plans-sonnet-builds-opus-reviews.md) and says why the trial ended; set that one to `replaced`; set this note to `outdated`; update the index.
6. Commit, propose the fast-forward, deploy ([deploy-to-live](deploy-to-live.md)). The change takes effect in sessions started after the deploy.
7. In the desktop app, pick the one model you want for new sessions: the model picker is not in the repo. Set [run-a-task-session](run-a-task-session.md) to `outdated`.

## The saved file

`knowledge base/archive/workflow/claude-md-2026-11-11-single-model.md` is `CLAUDE.md` exactly as it was after the `AGENTS.md` merge and before the trial. It has no frontmatter and its links are relative to the repo root, because it is meant to be copied from, not read as a note. Git has the same text: `git log --oneline -- CLAUDE.md` shows the commit before "Workflow trial".

## Related

- [2026-11-11-kb-setup-v4-workflow](../decisions/2026-11-11-kb-setup-v4-workflow.md): the workflow being restored
- [set-auto-compact-window](set-auto-compact-window.md): the other Claude Code setting, on the host
