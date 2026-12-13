# Codex in the template repository

Start with the [repository rules](AGENTS.md#hard-rules). The main Codex session acts as planner and stays responsible for the result when it delegates work.

## Workflows

Use the [General workflow](CODEX_GENERAL.md) for all maintainer tasks. If you received a builder or reviewer assignment, go directly to [delegated work](CODEX_GENERAL.md#delegated-work) and return your result to the planner.

## Roles and execution

| Role | Responsibility | How to run it |
|---|---|---|
| Planner | Resolve design questions with the user, agree on scope and checks, coordinate work and report the result. | Main session |
| Builder | Implement and verify the assigned batch. | CLI or native agent |
| Reviewer | Independently check the assigned revision range against the request. | CLI or native agent |

### Codex CLI

Run the [role launcher](.codex/run-role.py) from the verified checkout with Python 3.11 or later and `codex` on `PATH`. For a batch, use `builder-<tier>` or `reviewer-<tier>` with the [selected tier](CODEX_GENERAL.md#choose-a-tier) in lowercase. Replace the example briefs with the actual assignments.

```bash
python3 .codex/run-role.py builder-standard 'Assignment and checks'
python3 .codex/run-role.py reviewer-standard 'Review scope, revisions, risks and results'
```

The launcher reads [CLI profiles](.codex/roles/) and includes the [agent instructions](.codex/agents/) for builders and reviewers. CLI builders run with `workspace-write` and CLI reviewers run with `read-only`.

### Native agents

Use the same builder and reviewer names as the CLI. Native agents inherit the parent session’s permissions. For enforced read-only native review, start from a read-only parent.

## Continuing in another session

Pass on the task, agreed decisions, checkout and branch, tested revision, check results and any open questions. Identify uncommitted changes and the next step so the receiving session can confirm the current state before continuing.
