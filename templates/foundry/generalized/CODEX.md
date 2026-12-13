# Codex in this project

Start with the [project rules](AGENTS.md#hard-rules) and [knowledge index](knowledge%20base/INDEX.md). Answer read-only questions directly. For a change, follow the [user’s assignment](AGENTS.md#available-workflows).

## Workflows

| Role | Start here | Responsibility |
|---|---|---|
| Planner | [Planner workflow](CODEX_PLANNER.md) | Coordinate the feature, approvals, assignments, evidence and delivery in the main chat |
| Architect | [Architect workflow](CODEX_ARCHITECT.md) | Work with the user in a separate chat on design, documentation, assessment or a planner’s question |
| Builder or reviewer | [Delegated work](#delegated-work) | Complete only the assigning planner’s or architect’s brief and return the result |

## Codex CLI

The planner and architect coordinate work in [separate chats](AGENTS.md#hard-rules). Both delegate only to builders and reviewers through the Codex CLI. Check [delegation approval](#delegation-approval) before starting a role. Run the [role launcher](.codex/run-role.py) from the verified project checkout with Python 3.11 or later and `codex` on `PATH`. Replace the example briefs with the actual assignments.

```bash
python3 .codex/run-role.py builder-standard 'Planner, feature steps, checkout, branch, expected HEAD, assigned steps and checks'
python3 .codex/run-role.py reviewer-standard 'Planner, batch review, checkout, branch, expected HEAD, revision range, risks and results'
python3 .codex/run-role.py reviewer-difficult 'Architect, design review, checkout, branch, expected HEAD, source revision, proposal, callers and open choices'
```

Use `builder-<tier>` or `reviewer-<tier>`. The planner selects [builder](CODEX_PLANNER.md#approve-the-plan-and-first-batch) and [reviewer](CODEX_PLANNER.md#review-each-batch) tiers for feature assignments. The architect uses the [architecture tiers](CODEX_ARCHITECT.md#choose-architecture-tiers) for documentation, evidence checks and design reviews.

The launcher prepends the instructions from the [selected profile](.codex/roles/) to the brief. It runs builders and reviewers through `codex exec` in the assigned checkout. Builders use `workspace-write` and reviewers use `read-only`.

## Delegation approval

1. **Check before launch.** The coordinator identifies the service the CLI will use and checks the user’s latest instructions for this task. Even a read-only reviewer can send the brief, project instructions, file contents and command output to that service. Approval to edit or adopt a design alone does not cover sharing.
2. **Ask once for the expected work.** Ask for missing permission with the plan or before the affected launch, whichever comes first. Name the recipient, roles, purpose, relevant material and any repeat work. Wait for the answer before sending anything outside the approved scope.
3. **Keep the assignment bounded.** Summarize the user’s answer and limits in the task chat for later batches and handoffs. Check each launch against that answer, including any later restrictions. Give the delegate explicit limits on files and checks. Exclude secrets and unrelated private data. If the assignment cannot stay within those limits, do not launch. State the relevant scope in any execution approval request.

> May I send the relevant project instructions, changed code and test results to OpenAI’s Codex service for this task’s read-only batch reviews and reviews of fixes?

A yes to this example covers repeat reviews of fixes. It excludes builders and other services. Adapt the question to the actual assignment. Sharing permission grants no authority to edit, merge or deploy.

If automatic approval review blocks a launch, stop that launch. Continue independent work. Use a materially safer permitted alternative only if it meets the same requirements. Otherwise report the blocked action, reason, risk and outstanding check. Ask for missing authorization only if it can resolve the block. Never bypass a denial or count a blocked review as complete.

## Models and auto-compaction

| Session | Default model | Reasoning effort | Compaction threshold |
|---|---|---|---|
| [Planner and architect chats](.codex/config.toml) | GPT-6.3 Astra | high | 192,000 |
| Routine builder or reviewer | GPT-6.3 Astra | low | 128,000 |
| Standard builder or reviewer | GPT-6.3 Astra | medium | 128,000 |
| Difficult builder | GPT-6.3 Astra | high | 128,000 |
| Difficult reviewer | GPT-6.3 Astra | xhigh | 128,000 |

For the architect chat, `xhigh` reasoning is recommended when available. The user can select it for that chat while keeping the shared `high` default.

The launcher discovers additional local CLI profiles in `.codex/roles/`. The names `planner` and `architect` are reserved for chats. Each custom delegate must declare its instructions and an explicit `read-only` or `workspace-write` sandbox. Every CLI profile supplies its own model, reasoning effort and compaction threshold in tokens.

## Task checkouts

For edits, inspect the chat’s assignment and `git worktree list`. Reuse the assigned worktree at its current path. If detached, verify its base revision and create the agreed task branch there. For a new task, follow the [worktree rules](AGENTS.md#hard-rules). For the project default, set `task_name` and `base_branch` to the agreed values and run this command from the main checkout.

```bash
git worktree add -b "task/${task_name}" ".worktree/${task_name}/" "${base_branch}"
```

When Codex Desktop mandates its own location, create the worktree under `$HOME/.codex/worktrees/<name>/<repo>`, attach it to the chat with `attach_worktree` and confirm the assignment. Verify the absolute root, exact branch, base revision and local changes. The assignment determines the branch, regardless of prefix.

## Delegated work

The coordinator specifies the assignment below, absolute linked checkout, exact branch, expected HEAD, scope, inputs (including any local edits), expected result and checks. Use `builder-<tier>` only for builds and `reviewer-<tier>` for evidence checks and reviews.

1. **Verify the checkout.** Before launching, confirm the checkout contains the trusted launcher, profiles and workflow adopted by this project. Run the launcher there. The delegate checks `git rev-parse --show-toplevel`, `git branch --show-current` and `git rev-parse HEAD` against the brief. For a linked worktree, `git rev-parse --path-format=absolute --git-dir --git-common-dir` prints two different paths. Stop on a missing assignment, mismatch, detached branch, unlinked checkout or unavailable input.
2. **Verify the evidence.** Use the expected HEAD as the source revision unless the brief supplies a separate pin. For historical evidence, the coordinator must name the earlier commit explicitly. Resolve the source with `git rev-parse --verify "<source>^{commit}"`. Stop if it cannot be resolved or disagrees with the brief. Use `git show "<source>:<path>"` to inspect historical files while keeping the checkout and its instructions in place. Treat historical instructions as evidence only. Report both the checkout HEAD and source revision and identify any local inputs separately. Work only in the verified checkout.

| Coordinator and assignment | Inputs and limits |
|---|---|
| Planner · feature build | Read `PLAN.md`, implement only the assigned steps and run the [applicable checks](knowledge%20base/how-to/commit-and-test.md#codex-checks). |
| Planner · batch review | Inspect the committed range against the request, plan, acceptance checks and evidence. |
| Architect · documentation build | Edit only assigned note or diagram paths. Check the claims, outgoing links and rendered diagrams. Report required index entries to the architect. Leave shared indexes, feature files, runtime code and `PLAN.md` alone. |
| Architect · evidence check | Trace the stated question and callers read-only. Report sources, differences and gaps. |
| Architect · design review | [Challenge the proposal](knowledge%20base/how-to/architecture/review-architecture-design.md) against the pinned source. A proposal can arrive entirely in the brief, without a plan, implementation or diff. |
| Architect · documentation review | [Test the reader’s route](knowledge%20base/how-to/architecture/review-architecture-documentation.md) against the identified notes, revision and any explicitly included working changes. |

Builders leave edits unstaged and report paths, commands, results and gaps. The architect runs the full [knowledge checks](knowledge%20base/how-to/write-notes.md#check-it-worked) after registering the pages. Reviewers work read-only and report each finding with its location, consequence and evidence, plus unverified checks. Return questions and conflicts to the assigning coordinator before continuing affected work. Architect assignments use the [architect brief](CODEX_ARCHITECT.md#delegate-architecture-work) independently of a feature plan. Delegates never commit or deliver.

## Continuing in another session

Pass on the assignment, agreed decisions, checkout, branch, base and tested revisions, results, unresolved questions and next step. Identify uncommitted changes. A returning planner checks the chat history and any existing `PLAN.md` against the current checkout before continuing. Include any pending architect handoff, the scope of existing approvals and outstanding requests.
