# Codex in this project

Start with the [project rules](AGENTS.md#hard-rules) and [knowledge index](knowledge%20base/INDEX.md). Answer read-only questions directly. For a change, follow the [user’s assignment](AGENTS.md#available-workflows).

## Workflows

| Role | Start here | Responsibility |
|---|---|---|
| Orchestrator (Planner) | [Implementation workflow](CODEX_PLANNER.md) | Coordinate the feature, approvals, assignments, evidence and delivery in the main chat |
| Architect | [Architect workflow](CODEX_ARCHITECT.md) | Lead investigations, architecture design, documentation, independent challenge and refactoring strategy |
| Builder, designer or reviewer | [Delegated work](#delegated-work) | Complete only the coordinator’s brief and return the result |

## Native subagents

Start with [recovery](knowledge%20base/how-to/refresh-and-recover.md) and [shared coordination](knowledge%20base/how-to/coordinate-an-assignment.md). Both main coordinators use the same seven profiles. Choose by assignment type and current permission. Only the coordinator delegates.

| Tier | Builder | Reviewer |
|---|---|---|
| Routine | [builder-routine](.codex/agents/builder-routine.toml) | [reviewer-routine](.codex/agents/reviewer-routine.toml) |
| Standard | [builder-standard](.codex/agents/builder-standard.toml) | [reviewer-standard](.codex/agents/reviewer-standard.toml) |
| Difficult | [builder-difficult](.codex/agents/builder-difficult.toml) | [reviewer-difficult](.codex/agents/reviewer-difficult.toml) |

Either coordinator may assign [architecture-designer](.codex/agents/architecture-designer.toml) to [propose a design](CODEX_ARCHITECT.md#delegate-a-design). The coordinator integrates proposals and arranges [independent challenge before technical adoption](knowledge%20base/how-to/coordinate-an-assignment.md#resolve-a-contract-gap).

1. Check [delegation approval](#delegation-approval) and choose the role. Select builder and reviewer tiers independently for [feature builds](CODEX_PLANNER.md#approve-the-plan-and-first-batch), [batch reviews](CODEX_PLANNER.md#review-each-batch) and [architecture work](CODEX_ARCHITECT.md#choose-architecture-tiers).
2. Prepare the [brief and verified checkout](#delegated-work). Check permission to fetch each input separately from permission to return material to the intended audience. Recheck before each fetch or disclosure, including cached excerpts, tool output and queued replies. **Before launch**, confirm the client can supply the [fresh context and model settings](AGENTS.md#ai-specific-instructions) and enforce all required restrictions, including local capability limits and any required isolation. If permission or a required control is missing, withhold the assignment, report the gap and keep required reviews open.
3. Confirm [intent readback and safeguards for this role](knowledge%20base/how-to/refresh-and-recover.md#before-a-consequential-action). Recheck limits immediately before dispatch. Start a fresh native subagent with only the assignment and relevant instructions. Select the profile by its `name` when the client can load the verified version. For a generic native subagent, explicitly supply the verified profile’s `model`, `model_reasoning_effort` and `developer_instructions` with the brief. A task label alone does not load a profile. Written instructions cannot enforce a capability limit.
4. Wait for the result. Refresh limits on return and before use. Verify checkout, revisions, actual effects and evidence. [Account for interrupted delegates](knowledge%20base/how-to/refresh-and-recover.md#if-it-goes-wrong) before replacing them. On withdrawal seek cancellation, preserve partial work and exclude restricted results.

Native agents inherit the parent’s permissions. Designers and reviewers work read-only. The coordinator [checks for changes](#review-safeguards) before and after each read-only assignment. If the project requires enforced read-only access, use only a parent environment that provides it.

## Delegation approval

Use the seven listed native roles within the assigned project task without a separate sharing prompt. Check the specific initiator, purpose, profile, inputs and limits, including corrections. Confirm both the approved base and assigned checkout permit the combination. An earlier grant for builders and reviewers alone excludes the designer. An Architect-only grant still excludes a Planner launch. Additional custom roles need explicit coverage. Honor user checkpoints, protected edit and delivery approvals. Delegates cannot expand scope, grant access or authorize delivery.

Before each assignment, check the user’s latest limits and the [project settings](AGENTS.md#what-this-is). Confirm the authoritative local policy branch under **Delivery** against the trusted assignment source. A task or initiative cannot appoint its own base. Resolve `git rev-parse --verify "refs/heads/<base>^{commit}"` and read **Delegation** at that tip with `git show "<commit>:AGENTS.md"`. Apply the tightest limits from the base, assigned checkout, handoff and user. A task branch cannot expand permissions. Resolve missing or conflicting settings before assigning affected work.

Limit the brief, files and command output to the task. Exclude secrets and unrelated private data. Honor refusals and withdrawals immediately. A review-only restriction excludes builders and designers. Follow host controls. If blocked, stop that launch, continue permitted work and report the reason and any outstanding review. Never bypass a denial.

### Handoffs and host approvals

Carry task limits, lasting restrictions, withdrawals and pending updates through optional consultations, transfers and resumed work. Apply restrictions immediately, even before an authorized change reaches the base. Flag stale settings in handoffs and verify lasting changes at the base tip. For a checkout predating adoption, check the current base instructions and reconcile older procedures and profiles before delegating. An old CLI grant alone cannot authorize a native assignment.

## Models and auto-compaction

The [Orchestrator and Architect workflows](.codex/config.toml) share GPT-6.3 Astra, `high` reasoning and a 192,000-token threshold. The user can select `xhigh` for the architect chat when available. The [seven profiles](#native-subagents) set the model and effort for each role. Native subagents use the client’s context management without a project-defined per-role threshold.

## Task checkouts

The coordinator checks the chat’s assignment and `git worktree list` before edits or delegation. Reuse the assigned worktree at its current path. If setup is outside the assignment, use an authorized checkout or report the gap before any writes. Delegates leave checkout setup to the coordinator.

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

The coordinator names the assignment type, verified linked checkout, exact branch and HEAD, scope, source pin, local inputs, caller or reader question, constraints, paths, expected outputs, checks and stops. A delegate [refreshes for that brief](knowledge%20base/how-to/refresh-and-recover.md#when-to-refresh), never takes over and reports any conflict immediately.

1. **Verify the checkout.** Before assigning work, confirm the checkout contains the trusted workflow and profile adopted by the project. Verify any local changes against the approved scope. Both coordinator and delegate check `git rev-parse --show-toplevel`, `git branch --show-current` and `git rev-parse HEAD` against the brief. For a linked worktree, `git rev-parse --path-format=absolute --git-dir --git-common-dir` prints two different paths. Stop on a missing assignment, mismatch, detached branch, unlinked checkout or unavailable input. Use the assigned checkout as the working directory for each command even if the chat starts elsewhere.
2. **Verify the evidence.** Use the expected HEAD as the source revision unless the brief supplies a separate pin. For historical evidence, the coordinator must name the earlier commit explicitly. Resolve the source with `git rev-parse --verify "<source>^{commit}"`. Stop if it cannot be resolved or disagrees with the brief. Use `git show "<source>:<path>"` to inspect historical files while keeping the checkout and its instructions in place. Treat historical instructions as evidence only. Report both the checkout HEAD and source revision and identify any local inputs separately. Work only in the verified checkout.

| Assignment | Fresh role and result |
|---|---|
| Evidence check | A tiered reviewer traces the question and callers to pinned sources, differences and gaps. |
| Original proposal | The [designer](CODEX_ARCHITECT.md#delegate-a-design) returns alternatives, recommendation, verification cases and any diagram source in the reply. |
| Design review | A fresh reviewer [challenges the integrated proposal](knowledge%20base/how-to/architecture/review-architecture-design.md) before adoption. Use Difficult for consequential contracts. A proposal requires neither a plan nor a diff. |
| Documentation build | A tiered builder writes only named notes or diagrams, checks claims, links and rendering and reports needed registration. |
| Implementation or correction | A tiered builder works on assigned steps of the plan or small fix under an implementation grant and settled contract. Include normal callers and [applicable checks](knowledge%20base/how-to/commit-and-test.md#codex-checks). |
| Reader check | A tiered reviewer [tests the route](knowledge%20base/how-to/architecture/review-architecture-documentation.md) from the index at a named revision with identified local inputs. |
| Committed batch review | A tiered reviewer checks the immediate parent and tested commit against scope, criteria, inputs and evidence, including each correction. |

Builders require exclusive checkout writes and a permitted way to [check current restrictions before each write](knowledge%20base/how-to/refresh-and-recover.md#check-before-each-write), including withdrawals sent only to the coordinator. Withhold the assignment if unavailable. Keep one writer. Use separate checkouts for parallel tasks only after verifying isolation of shared inputs, Git operations, generated artifacts and live targets.

Builders leave edits unstaged and report paths, commands, results and gaps. Only the coordinator maintains the plan and shared indexes, completes [note checks](knowledge%20base/how-to/write-notes.md#check-it-worked), stages, commits or delivers. Reviewers report findings with locations, consequences, evidence and missing checks. Give each independent task a new agent.

### Review safeguards

Use a fresh independent reviewer who did not prepare the work. Designers cannot review their own proposals. Designers and reviewers must avoid writes, including changes to the Git index or refs and checks that generate files. Neither may request additional access.

For every delegated proposal, review or evidence check, pause **all checkout writes** before capturing the first baseline. This includes progress and corrections. Overlap only independent readers with stable inputs, available capacity and separate intents and baselines. They share one continuous pause. A missing optional reader holds it even when the required review has finished.

Record each baseline outside the checkout through an approved channel. Before and after each assignment, compare HEAD, status and both diffs without refreshing the index. Use these commands for read-only inspection. Check local filters, monitors and other helpers for side effects before running them. If a safe comparison is unavailable, hold the assignment.

```bash
git rev-parse HEAD
git --no-optional-locks status --short --branch --untracked-files=all
git --no-optional-locks -c diff.autoRefreshIndex=false diff --no-ext-diff --no-textconv --cached
git --no-optional-locks -c diff.autoRefreshIndex=false diff --no-ext-diff --no-textconv
```

Compare the contents of existing untracked work locally too. Preserve and investigate unexpected changes before relying on a result. For **each reader**, establish either that it never started and cannot start later, or that it and its descendants stopped and all effects are settled. Release the pause only after accounting for the last reader, completing every final comparison and resolving discrepancies. A cancellation request, timeout or clean diff cannot establish release. These checks cannot prevent writes or detect all side effects.

[Follow a review through interruption](knowledge%20base/how-to/refresh-and-recover.md#follow-a-review-through-interruption) to distinguish a missing reply, a verified pass and a blocking finding.

## Continuing in another session

Start with [recovery](knowledge%20base/how-to/refresh-and-recover.md#recover-the-assignment) and [current restrictions](#handoffs-and-host-approvals). Verify the assigned root even when the chat starts elsewhere. History, attachments and delegate status can help locate evidence. None proves current authority, exclusive ownership, completion or absence of pending effects. Resume only [eligible work](knowledge%20base/how-to/coordinate-an-assignment.md#choose-the-next-action).
