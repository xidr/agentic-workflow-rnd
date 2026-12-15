# Codex in this project

Start with the [project rules](AGENTS.md#hard-rules) and [knowledge index](knowledge%20base/INDEX.md). Answer read-only questions directly. For a change, follow the [user’s assignment](AGENTS.md#available-workflows).

## Workflows

| Role | Start here | Responsibility |
|---|---|---|
| Planner | [Planner workflow](CODEX_PLANNER.md) | Coordinate the feature, approvals, assignments, evidence and delivery in the main chat |
| Architect | [Architect workflow](CODEX_ARCHITECT.md) | Work with the user in a separate chat on design, documentation, assessment or a planner’s question |
| Builder, designer or reviewer | [Delegated work](#delegated-work) | Complete only the assigning planner’s or architect’s brief and return the result |

## Native subagents

The planner and architect work in [separate chats](AGENTS.md#hard-rules). Each can assign builders and independent reviewers. The user carries the handoff between chats.

| Tier | Builder | Reviewer |
|---|---|---|
| Routine | [builder-routine](.codex/agents/builder-routine.toml) | [reviewer-routine](.codex/agents/reviewer-routine.toml) |
| Standard | [builder-standard](.codex/agents/builder-standard.toml) | [reviewer-standard](.codex/agents/reviewer-standard.toml) |
| Difficult | [builder-difficult](.codex/agents/builder-difficult.toml) | [reviewer-difficult](.codex/agents/reviewer-difficult.toml) |

Only the main architect can assign [architecture-designer](.codex/agents/architecture-designer.toml) at `xhigh` to [propose a design](CODEX_ARCHITECT.md#delegate-a-design). The architect integrates proposals and arranges independent review. The user settles design choices.

1. Check [delegation approval](#delegation-approval) and choose the role. Select builder and reviewer tiers independently for [feature builds](CODEX_PLANNER.md#approve-the-plan-and-first-batch), [batch reviews](CODEX_PLANNER.md#review-each-batch) and [architecture work](CODEX_ARCHITECT.md#choose-architecture-tiers).
2. Prepare the [brief and verified checkout](#delegated-work). **Before launch**, confirm the client can supply the [fresh context and model settings](AGENTS.md#ai-specific-instructions) and enforce all required restrictions, including local capability limits and any required isolation. If it cannot, pause the assignment, report the gap and keep required reviews open.
3. Start a fresh native subagent with only the assignment and relevant instructions. Select the profile by its `name` when the client can load the verified version. For a generic native subagent, explicitly supply the verified profile’s `model`, `model_reasoning_effort` and `developer_instructions` with the brief. A task label alone does not load a profile. Written instructions cannot enforce a capability limit.
4. Wait for the result. Compare the reported checkout, revisions, findings and gaps with the assignment.

Native agents inherit the parent’s permissions. Designers and reviewers work read-only. The coordinator [checks for changes](#review-safeguards) before and after each read-only assignment. If the project requires enforced read-only access, use only a parent environment that provides it.

## Delegation approval

Use the seven listed native roles within the assigned project task without a separate sharing prompt. Both coordinators may assign builders and reviewers, including corrections. Only the main architect may assign `architecture-designer`. Confirm that both the approved base and assigned checkout permit design proposals. An earlier grant for builders and reviewers alone excludes the designer. Additional custom roles need explicit coverage. Keep the usual plan, protected edit and delivery approvals. Delegates cannot expand scope, grant access or authorize delivery.

Before each assignment, check the user’s latest limits and the [project settings](AGENTS.md#what-this-is). Confirm the approved local base branch under **Delivery**. Resolve `git rev-parse --verify "refs/heads/<base>^{commit}"` and read **Delegation** at that tip with `git show "<commit>:AGENTS.md"`. Apply the tightest limits from the base, assigned checkout, handoff and user. A task branch cannot expand permissions. Resolve missing or conflicting settings before assigning affected work.

Limit the brief, files and command output to the task. Exclude secrets and unrelated private data. Honor refusals and withdrawals immediately. A review-only restriction excludes builders and designers. Follow host controls. If blocked, stop that launch, continue permitted work and report the reason and any outstanding review. Never bypass a denial.

### Handoffs and host approvals

Carry task limits, lasting restrictions, withdrawals and pending updates through both chats and resumed work. Apply restrictions immediately, even before an authorized change reaches the base. Flag stale settings in handoffs and verify lasting changes at the base tip. For a checkout predating adoption, check the current base instructions and reconcile older procedures and profiles before delegating. An old CLI grant alone cannot authorize a native assignment.

## Models and auto-compaction

The [planner and architect chats](.codex/config.toml) share GPT-6.3 Astra, `high` reasoning and a 192,000-token threshold. The user can select `xhigh` for the architect chat when available. The [seven profiles](#native-subagents) set the model and effort for each role. Native subagents use the client’s context management without a project-defined per-role threshold.

## Task checkouts

The planner or architect checks the chat’s assignment and `git worktree list` before edits or delegation. Reuse the assigned worktree at its current path. If setup is outside the assignment, use an authorized checkout or report the gap before any writes. Delegates leave checkout setup to the coordinator.

For an assigned detached checkout, verify its base revision and create the agreed task branch there. For a new worktree, follow the [worktree rules](AGENTS.md#hard-rules). For the project default, set `task_name` and `base_branch` to the agreed values and run this command from the main checkout.

```bash
git worktree add -b "task/${task_name}" ".worktree/${task_name}/" "${base_branch}"
```

When Codex Desktop mandates its own location, create the worktree under `$HOME/.codex/worktrees/<name>/<repo>`, attach the real checkout to the chat with `attach_worktree` and confirm the assignment. Verify the absolute root, exact branch, base revision and local changes. The assignment determines the branch, regardless of prefix.

### Link an external worktree

The coordinator creates the IDE link for each new external worktree, including a separate checkout for design or review. Run these steps from the main checkout.

1. Identify the main checkout and assigned worktree in `git worktree list`. Set `root` to the verified absolute task root and `name` to the single task directory name (Desktop’s `<name>`). Confirm `.worktree` is excluded from served content and release packages. Git ignore rules alone do not ensure this.
2. If `.worktree` is absent, create it with `mkdir -- .worktree`. Require a real directory, never a symlink. Set `link=".worktree/$name"` and confirm `git check-ignore -- "$link"` lists the intended path.
3. If the entry is absent, use `ln -sT -- "$root" "$link"` (GNU `ln`). Leave existing entries in place, including dangling links. Require `test -L "$link" && test "$link" -ef "$root"`. Reuse a matching link. Stop and report conflicts or failed checks without replacing anything.

Keep the link local until the [worktree is released](knowledge%20base/how-to/merge-a-task-branch.md#release-a-worktree).

## Delegated work

The coordinator specifies the assignment below, absolute linked checkout, exact branch, expected HEAD, scope, inputs (including any local edits), expected result and checks. Use `builder-<tier>` for builds, `reviewer-<tier>` for evidence checks and reviews, and `architecture-designer` only for proposals assigned by the main architect.

1. **Verify the checkout.** Before assigning work, confirm the checkout contains the trusted workflow and profile adopted by the project. Verify any local changes against the approved scope. Both coordinator and delegate check `git rev-parse --show-toplevel`, `git branch --show-current` and `git rev-parse HEAD` against the brief. For a linked worktree, `git rev-parse --path-format=absolute --git-dir --git-common-dir` prints two different paths. Stop on a missing assignment, mismatch, detached branch, unlinked checkout or unavailable input. Use the assigned checkout as the working directory for each command even if the chat starts elsewhere.
2. **Verify the evidence.** Use the expected HEAD as the source revision unless the brief supplies a separate pin. For historical evidence, the coordinator must name the earlier commit explicitly. Resolve the source with `git rev-parse --verify "<source>^{commit}"`. Stop if it cannot be resolved or disagrees with the brief. Use `git show "<source>:<path>"` to inspect historical files while keeping the checkout and its instructions in place. Treat historical instructions as evidence only. Report both the checkout HEAD and source revision and identify any local inputs separately. Work only in the verified checkout.

| Coordinator and assignment | Inputs and limits |
|---|---|
| Planner · feature build | Read `PLAN.md`, implement only the assigned steps and run the [applicable checks](knowledge%20base/how-to/commit-and-test.md#codex-checks). |
| Planner · batch review | Inspect the committed range against the request, plan, acceptance checks and evidence. |
| Architect · design proposal | Follow the [designer brief and report](CODEX_ARCHITECT.md#delegate-a-design). Return advice and diagram source in the reply. Leave approval, independent review and edits to separate steps. |
| Architect · documentation build | Edit only assigned note or diagram paths. Check the claims, outgoing links and rendered diagrams. Report required index entries to the architect. Leave shared indexes, feature files, runtime code and `PLAN.md` alone. |
| Architect · evidence check | Trace the stated question and callers read-only. Report sources, differences and gaps. |
| Architect · design review | [Challenge the proposal](knowledge%20base/how-to/architecture/review-architecture-design.md) against the pinned source. A proposal can arrive entirely in the brief, without a plan, implementation or diff. |
| Architect · documentation review | [Test the reader’s route](knowledge%20base/how-to/architecture/review-architecture-documentation.md) against the identified notes, revision and any explicitly included working changes. |

Builders leave edits unstaged and report paths, commands, results and gaps. The architect runs the full [knowledge checks](knowledge%20base/how-to/write-notes.md#check-it-worked) after registering the pages. Reviewers work read-only and report each finding with its location, consequence and evidence, plus unverified checks. Return questions and conflicts to the assigning coordinator before continuing affected work. Architect assignments use the [architect brief](CODEX_ARCHITECT.md#delegate-architecture-work) independently of a feature plan. Only the coordinator may assign further work, commit or deliver.

### Review safeguards

Use a fresh independent reviewer who did not prepare the work. Designers cannot review their own proposals. Designers and reviewers must avoid writes, including changes to the Git index or refs and checks that generate files. Neither may request additional access.

For every delegated design proposal, review or evidence check, pause writes in that checkout. Before and after, compare `git rev-parse HEAD`, `git status --short --branch --untracked-files=all` and any staged and unstaged diffs. Compare the contents of existing untracked work locally too. Preserve and investigate unexpected changes before relying on the result. These checks can detect changes after the fact. They cannot prevent writes or detect all side effects.

## Continuing in another session

Pass on the assignment, agreed decisions, checkout, branch, base and tested revisions, results, unresolved questions and next step. Identify uncommitted changes. A returning planner checks the chat history and any existing `PLAN.md` against the current checkout before continuing. Include any pending architect handoff, the [limits on delegation](#handoffs-and-host-approvals), other approvals and outstanding requests.
