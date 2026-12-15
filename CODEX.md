# Codex in the template repository

Start with the [repository rules](AGENTS.md#hard-rules). The main Codex session acts as planner and stays responsible for the result when it delegates work.

## Workflows

Use the [General workflow](CODEX_GENERAL.md) for all maintainer tasks. If you received a builder or reviewer assignment, go directly to [delegated work](CODEX_GENERAL.md#delegated-work) and return your result to the planner.

## Desktop worktrees

Reuse the worktree assigned to the chat. For new maintainer tasks, follow the [repository default](AGENTS.md#hard-rules). When Desktop [requires an external checkout](knowledge/decisions/2026-12-12-worktree-requirements.md), use `git worktree add` under `$HOME/.codex/worktrees/<name>/<repo>`. Attach the real checkout with `attach_worktree` and confirm the assignment.

For a new external checkout, the planner makes it [visible in the IDE](knowledge/decisions/2026-12-15-worktree-symlinks.md) before editing or delegating.

1. Use `git worktree list` to identify the main checkout and the assigned worktree. Verify the assigned root and branch there. Set `root` to its absolute path and `name` to the single task directory name (Desktop’s `<name>`). In the main checkout, confirm `.worktree` is a real directory and `git check-ignore -- ".worktree/$name"` lists the intended path.
2. Set `link=".worktree/$name"` in the main checkout. If the entry is absent, create it with `ln -sT -- "$root" "$link"` (GNU `ln`). Leave any existing entry in place, including a dangling link.
3. Require `test -L "$link" && test "$link" -ef "$root"`. Reuse a matching symlink. Stop and report conflicts or failed checks without replacing anything. Keep the link local and [remove it when retiring the checkout](knowledge/how-to/merge-a-task-branch.md#release-a-worktree).

## Roles and execution

The planner stays in the main chat. Use [native Codex subagents](knowledge/decisions/2026-12-14-maintainer-native-agents.md) for all maintainer delegation. Follow the [General workflow](CODEX_GENERAL.md#delegated-work) for assignments, review and delivery.

| Tier | Builder | Reviewer |
|---|---|---|
| Routine | [builder-routine](.codex/agents/builder-routine.toml) | [reviewer-routine](.codex/agents/reviewer-routine.toml) |
| Standard | [builder-standard](.codex/agents/builder-standard.toml) | [reviewer-standard](.codex/agents/reviewer-standard.toml) |
| Difficult | [builder-difficult](.codex/agents/builder-difficult.toml) | [reviewer-difficult](.codex/agents/reviewer-difficult.toml) |

1. Check [delegation approval](#delegation-approval). Choose each [tier](CODEX_GENERAL.md#choose-a-tier) independently. Verify the selected profile in the assigned checkout and check any changes against the approved scope before use.
2. Start a new native subagent with only the assignment and relevant instructions. Use the assigned checkout as the working directory for each command, even when the parent chat starts elsewhere. Select the profile by its `name` where supported. If the client exposes only a generic native subagent, explicitly supply the profile’s `model`, `model_reasoning_effort` and `developer_instructions` with the brief. A task label alone does not load a profile. Follow the [context and tier settings](AGENTS.md#ai-specific-instructions).
3. Wait for the result. Check the reported revision, findings and gaps against the assignment. If the requested tier or fresh context is unavailable, report the limitation. Keep required reviews open until completed by an independent reviewer.

Native agents inherit the parent’s permissions. Read-only review is a conduct rule. The planner [checks for changes](CODEX_GENERAL.md#delegated-work). This can detect unexpected edits after the fact. If the assignment requires technically enforced isolation, proceed only when the parent environment provides it.

### Auto-compaction

The [main chat](.codex/config.toml) keeps its 192,000-token threshold. Native agents use the client’s context management. This repository sets no separate native threshold.

## Delegation approval

Use native builders and reviewers within the user’s assigned maintainer task without a separate sharing prompt. Before assigning work, check the user’s latest limits and the repository rules. Apply the stricter limits across handoffs and resumed checkouts. Respect refusals and withdrawals immediately. A delegate cannot expand the scope, grant access or authorize delivery.

Share only the relevant brief, repository files and evidence. Exclude secrets and unrelated private data. Follow host controls. If an assignment is blocked, stop that launch, continue independent work and report the reason and any outstanding check. Never bypass a denial. Receiving projects follow their own [Foundry delegation rules](templates/foundry/generalized/CODEX.md#delegation-approval).

## Continuing in another session

Pass on the task, agreed decisions, scope of existing approvals, outstanding requests, checkout and branch, tested revision, check results and any open questions. Identify uncommitted changes and the next step so the receiving session can confirm the current state before continuing. On resuming an older CLI task, read `AGENTS.md` and `CODEX.md` at the current tip of local `main`. Preserve tighter local limits and reconcile the checkout’s profiles before delegating.
