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

1. **Check before launch.** The coordinator identifies the service the CLI will use and checks the user’s latest instructions for this task. Even a read-only reviewer can send the brief, project instructions, file contents and command output to that service. Approval to edit or adopt a design alone does not cover sharing.
2. **Ask once for the expected work.** Ask for missing permission with the plan or before the affected launch, whichever comes first. Name the recipient, roles, purpose, relevant material and any repeat work. Wait for the answer before sending anything outside the approved scope.
3. **Keep the assignment bounded.** Summarize the user’s answer and limits in the task chat for later batches and handoffs. Check each launch against that answer, including any later restrictions. Give the delegate explicit limits on files and checks. Exclude secrets and unrelated private data. If the assignment cannot stay within those limits, do not launch. State the relevant scope in any execution approval request.

> May I send the relevant project instructions, changed code and test results to OpenAI’s Codex service for this task’s read-only batch reviews and reviews of fixes?

A yes to this example covers repeat reviews of fixes. It excludes builders and other services. Adapt the question to the actual assignment. Sharing permission grants no authority to edit, merge or deploy.

If automatic approval review blocks a launch, stop that launch. Continue independent work. Use a materially safer permitted alternative only if it meets the same requirements. Otherwise report the blocked action, reason, risk and outstanding check. Ask for missing authorization only if it can resolve the block. Never bypass a denial or count a blocked review as complete.

[Why approval follows the task](knowledge/decisions/2026-12-12-delegation-approval.md)

## Continuing in another session

Pass on the task, agreed decisions, scope of existing approvals, outstanding requests, checkout and branch, tested revision, check results and any open questions. Identify uncommitted changes and the next step so the receiving session can confirm the current state before continuing.
