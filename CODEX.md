# Codex in the template repository

Start with the [repository rules](AGENTS.md#hard-rules). The main Codex session acts as planner and stays responsible for the result when it delegates work.

## Workflows

Use the [General workflow](CODEX_GENERAL.md) for all maintainer tasks. Planners [recover the current task](#continuing-in-another-session) on start, compaction, interruption and handoff. If you received a builder or reviewer assignment, go directly to [delegated work](CODEX_GENERAL.md#delegated-work) and return your result to the planner.

## Desktop worktrees

Reuse the assigned checkout at its current path. Check the chat attachment against the real Git registration. For new maintainer tasks, use the [local default](AGENTS.md#hard-rules) unless the host [requires an external checkout](knowledge/decisions/2026-12-12-worktree-requirements.md). The [IDE link](knowledge/decisions/2026-12-15-worktree-symlinks.md) is only a shortcut. Use the physical root for Git, attachment and delegation.

### Check a task checkout

Use a trusted Git with `--no-lazy-fetch`, Python 3.11+ and the inspected [worktree checker](tools/maintainer_checkout.py) from an approved checkout. See [why the checks are separate](knowledge/decisions/2026-12-18-maintainer-worktrees.md). Establish exclusive access to the relevant slots, refs and files. The check is read-only and cannot reserve them. Hold on any change, failure or uncertain result.

From `git worktree list --porcelain` and the assignment, set `primary` to the physical main checkout, `base` to the full expected local `main` tip, `name` to one task directory name and `branch` to the exact task branch. Set `root` to the real assigned or intended absolute path. Set `checker` to the trusted script's absolute path. In Bash define this function.

```bash
check_task_checkout() {
  python3 -I -B "$checker" "$@" --main "$primary" --base "$base" \
    --name "$name" --root "$root" --branch "$branch"
}
```

For an assigned checkout set `head` to its expected full commit ID. Run `check_task_checkout ready --head "$head"` before planner edits or delegation to that checkout. Include `--external "$host"` when using the Desktop layout below. Require one registered checkout and branch, an active private Git directory, its own index, correct backlink and shared repository.

Once identity is established, [check the plan path](#check-the-task-plan-path) before inspecting local changes. Account for local edits with `git -C "$root" --no-pager -c core.fsmonitor=false --no-lazy-fetch --no-replace-objects --no-optional-locks status --short --branch --untracked-files=all` after the [helper checks](#review-pause). Check the assignment separately for a [primary reader](#trusted-review).

Keep older assignments in place. If a previously approved layout differs, verify the same identities, exclusions and existing links individually. Do not silently relocate, relink or backfill another task. Resolve any uncertainty before proceeding.

### Prepare a new worktree

Before **each** setup write or host request, recheck current authority, expected state, physical path components, the exact task slot, tracked conflicts, effective ignore result, registration and operation below. Check the Git worktrees directory before registration. Keep the physical destination and IDE slot clear of conflicting registrations, including unavailable descendants. Preserve the tracked `.worktree/.gitignore`. A missing `.worktree` parent or unexpected rule needs diagnosis. Stop before creating anything there. Use a single task name and a free branch. Check that the selected base, Git configuration, hooks and checkout filters are trusted before asking Git or the host to create files.

1. For a local checkout use `root="$primary/.worktree/$name"`. For Desktop use the approved `host="$HOME/.codex/worktrees"` and `root="$host/$name/${primary##*/}"`. Require the actual host directory. If only its task parent is missing, run `check_task_checkout parent --external "$host"` before `mkdir -- "$host/$name"`.
2. Run `check_task_checkout add` for local or `check_task_checkout add --external "$host"` for Desktop. Only on success run `git -C "$primary" worktree add -b "$branch" "$root" "$base"` or the required host operation. Verify the resulting registration and initial commit. Set `head="$base"`.
3. For Desktop, run `check_task_checkout attach --head "$head" --external "$host"` before `attach_worktree`. Confirm that the chat lists this exact physical root. Before linking, recheck the attachment and run `check_task_checkout link --head "$head" --external "$host"`. Set `link="$primary/.worktree/$name"`. Reuse a matching symlink. Only if the slot is absent, create it with `ln -sT -- "$root" "$link"` (GNU `ln`). Never replace an entry, including a dangling link.
4. Run the [assigned checkout check](#check-a-task-checkout) again before use. After an interruption or ambiguous response, inspect Git, host requests, attachments, filesystem and links. Establish whether the original operation can still finish. Reconcile what actually happened before retrying only missing steps. Preserve conflicts and follow [release](knowledge/how-to/merge-a-task-branch.md#release-a-worktree) for cleanup.

## Roles and execution

The planner stays in the main chat. Use [native Codex subagents](knowledge/decisions/2026-12-14-maintainer-native-agents.md) for all maintainer delegation. Follow the [General workflow](CODEX_GENERAL.md#delegated-work) for assignments, review and delivery.

| Tier | Builder | Reviewer |
|---|---|---|
| Routine | [builder-routine](.codex/agents/builder-routine.toml) | [reviewer-routine](.codex/agents/reviewer-routine.toml) |
| Standard | [builder-standard](.codex/agents/builder-standard.toml) | [reviewer-standard](.codex/agents/reviewer-standard.toml) |
| Difficult | [builder-difficult](.codex/agents/builder-difficult.toml) | [reviewer-difficult](.codex/agents/reviewer-difficult.toml) |

1. Check [delegation approval](#delegation-approval). Choose each [tier](CODEX_GENERAL.md#choose-a-tier) independently. Verify the [native assignment](#check-a-native-assignment), selected profile and launch settings against the approved source. For readers, follow [trusted review](#trusted-review) before launch.
2. Start a new native subagent with only the assignment and relevant instructions. Use the assigned checkout as the working directory for each command, even when the parent chat starts elsewhere. Select the profile by its `name` where supported. If the client exposes only a generic native subagent, explicitly supply the profile’s `model`, `model_reasoning_effort` and `developer_instructions` with the brief. A task label alone does not load a profile. Follow the [context and tier settings](AGENTS.md#ai-specific-instructions).
3. Wait for the result. Check the reported revision, findings and gaps against the assignment. If the requested tier or fresh context is unavailable, report the limitation. Keep required reviews open until completed by an independent reviewer.

Native agents inherit the parent’s permissions. Read-only review is a conduct rule. The planner [checks for changes](CODEX_GENERAL.md#delegated-work). This can detect unexpected edits after the fact. If the assignment requires technically enforced isolation, proceed only when the parent environment provides it.

### Auto-compaction

The [main chat](.codex/config.toml) keeps its 192,000-token threshold. Native agents use the client’s context management. This repository sets no separate native threshold.

## Delegation approval

Use native builders and reviewers within the user’s assigned maintainer task without a separate sharing prompt. Before assigning work, check the user’s latest limits and the repository rules. Apply the stricter limits across handoffs and resumed checkouts. Respect refusals and withdrawals immediately. A delegate cannot expand the scope, grant access or authorize delivery.

Share only the relevant brief, repository files and evidence. Exclude secrets and unrelated private data. Follow host controls. If an assignment is blocked, stop that launch, continue independent work and report the reason and any outstanding check. Never bypass a denial. Receiving projects follow their own [Foundry delegation rules](templates/foundry/generalized/CODEX.md#delegation-approval).

## Check a native assignment

The planner checks [approval](#delegation-approval), the latest policy and the actual client settings before **each** native assignment. Use the [offline guard](tools/check-maintainer-assignment.py) from a previously approved physical checkout. Inspect the guard, its [checkout helper](tools/maintainer_checkout.py), [role checker](tools/check-codex-roles.py), instructions, configuration, profiles and applicable overrides as data before execution. Verify the source independently. [Why the guard needs prior controls](knowledge/decisions/2026-12-18-maintainer-assignments.md)

Use Bash, Python 3.11+ and the [checkout prerequisites](#check-a-task-checkout). Set `primary` and `base` to the current local main checkout and its full policy tip. Set `trusted` and `controls` to the approved checkout and its full HEAD. Use `root`, `branch` and `head` for the delegate's real checkout, exact branch and full HEAD. The approved checkout can be the primary or an existing trusted linked checkout. Select `role`, `model` and `effort` from the approved profile. Choose `kind` and the arguments below.

```bash
check_native_assignment() (
  cd -- "$root" || exit 1
  python3 -I -B "$trusted/tools/check-maintainer-assignment.py" "$kind" \
    --main "$primary" --base "$base" --controls "$controls" \
    --root "$root" --branch "$branch" --head "$head" \
    --role "$role" --model "$model" --effort "$effort" "$@"
)
```

| Assignment | Call |
|---|---|
| Builder in a linked checkout | Set `kind=build`. Run `check_native_assignment --name "$name"`. |
| Read-only investigation or proposal from the primary | Set `kind=investigation` or `kind=proposal`. Run `check_native_assignment`. Supply `--evidence "$pin"` for each additional source commit. |
| Independent batch or corrective review from the primary | Set `kind=batch` or `kind=correction`. Run `check_native_assignment --parent "$parent" --candidate "$candidate"` with the actual first parent and tested commit. Check any other parents and integration separately. |

For a reader in a trusted linked checkout add `--name "$name"`. Add `--external "$host"` for any Desktop assignment. Follow [trusted review](#trusted-review) for every reader. Keep the approved reader instructions and all six profile files intact. Inspect a changed instruction, guard or profile from earlier controls as evidence. A checkout predating adoption uses its existing approved review procedure to assess the change. Never rely on the candidate guard to establish its own authority.

Require a successful exit, the final assignment result and a separate check of effective runtime settings and permissions. Recheck on changes, on return and before relying on the result. A match cannot show what the host loaded or decide whether a changed policy narrows permission. Enforce tighter rules and withdrawals immediately. On missing inputs, disagreement or an unverified launch, hold the affected assignment, reconcile the source and repeat the checks. Never switch to a candidate or CLI fallback.

## Trusted review

Use this procedure for read-only investigations, proposals, batch reviews and corrections. The planner may assign the verified primary checkout or an already trusted isolated checkout to a reader. Writers still need the assigned isolated task checkout. [Why reviews use separate pins](knowledge/decisions/2026-12-18-trusted-maintainer-reviews.md)

1. **Identify the authority.** Recheck the latest user limits, withdrawals, host controls and governing instructions at the current local `main` tip. Check applicable overrides and the assigned checkout. Preserve tighter limits. A task branch cannot grant access. Reconcile conflicts before proceeding.
2. **Choose trusted controls.** Use already approved instructions, checker, configuration and role from a verified revision. Check the real launch source, including the client-selected profile or explicitly supplied settings, against that revision. Keep new instructions, roles and executables under review as data. Inspect code and its inputs before any authorized testing. A same-commit match alone cannot establish trust. If effective controls are uncertain, keep the review open. Never use a candidate to authorize or conduct its own review.
3. **Separate assignment from evidence.** Record the policy tip and the reviewer's physical root, branch, full HEAD and profile source. Supply the evidence pin separately, including the candidate's actual immediate parent and full commit for each batch or correction. State any local inputs. Both parties check the assignment, resolve the supplied objects locally and confirm the parent using `git --no-pager -c core.fsmonitor=false --no-lazy-fetch --no-replace-objects rev-parse --verify "$candidate^1"`. Identify additional parents and check integration when applicable. Read committed files with `git --no-pager -c core.fsmonitor=false --no-lazy-fetch --no-replace-objects show "$candidate:$path"` from the trusted checkout. A candidate may be newer than the review checkout or on another branch. No checkout switch is needed.
4. **Protect the inputs.** Apply the [write pause](#review-pause) before dispatch. Recheck authority, pins and actual inputs on return and before relying on results. Missing evidence, changed policy or lost independence requires reassessment and a fresh review where affected. Keep earlier controls until the replacement has been independently reviewed, authorized and verified in use.

### Review pause

Pause all writes including progress in the review and candidate checkouts before each reader's baseline. Prevent concurrent changes to shared inputs. Before the first baseline and on any change, rule out helper execution in **each** checkout. Use a trusted Git and environment. Reject Git redirections. Rule out trace destinations in the environment and Git configuration before any read-only command. Disable the pager, filesystem monitor, lazy fetching and replacement objects throughout. Require Git supporting these switches or verified equivalent protections. Inspect effective configuration including includes with `git --no-pager --no-lazy-fetch --no-replace-objects -c core.fsmonitor=false config --includes --name-only --list`. Check for clean and process filters, external diffs, hooks, nested repositories and other helpers. A known helper can still run. If a filter is configured, account for the effective attributes including candidate changes, local and global rules before status or diff. Use comparable, helper-free inspection or hold the review if any helper could run, the inputs change, a command fails or the comparison would be incomplete.

In each affected checkout, confirm physical identity and [check the plan path](#check-the-task-plan-path) **before each baseline and return comparison**. If the check fails, keep writes paused and reconcile before continuing. Run the following before and after each reader. Compare the outputs locally, plus the content of existing untracked work including link targets without following links. Use safe local digests for private content. Keep baselines outside the checkout in an approved channel.

```bash
git --no-pager -c core.fsmonitor=false --no-lazy-fetch --no-replace-objects rev-parse HEAD
git --no-pager -c core.fsmonitor=false --no-lazy-fetch --no-replace-objects --no-optional-locks status --short --branch --untracked-files=all
git --no-pager -c core.fsmonitor=false --no-lazy-fetch --no-replace-objects --no-optional-locks -c diff.autoRefreshIndex=false diff --no-ext-diff --no-textconv --binary --cached
git --no-pager -c core.fsmonitor=false --no-lazy-fetch --no-replace-objects --no-optional-locks -c diff.autoRefreshIndex=false diff --no-ext-diff --no-textconv --binary
```

First confirm that every reader and any descendants have stopped or demonstrably cannot start, and that every effect has settled or is demonstrably impossible. A known pending write still blocks release. Then perform the final comparisons and resolve discrepancies before releasing the pause. A timeout, cancellation request or clean diff cannot establish termination. On interruption keep the pause, reconcile the original attempt and check late answers against current permission and evidence before use. Preserve unexpected edits and investigate them before retrying.

## Continuing in another session

On start, after compaction or interruption, and when handing off or resuming, check the following before the next affected action. Use the same procedure within one chat. For a new task, establish what already exists and skip inapplicable checks. Preserve the [review pause](#review-pause) while accounting for readers.

1. **Recover authority.** Reread the request, amendments, answers, withdrawals and open questions. Reopen `AGENTS.md`, `CODEX.md`, the General workflow and applicable instructions at the current local `main` tip and in the assigned checkout. Check overrides and host controls. Reconcile the checkout’s profiles and effective settings before delegating, including on older CLI tasks. Keep tighter limits. A checkpoint cannot renew permission.
2. **Identify the owner and work.** Confirm who can still act, the previous owner's release on transfer, the [real checkout](#check-a-task-checkout), branch and HEAD. [Check the plan path](#check-the-task-plan-path) before inspecting local contents. Account for staged and unstaged work and local evidence. Protect overlapping changes. A continuing planner retains responsibility until a transfer is confirmed.
3. **Reopen the record.** Read the [task plan](CODEX_GENERAL.md#save-the-implementation-plan) and its **Resume here** section, or the agreed chat plan for a small change. Compare local edits with the latest saved checkpoint (`git log -1 -- PLAN.md` from the task root) and the authorized handoff. If a required plan is missing, distinguish a new start from a lost checkpoint or completed [retirement](knowledge/how-to/merge-a-task-branch.md#retire-a-task-plan). Recover lost work before recreating anything. Recover from the surviving handoff after removal. Never assume a missing plan means finished work.
4. **Reconcile actual effects.** Check active and interrupted assignments, descendants, late replies, pending writes and other uncertain effects before retrying. Match each answer to its sender, request, evidence and current limits. Account for newer decisions and prior use. Compare commits, tested inputs, results, open findings, corrections and independent reviews with the record. Reopen affected checks when they disagree.
5. **Continue once.** Identify the first unfinished authorized action and its prerequisites. Hold affected work on missing evidence, uncertain ownership, conflicting instructions or unresolved effects. Resume only after reconciliation. Update the checkpoint when writes are safe.

For a handoff, leave the task, decisions, approval limits, current owner, checkout and branch, exact tested revisions, results, local changes, outstanding requests, assignments, possible effects, findings and next action in an authorized place the next planner can actually retrieve. Verify that route before releasing responsibility. A private handoff can include details unsuitable for the task branch. [Rehearse recovery](knowledge/how-to/verify-a-knowledge-base-change.md#check-maintainer-plan-recovery).

### Check the task plan path

After verifying the physical checkout, rule out concurrent writes. Check the root plan entry **before any status, diff, review baseline or other operation that could read it**, including opening, staging, updating or removing it. Even Git status can read a same-size replacement through a hard link.

Establish ownership from the request, assignment, handoff and Git history. From that root compare `git log -1 -- PLAN.md`, `git ls-tree HEAD -- PLAN.md` and `git ls-files --stage -- PLAN.md`. Check the working entry **without following links**, for example with GNU `stat -c '%F %h %a' -- PLAN.md`. Compare its type, link count and permissions with the expected local file. Git records the executable bit but does not establish all local permissions.

Only open an expected, task-owned regular file with one hard link. Hold on a symbolic link (even dangling), unexpected type or mode, conflicting entry, uncertain ownership or an inconclusive check. Preserve the entry and recover from authorized records without opening the suspect path or its target. If the name is absent, reconcile that with Git and the handoff before creating a plan or concluding it was [retired](knowledge/how-to/merge-a-task-branch.md#retire-a-task-plan). Repeat the check if anything changes.
