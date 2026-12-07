---
title: Run a task session (the user's steps and model choice)
created: 2026-11-11
updated: 2026-11-18
verified: 2026-11-11
tags: [process, models, claude-code]
status: outdated
source: chat 2026-11-11; the GM's first sessions under the Opus-plan / Sonnet-build / Opus-review trial
---

# Run a task session (the user's steps and model choice)

> **Outdated (2026-11-18):** there is no model switch any more. The main session stays on Opus and spawns a `Builder` subagent; see [claude-code-settings](../topics/claude-code-settings.md) and [2026-11-18-kb-and-workflow-setup](../decisions/2026-11-18-kb-and-workflow-setup.md). Kept as history.

**TL;DR:** New sessions start in plan mode by themselves. The model does not switch by itself: the GM picks Opus for planning and switches to the builder the plan suggests (Sonnet high by default) before approving the plan. `opusplan` does not work in the desktop app.

## Steps for the GM

1. **Start a new session.** It opens in plan mode (`permissions.defaultMode: plan` in `.claude/settings.json`; checked 2026-11-11). If it didn't, switch with the permission-mode picker.
2. **Pick Opus** in the app's model picker and describe the task. Opus researches, asks its questions in one batch and presents the plan with a first batch of steps.
3. **Switch to the builder the plan suggests, then approve the plan.** The plan ends with a `Builder:` suggestion and its reason (below); the GM may overrule it. Approving first would let Opus at planning effort start building. The conversation carries over, so the builder sees the research and the answers.
4. **Sonnet builds:** worktree, `PLAN.md`, steps, full suite and linter. It stops and reports if a step can't be done as planned.
5. **Review:** Sonnet calls the `Reviewer` subagent (Opus at high effort, both set in its own file, so no picker is involved) and passes on its report word for word. The GM says which fixes to make.
6. **Approve the fast-forward** once satisfied; Sonnet finishes the notes, deploys and cleans up.

For a large task, steps 3–5 repeat per batch. A later session for the same task starts in plan mode, reads the worktree's `PLAN.md` and proposes the next batch.

## What was found on 2026-11-11

- **`"model": "opusplan"` in the project's `.claude/settings.json` had no effect** in the desktop app's Code tab: the session ran on the model chosen in the app's picker. The host's user settings have said `"model": "sonnet"` since 2026-11-03 with the same result. The key was removed from the project file again. The alias exists in the installed Claude Code (2.1.296), so a `claude` terminal on the host may honour it; not tested.
- **`permissions.defaultMode: plan` works.**
- **`effortLevel: high` is not verified.** Check the app's effort picker after switching to Sonnet.

## Which builder

Since 2026-11-12 the planner suggests one per task, by the criteria in `CLAUDE.md` (Workflow §2), and the choice is recorded as a `Builder:` line in `PLAN.md`:

- **Sonnet high**, the default: steps fully specified, an existing pattern followed, content, porting, tests. A wrong rule or a missed caller costs a review round and the GM's time, which is more than the extra reasoning over medium.
- **Opus medium:** steps still hold design choices, the change cuts across many coupled modules, the rule text is ambiguous, or it is debugging without a clear repro. Costs more: building is most of a task's tokens.
- **Sonnet medium:** docs-only and mechanical work (bulk renames, pack data entry).

It is the planner's estimate of difficulty, not a measurement, and it may lean towards Opus when unsure; the default is there to counter that. To calibrate: compare each task's `Builder:` line with the reviewer's verdict. Repeated *Rework* on Sonnet-built work of one kind moves that kind to Opus; repeated clean *Accept* on Opus-built work moves it back. (`PLAN.md` is deleted at Finish, so note a pattern here when one shows.)

## Related

- [2026-11-11-opus-plans-sonnet-builds-opus-reviews](../decisions/2026-11-11-opus-plans-sonnet-builds-opus-reviews.md)
- [restore-previous-workflow](restore-previous-workflow.md)
- [set-auto-compact-window](set-auto-compact-window.md)
