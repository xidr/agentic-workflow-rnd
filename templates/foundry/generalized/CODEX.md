# Codex in this project

Start with the [project rules](AGENTS.md#hard-rules) and [knowledge index](knowledge%20base/INDEX.md). Answer read-only questions directly. For a change, follow the [user’s assignment](AGENTS.md#available-workflows).

## Workflows

| Role | Start here | Responsibility |
|---|---|---|
| Planner | [Planner workflow](CODEX_PLANNER.md) | Coordinate the feature, approvals, assignments, evidence and delivery in the main chat |
| Architect | [Architect workflow](CODEX_ARCHITECT.md) | Work with the user in a separate chat on design, documentation, assessment or a planner’s question |
| Builder or reviewer | [Delegated work](#delegated-work) | Complete only the planner’s assignment and return the result |

## Codex CLI

Use only the Codex CLI for delegated work. Run the [role launcher](.codex/run-role.py) from the verified project checkout with Python 3.11 or later and `codex` on `PATH`. Replace the example briefs with the actual assignments.

```bash
python3 .codex/run-role.py architect 'Architecture assignment and source revision'
python3 .codex/run-role.py builder-standard 'Assigned checkout, branch, steps and checks'
python3 .codex/run-role.py reviewer-standard 'Checkout, branch, revision range, risks and results'
```

The architect command starts an interactive session for the user. The launcher forwards an explicit `read-only` or `workspace-write` sandbox from the architect profile. Otherwise the interactive CLI selects its sandbox.

For each delegated assignment, use `builder-<tier>` or `reviewer-<tier>` with the selected [builder](CODEX_PLANNER.md#approve-the-plan-and-first-batch) or [reviewer](CODEX_PLANNER.md#review-each-batch) tier in lowercase. The launcher prepends the instructions from the [selected profile](.codex/roles/) to the brief. It runs builders and reviewers through `codex exec` in the assigned checkout. Builders use `workspace-write` and reviewers use `read-only`.

## Models and auto-compaction

| Session | Default model | Reasoning effort | Compaction threshold |
|---|---|---|---|
| [Planner](.codex/config.toml) | GPT-6.3 Astra | high | 192,000 |
| [Architect](.codex/roles/architect.config.toml) | GPT-6.3 Astra | xhigh | 192,000 |
| Routine builder or reviewer | GPT-6.3 Astra | low | 128,000 |
| Standard builder or reviewer | GPT-6.3 Astra | medium | 128,000 |
| Difficult builder | GPT-6.3 Astra | high | 128,000 |
| Difficult reviewer | GPT-6.3 Astra | xhigh | 128,000 |

The planner uses the project configuration. The launcher discovers additional local CLI profiles in `.codex/roles/`. Each custom delegate must declare its instructions and an explicit `read-only` or `workspace-write` sandbox. Every CLI profile supplies its own model, reasoning effort and compaction threshold in tokens.

## Task checkouts

For edits, inspect the chat’s assignment and `git worktree list`. Reuse the assigned worktree at its current path. If detached, verify its base revision and create the agreed task branch there. For a new task, follow the [worktree rules](AGENTS.md#hard-rules). For the project default, set `task_name` and `base_branch` to the agreed values and run this command from the main checkout.

```bash
git worktree add -b "task/${task_name}" ".worktree/${task_name}/" "${base_branch}"
```

When Codex Desktop mandates its own location, create the worktree under `$HOME/.codex/worktrees/<name>/<repo>`, attach it to the chat with `attach_worktree` and confirm the assignment. Verify the absolute root, exact branch, base revision and local changes. The assignment determines the branch, regardless of prefix.

## Delegated work

Check the absolute root and branch in the brief against `git rev-parse --show-toplevel` and `git branch --show-current` in that directory. For a linked worktree, `git rev-parse --path-format=absolute --git-dir --git-common-dir` must print two different paths. Stop and report any mismatch or detached state. Report the verified checkout and branch. Use that checkout throughout the assignment.

- **Builder** — Read `PLAN.md`. Implement only the assigned steps, run the [applicable checks](knowledge%20base/how-to/commit-and-test.md#codex-checks) and leave edits unstaged. Report changed paths, commands, results and gaps. Raise invalid assumptions and shared-contract conflicts with the planner before continuing affected work.
- **Reviewer** — Inspect the committed revision range read-only against the request, covered steps, applicable principles, acceptance checks and evidence. Give locations and failing behavior for each finding. Report missing checks and any broader risk to the planner.

## Continuing in another session

Pass on the assignment, agreed decisions, checkout, branch, base and tested revisions, results, unresolved questions and next step. Identify uncommitted changes. A returning planner checks the chat history and any existing `PLAN.md` against the current checkout before continuing. Include any pending architect handoff and outstanding approvals.
