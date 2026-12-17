# Codex in this project

Start with the [project rules](AGENTS.md#hard-rules) and [knowledge index](knowledge%20base/INDEX.md). Answer read-only questions directly. For a change, follow the [user’s assignment](AGENTS.md#available-workflows).

## Workflows

| Role | Start here | Responsibility |
|---|---|---|
| Orchestrator (Planner) | [Implementation workflow](CODEX_PLANNER.md) | Coordinate the feature, approvals, assignments, evidence and delivery in the main chat |
| Architect | [Architect workflow](CODEX_ARCHITECT.md) | Lead investigations, architecture design, documentation, independent challenge and refactoring strategy |
| Consulting Architect | [Planner consultation](CODEX_ARCHITECT.md#answer-a-planner-consultation) | Return a versioned design or blocker, read-only, without becoming a coordinator |
| Builder, designer or reviewer | [Delegated work](#delegated-work) | Complete only the coordinator’s brief and return the result |

## Native subagents

Start with [recovery](knowledge%20base/how-to/refresh-and-recover.md) and [shared coordination](knowledge%20base/how-to/coordinate-an-assignment.md). The eight profiles are an inventory. Check the [active writer mode](knowledge%20base/how-to/coordinate-an-assignment.md#activation), initiator and current permission before selecting one. Only the main coordinator delegates.

| Tier | Builder | Reviewer |
|---|---|---|
| Routine | [builder-routine](.codex/agents/builder-routine.toml) | [reviewer-routine](.codex/agents/reviewer-routine.toml) |
| Standard | [builder-standard](.codex/agents/builder-standard.toml) | [reviewer-standard](.codex/agents/reviewer-standard.toml) |
| Difficult | [builder-difficult](.codex/agents/builder-difficult.toml) | [reviewer-difficult](.codex/agents/reviewer-difficult.toml) |

Only the supervised Planner may assign [consulting-architect](.codex/agents/consulting-architect.toml) for a [bounded technical decision](knowledge%20base/how-to/architecture/consult-an-architect.md#native-assignment). All builder tiers are suspended in supervised mode. Either main coordinator may assign [architecture-designer](.codex/agents/architecture-designer.toml) to [propose a design](CODEX_ARCHITECT.md#delegate-a-design). The coordinator integrates proposals and arranges [independent challenge before technical adoption](knowledge%20base/how-to/coordinate-an-assignment.md#resolve-a-contract-gap).

1. Check [delegation approval](#delegation-approval) and choose the role. Select builder and reviewer tiers independently for [feature builds](CODEX_PLANNER.md#approve-the-plan-and-first-batch), [batch reviews](CODEX_PLANNER.md#review-each-batch) and [architecture work](CODEX_ARCHITECT.md#choose-architecture-tiers).
2. Prepare the [brief and verified checkout](#delegated-work). Check permission to fetch each input separately from permission to return material to the intended audience. Recheck before each fetch or disclosure, including cached excerpts, tool output and queued replies. **Before launch**, confirm the client can supply the [fresh context and model settings](AGENTS.md#ai-specific-instructions) and enforce all required restrictions, including local capability limits and any required isolation. If permission or a required control is missing, withhold the assignment, report the gap and keep required reviews open.
3. Confirm [intent readback and safeguards for this role](knowledge%20base/how-to/refresh-and-recover.md#before-a-consequential-action). Recheck limits immediately before dispatch. Start a fresh native subagent with only the assignment and relevant instructions. Select the profile by its `name` when the client can load the verified version. For a generic native subagent, explicitly supply the verified profile’s `model`, `model_reasoning_effort` and `developer_instructions` with the brief. A task label alone does not load a profile. Written instructions cannot enforce a capability limit.
4. Wait for the result. Refresh limits on return and before use. Verify checkout, revisions, actual effects and evidence. [Account for interrupted delegates](knowledge%20base/how-to/refresh-and-recover.md#if-it-goes-wrong) before replacing them. On withdrawal seek cancellation, preserve partial work and exclude restricted results.

Native agents inherit the parent’s permissions. Consulting Architects, designers and reviewers work read-only. The coordinator [checks for changes](#review-safeguards) before and after each read-only assignment. If the project requires enforced read-only access, use only a parent environment that provides it.

## Delegation approval

Within the project grant use the tiered reviewers and Designer, plus Builders only in delegated mode, without a separate sharing prompt. A native Architect or independent chat requires [specific coverage](knowledge%20base/how-to/architecture/consult-an-architect.md#check-the-grant) and release. A granted route never authorizes another. Check the specific initiator, purpose, profile, inputs and limits, including corrections. Confirm both the approved base and assigned checkout permit the combination. An earlier grant for builders and reviewers alone excludes the designer. An Architect-only grant still excludes a Planner launch. Additional custom roles need explicit coverage. Honor user checkpoints, protected edit and delivery approvals. Delegates cannot expand scope, grant access or authorize delivery.

Before each assignment, check the user’s latest limits and the [project settings](AGENTS.md#what-this-is). Confirm the authoritative local policy branch under **Delivery** against the trusted assignment source. A task or initiative cannot appoint its own base. Resolve `git --no-lazy-fetch --no-replace-objects rev-parse --verify "refs/heads/<base>^{commit}"` and read **Delegation** at that tip with `git --no-lazy-fetch --no-replace-objects show "<commit>:AGENTS.md"`. Apply the tightest limits from the base, assigned checkout, handoff and user. A task branch cannot expand permissions. Resolve missing or conflicting settings before assigning affected work.

Keep all read-only Git inspection offline, including policy, checkout and evidence checks through the final comparison. Disable lazy fetching and replacement objects as shown or verify equivalent controls. Check filters, monitors and other helpers before use. If required objects are missing, inspection fails or output is incomplete, hold affected work. Never fetch to repair a read-only check.

Limit the brief, files and command output to the task. Exclude secrets and unrelated private data. Honor refusals and withdrawals immediately. A review-only restriction excludes builders, designers and consulting Architects. Follow host controls. If blocked, stop that launch, continue permitted work and report the reason and any outstanding review. Never bypass a denial.

### Handoffs and host approvals

Carry task limits, lasting restrictions, withdrawals and pending updates through optional consultations, transfers and resumed work. Apply restrictions immediately, even before an authorized change reaches the base. Flag stale settings in handoffs and verify lasting changes at the base tip. For a checkout predating adoption, check the current base instructions and reconcile older procedures and profiles before delegating. An old CLI grant alone cannot authorize a native assignment.

## Models and auto-compaction

The [Orchestrator and Architect workflows](.codex/config.toml) share GPT-6.3 Astra, `high` reasoning and a 192,000-token threshold. The user can select `xhigh` for the architect chat when available. The [eight profiles](#native-subagents) set the model and effort for each role. Native subagents use the client’s context management without a project-defined per-role threshold.

## Task checkouts

Both coordinators verify the chat’s assignment and `git worktree list` before edits or delegation. Reuse an existing assignment at its current path without moving it or backfilling links. If setup is outside the assignment, use an authorized checkout or report the gap before writing. Delegates leave setup to the coordinator.

### Before each setup write

Run these checks **before** creating a parent, branch (including in a detached checkout), worktree or IDE link, and before asking a host to do so. Recheck immediately before each operation and after any interruption or change. Stop on a failed check or missing, stale or conflicting evidence. On interruption, inspect the actual directories, links, refs, host assignment and worktree list. Reconcile any partial results before doing more.

1. **Identify the assignment.** Confirm current authority, main root, intended real task root, approved local worktree directory and any IDE link, exact task branch and agreed base commit against the trusted assignment. Check `git worktree list --porcelain`, local refs and pending changes. Resolve the approved base to a commit and compare it with the agreed revision. Use the assigned branch regardless of prefix. Check a new branch with `git check-ref-format --branch "$branch"` and require that exact, unused name.
2. **Check the locations.** Use the [path check](#inspect-a-checkout-path) on a stable tree. From a verified root, inspect every existing component of the real checkout and any local link in order without following symlinks. Use a single directory name for the task. Refuse an empty name, an absolute or drive path, either slash, `.` or `..`. Include the parent itself in both exclusion checks if it will be created. Each approved parent must be a real directory or confirmed absent with permission to create it. Refuse redirects, dangling links and indeterminate errors. A new slot must be free, including in Git’s inventory. For an assigned checkout verify its real root, branch or detached state, base and local work. For an existing IDE entry allow only [matching link reuse](#link-an-external-worktree).
3. **Check Git ignore.** For a nested checkout or IDE link, run `git check-ignore -- "$slot"` in the main checkout with the exact prospective project-relative path, even if its parent is absent. Require that exact path and no tracked content at or below it (`git --literal-pathspecs ls-files -- "$slot"` must succeed with no output).
4. **Verify exclusions separately.** Follow [Delivery](AGENTS.md#what-this-is) to current evidence. Trace each real location and link against the configured serving roots, mappings and symlink handling. Separately check the actual packaging inputs, inclusion rules and link handling for every release path. Require both to exclude the location, its contents and any link. Git ignore alone proves neither.

### Create or confirm the assignment

- **Nested checkout.** Follow the [local worktree rules](AGENTS.md#hard-rules). In the main checkout the defaults are `slot=".worktree/$task_name"` and `branch="task/$task_name"`. Use the verified commit `base`. After the [checks](#before-each-setup-write), run `git worktree add -b "$branch" -- "$slot" "$base"`.
- **External checkout.** When Desktop requires `$HOME/.codex/worktrees/<name>/<repo>`, check the planned root and local IDE slot before creation or dispatch. Follow the host’s creation procedure. Verify the returned checkout and recheck actual locations and exclusions before attaching the real checkout with `attach_worktree`. Confirm the chat’s assignment before linking. Preserve a supplied checkout on any mismatch.
- **Detached assignment.** Require the agreed base at HEAD. Check the assigned root and any required link before branching. After the [checks](#before-each-setup-write), run `git switch -c "$branch" "$base"` in the real checkout.

Confirm the actual worktree list, root, exact branch, base revision and local changes. For a new external checkout, including separate design or review work, [verify the IDE link](#link-an-external-worktree) before editing or delegating. Always use the real checkout for Git and delegation.

### Link an external worktree

Start with the [shared check before each setup write](#before-each-setup-write), including the actual host assignment and both exclusions. In the main checkout set `root` to the verified absolute task root and `slot` to the approved local path (by default `.worktree/$task_name`).

1. Create any missing parent one approved component at a time (`mkdir -- .worktree` for the default). Repeat the shared check before each further write, including the link.
2. Reuse a matching symlink. Only for a free slot run `ln -sT -- "$root" "$slot"` (GNU `ln`). Leave any conflict, including a dangling link, in place.
3. Require `test -L "$slot" && test "$slot" -ef "$root"`. Stop and report any failure. Keep the link local until the [worktree is released](knowledge%20base/how-to/merge-a-task-branch.md#release-a-worktree).

### Inspect a checkout path

For the location check, use a trusted Python 3 interpreter, or an equivalent local check. Set `parent` to the approved absolute parent and `name` to the single entry under it. Use the agreed `task_name` as `name` for the local path. For an external checkout also check its own parent and final directory name. Verify the actual checkout before testing a link to it. Set `use` to `new` before creation, `assigned` for an existing checkout, or `link` for an IDE entry after verifying its real task `root`. Stop on any error or unexpected result. A directory still needs assignment verification. A free slot still needs the checks above.

```bash
python3 -I - "$parent" "$name" "$use" "${root-}" <<'CHECK_SLOT'
from pathlib import Path
import ntpath
import stat
import sys

def real_directory(info):
    return stat.S_ISDIR(info.st_mode) and not (
        getattr(info, "st_file_attributes", 0) & stat.FILE_ATTRIBUTE_REPARSE_POINT)

parent, name, use, root = sys.argv[1:]
if not name or name in {".", ".."} or "/" in name or "\\" in name or ntpath.splitdrive(name)[0]:
    raise SystemExit("Require one directory name")
base = Path(parent)
if not base.is_absolute() or ".." in base.parts or use not in {"new", "assigned", "link"}:
    raise SystemExit("Check the absolute parent and intended use")
for directory in (*reversed(base.parents), base):
    try:
        info = directory.lstat()
    except FileNotFoundError:
        break
    if not real_directory(info):
        raise SystemExit(f"Review parent {directory}")
slot = base / name
try:
    info = slot.lstat()
except FileNotFoundError:
    if use == "assigned":
        raise SystemExit("Missing assignment")
    print("free")
else:
    if use == "assigned" and real_directory(info):
        print("directory")
    elif use == "link" and stat.S_ISLNK(info.st_mode) and Path(root).is_absolute():
        try:
            if not slot.samefile(root):
                raise SystemExit("Conflicting link")
        except OSError:
            raise SystemExit("Unverified link")
        print("matching link")
    else:
        raise SystemExit("Occupied slot")
CHECK_SLOT
```

## Delegated work

The coordinator names the assignment type, verified linked checkout, exact branch and HEAD, scope, source pin, local inputs, caller or reader question, constraints, paths, expected outputs, checks and stops. A delegate [refreshes for that brief](knowledge%20base/how-to/refresh-and-recover.md#when-to-refresh), never takes over and reports any conflict immediately.

For a supervised native assignment run the [assignment guard](.codex/check-assignment.py) before dispatch and repeat on change. In delegated mode it can also check existing assignments. Review the installed guard and profile against the trusted versions **before running code**. Use Python 3.11 or later and Git with `--no-lazy-fetch` at the physical linked root. Missing objects must stop the offline check. Take all arguments from the approved assignment independently of the shell. Use `delegated` or `supervised` for mode, `planner` or `architect` for the main initiator and the exact native profile name for role.

```bash
python3 -I -B .codex/check-assignment.py "$mode" "$initiator" "$role" "$branch" "$root" "$head"
```

The guard checks the supplied mode and role combination, registered linked checkout, exact branch, absolute root, full HEAD and stock profile fields. It compares the profile bytes with that commit. Check local branch conventions, instruction meaning, the base grant, operator release and effective permissions separately. A pass starts nothing and grants nothing. Stop on failure. Reconcile approved local profiles and guard differences before use.

1. **Verify the checkout.** Before assigning work, confirm the checkout contains the trusted workflow and profile adopted by the project. Verify any local changes against the approved scope. Both coordinator and delegate check `git --no-lazy-fetch --no-replace-objects rev-parse --show-toplevel`, `git --no-lazy-fetch --no-replace-objects branch --show-current` and `git --no-lazy-fetch --no-replace-objects rev-parse HEAD` against the brief. For a linked worktree, `git rev-parse --path-format=absolute --git-dir --git-common-dir` prints two different paths. Stop on a missing assignment, mismatch, detached branch, unlinked checkout or unavailable input. Use the assigned checkout as the working directory for each command even if the chat starts elsewhere.
2. **Verify the evidence.** Use the expected HEAD as the source revision unless the brief supplies a separate pin. For historical evidence, the coordinator must name the earlier commit explicitly. Resolve the source with `git --no-lazy-fetch --no-replace-objects rev-parse --verify "<source>^{commit}"`. Stop if it cannot be resolved or disagrees with the brief. Use `git --no-lazy-fetch --no-replace-objects show "<source>:<path>"` to inspect historical files while keeping the checkout and its instructions in place. Treat historical instructions as evidence only. Report both the checkout HEAD and source revision and identify any local inputs separately. Work only in the verified checkout.

| Assignment | Fresh role and result |
|---|---|
| Evidence check | A tiered reviewer traces the question and callers to pinned sources, differences and gaps. |
| Architecture consultation | Only the supervised Planner assigns a [read-only decision or proposal](knowledge%20base/how-to/architecture/consult-an-architect.md) on the pinned question. The Architect cannot commission others. |
| Original proposal | The [designer](CODEX_ARCHITECT.md#delegate-a-design) returns alternatives, recommendation, verification cases and any diagram source in the reply. |
| Design review | A fresh reviewer [challenges the integrated proposal](knowledge%20base/how-to/architecture/review-architecture-design.md) before adoption. Use Difficult for consequential contracts. A proposal requires neither a plan nor a diff. |
| Documentation build in delegated mode | A tiered builder writes only named notes or diagrams, checks claims, links and rendering and reports needed registration. |
| Implementation or correction in delegated mode | A tiered builder works on assigned steps of the plan or small fix under an implementation grant and settled contract. Include normal callers and [applicable checks](knowledge%20base/how-to/commit-and-test.md#codex-checks). |
| Reader check | A tiered reviewer [tests the route](knowledge%20base/how-to/architecture/review-architecture-documentation.md) from the index at a named revision with identified local inputs. |
| Committed batch review | A tiered reviewer checks the immediate parent and tested commit against scope, criteria, inputs and evidence, including each correction. |

Builders require exclusive checkout writes and a permitted way to [check current restrictions before each write](knowledge%20base/how-to/refresh-and-recover.md#check-before-each-write), including withdrawals sent only to the coordinator. Withhold the assignment if unavailable. Keep one writer. Use separate checkouts for parallel tasks only after verifying isolation of shared inputs, Git operations, generated artifacts and live targets.

Builders leave edits unstaged and report paths, commands, results and gaps. Only the coordinator maintains the plan and shared indexes, completes [note checks](knowledge%20base/how-to/write-notes.md#check-it-worked), stages, commits or delivers. Reviewers report findings with locations, consequences, evidence and missing checks. Give each independent task a new agent.

### Review safeguards

Use a fresh independent reviewer who did not prepare the work. Consulting Architects and designers cannot review their own work. They and reviewers must avoid writes, including changes to the Git index or refs and checks that generate files. Neither may request additional access.

For every direct consultation, delegated proposal, review or evidence check, pause **all checkout writes** before capturing the first baseline. Include both candidate and trusted review checkouts for a required review. Apply [consultation isolation](knowledge%20base/how-to/architecture/consult-an-architect.md#work-during-a-consultation) before continuing independent work elsewhere. This includes progress and corrections. Overlap only independent readers with stable inputs, available capacity and separate intents and baselines. They share one continuous pause. A missing optional reader holds it even when the required review has finished.

Record each baseline outside the checkout through an approved channel. Before and after each assignment, compare HEAD, status and both diffs without refreshing the index. Use these commands with the [offline inspection safeguards](#delegation-approval). If a safe comparison is unavailable, hold the assignment.

```bash
git --no-lazy-fetch --no-replace-objects rev-parse HEAD
git --no-lazy-fetch --no-replace-objects --no-optional-locks status --short --branch --untracked-files=all
git --no-lazy-fetch --no-replace-objects --no-optional-locks -c diff.autoRefreshIndex=false diff --no-ext-diff --no-textconv --cached
git --no-lazy-fetch --no-replace-objects --no-optional-locks -c diff.autoRefreshIndex=false diff --no-ext-diff --no-textconv
```

Compare the contents of existing untracked work locally too. Preserve and investigate unexpected changes before relying on a result. For **each reader**, establish either that it never started and cannot start later, or that it and its descendants stopped and all effects are settled. Release the pause only after accounting for the last reader, completing every final comparison and resolving discrepancies. A cancellation request, timeout or clean diff cannot establish release. These checks cannot prevent writes or detect all side effects.

[Follow a review through interruption](knowledge%20base/how-to/refresh-and-recover.md#follow-a-review-through-interruption) to distinguish a missing reply, a verified pass and a blocking finding.

## Continuing in another session

Start with [recovery](knowledge%20base/how-to/refresh-and-recover.md#recover-the-assignment) and [current restrictions](#handoffs-and-host-approvals). Verify the assigned root even when the chat starts elsewhere. History, attachments and delegate status can help locate evidence. None proves current authority, exclusive ownership, completion or absence of pending effects. Resume only [eligible work](knowledge%20base/how-to/coordinate-an-assignment.md#choose-the-next-action).
