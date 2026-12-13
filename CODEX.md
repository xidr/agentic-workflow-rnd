# Codex in the template repository

Start with the [repository rules](AGENTS.md#hard-rules). The main Codex session acts as planner and stays responsible for the result when it delegates work.

## Workflows

Use the [General workflow](CODEX_GENERAL.md) for all maintainer tasks. If you received a builder or reviewer assignment, go directly to [delegated work](CODEX_GENERAL.md#delegated-work) and return your result to the planner.

## Desktop worktrees

Reuse the worktree assigned to the chat. When Codex Desktop requires its own [worktree location and assignment procedure](knowledge/decisions/2026-12-12-worktree-requirements.md) for a new task in this repository, use `git worktree add` under `$HOME/.codex/worktrees/<name>/<repo>`. Attach the checkout to the chat with `attach_worktree` and confirm the assignment. Otherwise follow the [repository default](AGENTS.md#hard-rules).

## Roles and execution

| Role | Responsibility | How to run it |
|---|---|---|
| Planner | Resolve design questions with the user, agree on scope and checks, coordinate work and report the result. | Main session |
| Builder | Implement and verify the assigned batch. | Codex CLI |
| Reviewer | Independently check the assigned revision range against the request. | Codex CLI |

### Codex CLI

Check [delegation approval](#delegation-approval) before starting a role. Run the [role launcher](.codex/run-role.py) from the verified checkout with Python 3.11 or later and `codex` on `PATH`. For a batch, use `builder-<tier>` or `reviewer-<tier>` with the [selected tier](CODEX_GENERAL.md#choose-a-tier) in lowercase. Replace the example briefs with the actual assignments.

```bash
python3 .codex/run-role.py builder-standard 'Assignment and checks'
python3 .codex/run-role.py reviewer-standard 'Review scope, revisions, risks and results'
```

Use the [CLI only](knowledge/decisions/2026-12-13-maintainer-cli-roles.md) for delegated work. Each [role profile](.codex/roles/) supplies its model, reasoning effort, sandbox and instructions. The launcher prepends those instructions to the brief and runs `codex exec` in the assigned checkout. Builders use `workspace-write` and reviewers use `read-only`.

### Auto-compaction

The main chat and delegated work use [separate thresholds](knowledge/decisions/2026-12-13-main-chat-compaction.md).

| Session | Default | Setting |
|---|---:|---|
| Planner in the main chat | 192,000 tokens | [`.codex/config.toml`](.codex/config.toml) |
| CLI builders and reviewers | 128,000 tokens | [`.codex/role-defaults.toml`](.codex/role-defaults.toml) |

To override the CLI default for one role, set `model_auto_compact_token_limit` to a positive integer in its [role profile](.codex/roles/). Omit the key to inherit the CLI default. [Check the effective settings](knowledge/how-to/verify-a-knowledge-base-change.md#check-codex-roles) after a change.

## Delegation approval

**Current setting for this repository.** Standing authorization covers CLI builders and reviewers on the user’s confirmed setup. Keep lasting changes here. The authoritative setting is in `CODEX.md` on local `main`. The [original decision](knowledge/decisions/2026-12-13-standing-delegation.md) records the history.

### Check every assignment

Before every launch, verify the service, assigned repository, checkout, task and role. Read the setting at the current tip of the approved base branch, even in a resumed worktree. Resolve `git rev-parse --verify "refs/heads/<base>^{commit}"` and inspect `git show "<commit>:<file>"` using the branch and file above. Read the setting as data without switching branches.

Apply the tightest limits from the base, assigned checkout and current user instructions. A task branch cannot expand a grant. If the base or setting is uncertain or unavailable, pause and resolve coverage with the user before sharing. Sharing permission grants no authority to edit, merge or deploy. Keep all workflow and host approval checks.

If the user refuses or withdraws permission, or local rules prohibit an assignment, stop the affected launch without asking again. A review-only restriction excludes builders. Continue permitted work and report any required review that remains incomplete. Resume only if the restriction is lifted.

Limit the brief, files and commands to the assignment. Share only necessary project instructions, task files, diffs and check results. Even a read-only reviewer can send file contents and command output. Exclude secrets and unrelated private data. If a delegate cannot stay within those limits, do not launch.

### When standing authorization applies

With standing approval, use the project’s Codex CLI builders and reviewers across user-assigned tasks in this repository without another sharing request. This covers design reviews, implementation, batch reviews and corrections. Additional custom roles require explicit coverage.

The CLI and coordinating chat must both use OpenAI through the same approved account and workspace. Establish the match using trusted account and workspace information or the user’s confirmation for this setup. A sign-in method alone cannot establish a match. Reuse confirmation while the setup is unchanged. Recheck after a sign-in, workspace, host, provider or routing change. Never request credentials.

### When permission is missing

For an otherwise permitted assignment outside confirmed standing coverage, check for explicit permission covering the actual service, account and workspace, repository, task, roles and material. A task-specific exception stays within its stated scope. Approval of a design or edit alone grants no sharing permission.

If permission is still missing, pause that launch. Ask once for the missing confirmation or permission, naming the recipient, purpose, roles, material and repeat work. Wait for the answer. Continue independent work.

### Handoffs and host approvals

When adopting this procedure, identify active or paused assignments that already have standing grants. Give their coordinators the current procedure before they resume delegation, including in older worktrees. Confirm they use the base check and retain stricter local limits before relying on any grant. Leave other tasks’ checkouts untouched.

Distinguish task-only limits from lasting changes. Apply both immediately. For a lasting change, arrange an authorized update to the project setting. Verify it at the base tip after approved delivery and from a fresh task. If the update is pending, warn the user that a new chat may still see the old grant. Flag the stale setting in handoffs and keep affected launches paused. A restriction applies even without permission to edit the setting.

Carry the basis, limits, duration, pending updates and withdrawals through task chats and handoffs without account identifiers. Recheck them against the receiving chat and current setup before reuse.

### CLI execution approval requests

When the host requires approval to launch a delegate, make the execution request’s `justification` self-contained. Keep it brief and omit account identifiers.

- Name the repository, task, CLI role and its actual sandbox (`read-only` or `workspace-write`).
- Name the receiving service and specify which materials the user authorized it to receive for this assignment, including any file contents and command output. State the exclusions, including secrets, unrelated private data and any tighter limits.
- For standing authorization, state that the user approved this sharing across tasks. Cite the controlling file, approved base branch and revision checked above. Confirm that the CLI and coordinating chat use the same approved OpenAI account and workspace.
- For task-specific permission, identify where the user granted permission and state its limits. Describe the approved setup, including the account and workspace match when confirmed.

A host request cannot supply missing [sharing permission](#when-permission-is-missing).

If automatic approval review blocks a launch, stop that launch. Continue independent work. Use a materially safer permitted alternative only if it meets the same requirements. Otherwise report the blocked action, reason, risk and outstanding check. Ask for missing authorization only if it can resolve the block. Never bypass a denial or count a blocked review as complete.

## Continuing in another session

Pass on the task, agreed decisions, scope of existing approvals, outstanding requests, checkout and branch, tested revision, check results and any open questions. Identify uncommitted changes and the next step so the receiving session can confirm the current state before continuing.
