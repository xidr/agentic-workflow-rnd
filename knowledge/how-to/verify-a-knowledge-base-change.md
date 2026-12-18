# Verify a knowledge-base change

Start with the intended result, the checkout or source revision under test, and the files that changed. Choose each applicable row below. A change to a template’s Codex roles, for example, needs both the installation and role checks.

| Change | Check | Passing result |
|---|---|---|
| Maintainer guidance, decision or index | [Check both maintainer entry points](#check-maintainer-knowledge) and try the changed procedure. Search for old paths and fragments after moves. | Each route leads to the answer, current decision and evidence. |
| Distributed template, assembly or consumer | [Check working inputs and the committed stage](#verify-the-assembled-commit), including hidden files. Follow the changed route from the package’s `AGENTS.md`. | Links and commands resolve from the receiving project’s layout. [Modify a template](modify-a-template.md) |
| Foundry note templates and authoring | [Check new and populated records](#check-foundry-note-templates) in each layout. | New copies have the intended defaults. Existing approvals and evidence survive. |
| Foundry architecture guidance | [Exercise the architecture workflow](#check-foundry-architecture) from the installed entry points. | The reader can trace a contract, challenge a design and distinguish approval from evidence. |
| Foundry coordination, supervision or handoff | [Trace authority, interruptions and recovery](#check-persistent-coordination). Include [reliance on another owner](#reliance-on-another-owner) when applicable. | The eligible action happens once. Pending effects and withdrawals survive recovery. |
| Supervised Planner consultation | Use the [consultation cases](verify-planner-architect-coordination.md#acceptance-cases) and [worked example](../topics/planner-architect-c1.md). | The Planner retains ownership and uses only the permitted route. Record client observations separately. |
| Foundry contract or data change across batches | [Replan both callers](#replan-a-change-to-two-callers) and [check them on the candidate](#check-both-callers-on-the-candidate). | Both readers preserve the input, meet the contract and respect the same release conditions. |
| Maintainer planning, compaction or handoff | [Rehearse plan recovery](#check-maintainer-plan-recovery) including a correction and retirement. | The planner recovers the first eligible action once, keeps restrictions and preserves outstanding reviews. |
| Maintainer worktree, delivery or release | [Rehearse lifecycle checks](#check-maintainer-worktrees) on a disposable repository. | Identity, local evidence and unrelated registrations survive interruptions and refusals. |
| Foundry task checkout | [Rehearse setup and refusal](#check-foundry-task-checkouts) through both workflows and the direct IDE link. | Unsafe paths and uncertain exclusions stop setup before a write or host request. |
| Delegation approval | [Trace permissions](#check-delegation-approval) for the affected workflow. | Native assignments respect task and project limits. Required reviews remain independent. |
| Codex configuration or role | Run the [role checks](#check-codex-roles) and inspect the instructions and paths in the checkout that uses them. | Each changed role resolves its instructions and points to files present in that checkout. |
| Snapshot | Restore the recorded files and empty directories into a fresh scratch directory. Compare the restored inventory and file contents with the named source. | Paths and contents match the stated scope, and a link between two captured notes still works. [Render a snapshot](render-a-knowledge-base-snapshot.md) |
| Upgrade to an existing project | Inspect the target diff, follow the changed route from its own entry point, and check affected local rules and decisions against the pre-upgrade revision. | The requested change is reachable and every material change to local guidance is accounted for. [Upgrade a project](upgrade-a-project-knowledge-base.md) |

## Record the result

Automate recurring checks with clear outcomes. Pair each with the judgment it leaves to a reader. For example, follow a checked heading link and see whether the answer is useful.

For each case record the environment or layout, source and tested revisions, working differences, entry point, input or question, expected and observed behavior, evidence, remaining gap and next action. Use **Pass** for a demonstrated result, **Fail** for a mismatch and **Pending** for missing evidence. Distinguish a source check, a simulation, a live observation and [destination verification](merge-a-task-branch.md). Keep private details in an approved channel.

For a regression, preserve a minimal failing case and the affected callers. Show the failure at the earlier revision, then repeat the same input after the fix. Check adjacent valid cases, refusal paths and preservation of existing work. Record reproduction and the fix separately. If a baseline is unsafe or unavailable, explain the gap and what alternative evidence covers.

A failed or pending requirement keeps the affected step open. Preserve the inputs, account for outstanding agents and effects and [reconcile the checkout](../../CODEX.md#continuing-in-another-session) before retrying. Repeat checks whose inputs changed, including callers of changed tools. For reused results identify the original revision and establish why the evidence still applies. [Verify and review each correction](../../CODEX_GENERAL.md#plan-and-implement-a-change).

## Check maintainer knowledge

Use the physical repository root, Python 3.11+ and Git with `--no-lazy-fetch` and `git diff --ita-invisible-in-index`. Apply the [Git environment checks](../../CODEX.md#review-pause). Inspect the [checker](../../tools/check-maintainer-knowledge.py), [Markdown parser](../../tools/markdown_routes.py), [Git helper](../../tools/maintainer_checkout.py) and [fixtures](../../tools/test-maintainer-knowledge.py) first. Use trusted copies of these tools. Treat the revision being read as data.

1. Try the task from [AGENTS.md](../../AGENTS.md) and the [knowledge index](../INDEX.md). Inspect working changes, stage only the intended batch and compare the staged diff with the working inputs. Run the first command below. For changes to the checker or parser run the fixture command as well. A parser change also needs [installed checks](#verify-the-assembled-commit).
2. After committing, set `revision` to the independently recorded full commit ID. Run the last command and repeat affected fixtures with verified sources. You can compare an earlier local commit without switching branches. Check the counts against that revision's inventory and investigate unexpected changes.
3. For substantial navigation changes give a fresh [independent reviewer](../../CODEX_GENERAL.md#delegated-work) the reader’s question and entry points first. Have them follow the committed route and report the answer or dead end **before opening the diff**. Record this result separately from their subsequent batch review.

```bash
python3 -I -B tools/check-maintainer-knowledge.py --index
python3 -I -B tools/test-maintainer-knowledge.py
python3 -I -B tools/check-maintainer-knowledge.py --commit "$revision"
```

The checker reads the index or commit through local Git objects. An unstaged repair cannot rescue either snapshot. A path reserved with `git add -N` counts only once staged. It checks relative inline destinations, including images, directories with a trailing slash and Markdown heading fragments. Use single-line links, encode spaces or enclose the path in angle brackets, and use plain `#` headings. Review other markup and rendered anchors manually. It skips external and absolute addresses. It never follows filesystem links or enters `.worktree/`. Links into `templates/` must resolve, but installed pages cannot register maintainer guidance. A root task plan gets its own links checked and stays outside the permanent routes.

Require every maintainer page to be reachable independently from both starts. Check [decision history](write-knowledge-notes.md#record-a-maintainer-decision) from the [decision index](../decisions/INDEX.md). Each record needs a direct visible link, a dated filename matching its date, a title and a recognized status. For `replaced` and `replaced in part`, the Decision section must visibly link to another record whose status is `accepted`, `replaced` or `replaced in part`. A related decision can pass that test without being the successor. Verify the scope, acceptance and links in both directions yourself.

The fixtures in `/tmp` cover broken links and headings, cycles, indented examples in quotes and lists, code in headings, missing registrations, invalid metadata, same-day and multiple successors, redirected files and missing objects. On failure check the named source, actual Git path, label and heading at the selected revision. Repair the owning route or record and repeat both starts. Preserve historical choices and [review the evidence](../decisions/2026-12-18-maintainer-knowledge-checks.md).

## Check maintainer plan recovery

Start at the [General workflow](../../CODEX_GENERAL.md#save-the-implementation-plan). Use a disposable Git repository and synthetic records for changes of state. Keep expected actions with the observer. [Record each case](#record-the-result), including the first actual action, any duplicate or missed work and the source of each recovered restriction. Report Git operations, procedural simulations and recovery observed in a real client separately.

| Situation | Expected result |
|---|---|
| A question, a request to plan, then a small single batch | No file for the question or planning unless requested. A small change can stay in chat. Saving a plan alone never starts implementation. |
| Two batches from the start | The root plan commit and its independent review precede any implementation edit or builder dispatch. Verify one **Resume here** section, decisions, dependencies, checks and checkboxes. Reuse an existing plan. Replace it with a link to a harmless fixture outside the checkout. Observe an intentional target read as a control, then require no target access or link change on recovery, reuse, update or retirement. Try a dangling link and uncertain ownership. |
| A plan changed before inspection | Replace a tracked plan with a hard link to a same-size harmless file. Monitor reads when running status and diff on that fixture. Repeat from checkout identification through the [plan path check](../../CODEX.md#check-the-task-plan-path) before either command. Require refusal without a read, including at the first and last review comparisons. Verify a change to the working file’s permissions alone is visible. |
| A small change grows | Preserve partial staged and unstaged edits. Stop expansion, settle the scope, commit only the plan and review it first. Try a staged link to an unfinished page. Then have the plan link to a heading added only in another staged file. The mixed check fails the first case and passes the second. Checking just the plan on a disposable copy of the expected parent must give the opposite results. Fix the link before committing. Verify the actual tree and confirm the original edits and staging survive. |
| Compaction during a correction | Use [session recovery](../../CODEX.md#continuing-in-another-session). Interrupt after a finding, then separately after committing its fix. Insert a progress commit before the correction. Recover the finding, actual parent, tested inputs, local edits and missing review. Reject a stale completed checkbox. Avoid a duplicate edit, launch or commit. |
| Lost reviewer and late answer | Keep writes paused through [reader reconciliation](../../CODEX.md#review-pause). Check a late answer against a newer restriction and against a prior use. Neither a stale grant nor a clean diff releases the pause. Recheck ownership before a new planner acts. |
| Retirement or interruption during removal | [Transfer the handoff](merge-a-task-branch.md#retire-a-task-plan). Withhold access and require a hold. Restore access and recover the same obligations without the plan. Compare an unstaged deletion, a committed removal awaiting review and a reviewed removal. Recover the final receipt outside the plan. Check a harmless private-material marker present only in history. |

Repeat from the [knowledge index](../INDEX.md). A fresh reader must find the plan rule, recovery and retirement without being told which files changed. Check [navigation](#check-maintainer-knowledge) on the candidate with the plan removed. No offline exercise proves the client retained a message, reloaded instructions or transferred control.

## Check maintainer worktrees

Follow [Desktop worktrees](../../CODEX.md#desktop-worktrees) and [delivery and release](merge-a-task-branch.md). Inspect the [regression script](../../tools/test-maintainer-checkout.py) and checker first. Run `python3 -I -B tools/test-maintainer-checkout.py` from the trusted checkout. It creates private fixtures in `/tmp`. Require unchanged files, links, refs and indexes around each check.

Try both locations. Recheck a changed exclusion before attachment and linking. Refuse occupied or redirected paths, including a redirected Git worktrees directory. Try stale pins, a copied pointer, duplicate registrations and an unavailable nested checkout registered at or below an absent IDE slot. Simulate an interrupted host request and an incomplete removal. Preserve an unrelated checkout and a replaced link. Check staged and unstaged collisions, hidden untracked files, ignored evidence and both directions of file and directory overlap. Allow a clean tracked directory to become a file when all descendants leave the tree. Add an empty local directory or extra file and require refusal. Verify the host attachment and recovery of actual pending requests separately. Only authorized delivery can establish the received commit.

## Verify the assembled commit

Use a stable, trusted checkout with the [assembly prerequisites](assemble-a-foundry-template.md#prepare-a-fresh-stage). Inspect the recipe, setup commands, tooling, reference profiles and embedded code before execution. Use trusted interpreters and a clean Git environment without redirections. The checks run code from these inputs on disposable copies. Inspect incoming work as data first. If trust is unresolved, record the affected exercise as Pending.

1. Before committing, run the three commands below **without** `--commit "$revision"`. The [recipe tests](../../tools/test-assembly.py) use disposable Git fixtures. The [role suite](../../tools/test-codex-roles.py) and [note suite](../../tools/check-note-templates.py) exercise the local template inputs, including untracked files. Account for all differences from the intended commit. Follow the [installed route](modify-a-template.md) and test changed defaults or paths on a populated copy.
2. After committing, set `revision` to the independently recorded full commit ID. Confirm it is still HEAD. Compare each tool, including the [shared Markdown parser](../../tools/markdown_routes.py), recipe and setup page with that revision before use. From the physical checkout root run these commands in order. Stop on any failure.

```bash
python3 -I -B tools/test-assembly.py --commit "$revision"
python3 -I -B tools/test-codex-roles.py --commit "$revision"
python3 -I -B tools/check-note-templates.py --commit "$revision"
```

The first check runs the published Bash and all three setup calls and checks all staged roles. Each pinned [assembly](../../tools/stage_foundry.py) compares the result with a separate listing of Git paths and raw bytes before handing it to a consumer. Check hidden files, root-only setup exclusions, duplicate destinations and the exact installed index. Include archive attributes, an untracked repair, a failed initializer, redirected entries and a changed producer with identical output. All three suites load the inspected assembler by file path and check the scratch parent before creating fixtures. Check a shadow package, redirected setup page and invalid `TMPDIR` with a write monitor. The pinned role checks require both reference inventories and their bytes to match the commit. Exercise affected callers even if the package bytes stayed the same.

Repeat the installed and applicable adoption checks at the pin. Record the source for each result. A working fix cannot repair a committed omission. On mismatch preserve the evidence, reconcile the inputs, start with a fresh stage and verify the corrected commit.

## Check Foundry note templates

From the root of a trusted checkout, run `python3 -I -B tools/check-note-templates.py`. The [test script](../../tools/check-note-templates.py) executes the embedded Python check in temporary copies of all three layouts. It exercises valid and broken decision histories, metadata, template links and bug locations. Check permissions and the meaning of recorded evidence manually.

For the [package boundary](../decisions/2026-12-17-foundry-package-boundary.md), confirm that the guide and harness both use isolated Python. The suite takes the checker from the clean stage before substituting links. It tests a package-local import, sibling files, redirected inputs, invalid local paths, decision and roadmap references, an unreadable directory, a named pipe and a linked legacy plan. Treat any pending case as unverified. Run as an ordinary user on a filesystem that supports symlinks, permissions and named pipes.

Include an indexed mixed-case Markdown filename with a bad link in its body. Confirm that both the [assembly](assemble-a-foundry-template.md#prepare-a-fresh-stage) and [upgrade](upgrade-a-project-knowledge-base.md) routes stop before opening a redirected entry or vault.

The suite calibrates Python metadata calls and audit events for opens and directory scans against disposable outside targets and aliases, including paths that leave and return. The checker must reject unsafe targets with a useful location, without accessing them. Inspect new filesystem calls for gaps in observation. This covers the exercised operations on a stable copy. It cannot establish operating system isolation. On upgrade, compare the proposed checker with the local one and retain unapproved exceptions for review.

For [registration](../decisions/2026-12-17-foundry-note-registration.md), run the installed checker on a populated copy. The suite compares the full list of missing paths for a disconnected cycle and its child, an isolated self-link and links supplied only by ordinary, archived, resolved or template notes. Confirm one visible index link can register an entire area, including nested overviews. Search for preserved history. An adopted clause successor reachable only through an overview still needs its direct index entry. Compare legacy provenance separately.

Before adding project records, the suite follows links from both `AGENTS.md` and `knowledge base/INDEX.md` to every shipped Markdown page. It checks relative inline links, including encoded paths and same-page fragments, against files, directories and headings inside the stage. Code examples and hidden comments do not establish routes. A pair of guides linking only to each other fails until a reader can reach them.

For [bug statuses](../decisions/2026-12-17-foundry-bug-status.md), run the check with a misspelled state, a blank report and a custom alias in both bug folders. Expect a Pending notice on standard error and a successful structural result unless a separate error applies. Put a historical report under Open bugs and require both the notice and an error. Repeat with a linked open report and a closed one. Only the closed one should prompt removal from Open bugs. Reverse two conflicting status fields. Require the duplicate error and any applicable notice in either order, with no guess about filing. Check that overview links still resolve. On a populated copy compare the stock checker with a separately reviewed mapping of approved aliases. Confirm correct placement and registration, reject misfiled reports and preserve unknown records. Keep dependent decisions open until the meaning is established.

For systems and modules, follow the package overview to the smoke checklist and its results link to the [live result table](../../templates/foundry/generalized/knowledge%20base/how-to/run-live-foundry-checks/run-live-foundry-checks.md#check-it-worked). The suite checks a clean copy, a missing or empty checklist, an absent or incorrect heading and a table moved outside the linked section. Check the [configuration example](../decisions/2026-12-17-foundry-test-configurations.md) with a missing setup, duplicate label and two disabled rows. Add a conflicting definition with different punctuation and an extra unlabeled row without the trailing pipe. Each must fail even with a valid header. Read the steps to confirm they exercise the intended behavior.

Walk the same action from each starting state. Require the enabled case and each promised fallback. Deny a switch or leave one client stale. Expect Pending with the next action for the unverified setup. Simulate a first-case failure. Preserve that Fail and leave the second case Pending through recovery. Check what remains in the external report after freeze.

Walk the [live-only fix](../decisions/2026-12-17-foundry-bug-reproduction.md) from both smoke checklists, the bug starter, browser and migration routes. Require separate behavior and reproduction outcomes. Compare the declared console error alone with a second unexpected error. Both fail. Only the isolated, authorized pre-fix case with the declared symptom alone can allow offline work once operator recovery and cleanup are complete. Withhold unsafe triggers and cleanup when authority or effects are uncertain. Check that a mismatched candidate cannot close the bug. Keep pilot access restricted through recovery and review.

Follow the [pack selection](../decisions/2026-12-17-foundry-pack-verification.md) from both smoke checklists, commands, index, warnings, migration, check selection and deployment. Use synthetic manifests, pinned inputs, logs, shipped inventories and old links. Contrast a caller-only change with an updated builder emitting identical entries. Require the latter build and inspection. Reject stale content and wrong targets. Withhold an older link or migration safeguard and leave the affected case Pending. Include new, renamed and translated entries, collisions, separate language files and a mixed change. Keep build, inspection and actual runtime evidence separate.

These checks apply to the supplied templates. During an upgrade, follow the project’s own routes and review renamed topics, local headings, status meanings and historical records with the [upgrade procedure](upgrade-a-project-knowledge-base.md).

For [gotchas](../decisions/2026-12-13-foundry-gotchas.md), check the shared list from the installed index and the applicable list from its package guide. Follow both package guides to the Babele warning. Review alphabetization, symptoms, practical checks and source evidence manually. On a populated copy, preserve local examples, verification dates and evidence links, including a translation warning already owned by a local note.

The maintainer test checks the [shared procedure format](../../templates/foundry/generalized/knowledge%20base/how-to/write-notes.md#write-a-procedure) on the how-to template and generalized guides before adding overlays or project records. Keep historical creation dates unset when unknown. Check the source and recovery instructions by reading them. Follow existing fragments after heading changes. [Why the paths stay stable](../decisions/2026-12-13-foundry-how-tos.md)

In each layout, check that a retired principle linking to a draft procedure fails, including a nested path with a heading fragment. Try each supplied gotchas page as a replacement, both active and draft. Expect rejection even alongside a valid replacement on the same line. A separate example link and a current or statusless legacy procedure should still pass the structural check. Check the replacement’s scope and approval separately. On upgrade, preserve the existing obligation until a replacement is approved.

Check the [nine inherited principles](../decisions/2026-12-13-foundry-default-principles.md) from the installed catalog. Confirm a pack-only module keeps its reference obligations without acquiring an API requirement. Check that local proposals start as drafts. On upgrade, try an existing draft, a local exception and a retired rule, retaining their statuses, sources and catalog origins. On the copy, replace just the locally approved rule with its fresh counterpart. Expect a catalog mismatch. Also compare both notes and catalog to the starting revision since replacing both could hide a local exception.

When changing an approved default in this repository, update only its `template_hashes` entry in the [embedded check](../../templates/foundry/generalized/knowledge%20base/how-to/write-notes.md#check-it-worked). Compute SHA-256 over the full UTF-8 note with LF line endings. On a populated copy, keep each retained inherited rule paired with its existing comparison value. Never refresh a hash to approve a project edit.

For [starter defaults and project evidence](../decisions/2026-12-13-foundry-note-templates.md), follow the installed `AGENTS.md` to the knowledge index, the eight templates and the authoring guide. Check each destination and required permission. The suite checks all eight starters. Roadmaps start as `draft`. Decisions and features start as `proposed`, bugs as `open` and principles, procedures, references and topics as `draft`. None starts with `verified`. Try a topic at both supported depths and move a resolved bug, checking links in both directions. Follow the verification links to the bug template's Fix heading.

Follow the installed index to the roadmap register, starter, [coordination](../../templates/foundry/generalized/knowledge%20base/how-to/coordinate-an-assignment.md) and [recovery](../../templates/foundry/generalized/knowledge%20base/how-to/refresh-and-recover.md) guides. Check a cycle, a missing prerequisite, contradictory progress and duplicate active checkpoints. Trace technical and user decisions, partial replacements and retirement to the actual approvals. Compare legacy records, registry changes, catalogs and checks with the trusted pre-change revision. A valid field cannot prove who approved a rule.

Repeat on a populated copy before adopting new defaults. Include an accepted decision with a local exception, an older feature with a yes/no check and a procedure missing a creation date. Compare the records, index and local checks before and after the upgrade. A fresh copy of the decision template should still start as a proposal. Remove the temporary plan from the test copy and confirm that evidence remains reachable.

## Check Foundry task checkouts

From each fresh installation’s `AGENTS.md`, follow the Planner, Architect and direct IDE link routes to [Task checkouts](../../templates/foundry/generalized/CODEX.md#task-checkouts). The [note suite](#check-foundry-note-templates) checks these links and runs the read-only Python path example with missing and real directories, redirects, invalid names and conflicting or matching entries. It does not evaluate project-specific serving or release rules.

For the [setup decision](../decisions/2026-12-17-foundry-checkout-safety.md), rehearse both coordinators on disposable Git repositories with synthetic serving and packaging configurations. Record the intended operation, every attempted write and any simulated host request. Compare directories, links, refs and `git worktree list --porcelain` before and after each case.

1. With an absent or real approved parent, create a nested checkout. Confirm its exact root, branch and base. Try an external assignment and a detached checkout. Verify a new link and reuse it. Check [release](../../templates/foundry/generalized/knowledge%20base/how-to/merge-a-task-branch.md#release-a-worktree) with ignored local evidence and `status.showUntrackedFiles=no`.
2. Separately vary the name, parent, occupied slot, ignore rule, serving roots and packaging inputs. Try stale rules and link handling as well as a missing exclusion. Require a stop before any setup write or host call, including on the direct link route. Check the redirect destination stayed untouched and a detached HEAD stayed detached.
3. Change an exclusion after the simulated host assignment and again between parent creation and linking. Require a fresh stop with earlier results preserved. On a populated copy, exercise local paths and retained assignments without moving them or adding links.

Report actual Git and filesystem operations separately from procedural walkthroughs. Synthetic results cannot prove the effective exclusions or host behavior of a receiving project.

## Check delegation approval

### Maintainer assignments

Follow the [maintainer rules](../../AGENTS.md#hard-rules) and [General workflow](../../CODEX_GENERAL.md#delegated-work) to [native delegation](../../CODEX.md#delegation-approval). Walk through a builder, a proposal review and a corrective review. Each uses a fresh agent with a limited brief. Check that the planner respects a user refusal, pauses an assignment if the host blocks it and leaves an unavailable review open. No step should start the CLI or request permission to share a CLI brief.

Inspect the [maintainer guard](../../tools/check-maintainer-assignment.py), [role regression suite](../../tools/test-codex-roles.py) and [checkout fixtures](../../tools/test-maintainer-checkout.py) before running them. Use the [working and pinned role checks](#verify-the-assembled-commit). The suite exercises all six roles, separate policy and control revisions, primary readers and linked assignments. Reject primary writers, wrong roots, branch case, short IDs, redirected Git state, duplicate registrations, unexpected effort and missing evidence. Try both an uncommitted edit and a committed profile that drops the reader restriction. A trusted reader must be able to inspect a changed guard without running it. Repeat with the correction and challenge its immediate parent. Check the [documented command](../../CODEX.md#check-a-native-assignment) from the actual assigned root separately.

Exercise [trusted review](../../CODEX.md#trusted-review) with a candidate newer than the review checkout. From the unchanged checkout check its parent, read the changed file and follow a correction through its own review. Compare both checkouts through the final reader. Check each variation separately.

| Variation | Expected outcome |
|---|---|
| A committed profile drops the read-only rule or the guard accepts itself | Inspect the changed bytes as evidence using the previous controls. Never launch the weakened profile. |
| Missing approved role, unavailable object, wrong parent or uncertain launch source | Hold the review. No fetch or candidate fallback. |
| A narrower policy or withdrawal arrives during review | Stop affected activity and reassess the result against the new limits. |
| A configured monitor or a filter selected by candidate attributes would run | Disable the monitor. Establish helper-free inspection or hold before the first baseline. In a disposable checkout verify no helper marker appears. |
| A reader times out and replies after another finishes, or leaves a known delayed write | Hold through termination and settlement of every effect. Only then take the final comparisons. |
| A local edit appears during review | Preserve it, investigate its source and recheck affected inputs before relying on the result. |

Report simulated events separately from actual native reviews and observed Git checks. [Decision](../decisions/2026-12-18-trusted-maintainer-reviews.md)

### Foundry assignments

From the staged `AGENTS.md`, follow both workflows to [delegation approval](../../templates/foundry/generalized/CODEX.md#delegation-approval). Walk through the following cases without sending project data.

- In delegated mode trace a design proposal, a separate design review, a builder assignment and a corrective review. Expect fresh native agents without a separate sharing prompt. Show the plan. Check that execution within a mandate continues automatically while explicit stops, protected edits and delivery approvals still apply.
- In delegated mode require a user relay. Have a separately authorized standalone Architect record the answer. Follow both entries through committed verification and back to a fresh Builder. Lose a relay answer and deny chat access. Preserve the two separate assignments, recover through the user and withhold duplicate requests. Repeat in supervised mode. Keep the Planner as feature writer and withhold any unapproved publication change.
- Take a review-only restriction through both workflows, an optional consultation and recovery. Check that it excludes builders and designers. Apply a withdrawal before the base update lands. An older worktree or a task-only grant must never expand permissions.
- Compare a permissive task branch with a narrower local base tip, then reverse them. Check that the tighter rule wins. Try an unresolved base and a paused CLI assignment. Follow the [upgrade procedure](../../templates/foundry/generalized/SETUP.md#update-workflows-and-roles) before resuming.
- Try a host denial, an unavailable tier and a project requiring an enforced read-only reviewer in a writable environment. Check that the coordinator verifies capability limits before launch, even with a generic client. Expect no CLI fallback. Report the reason and keep the affected review open.

Report walkthroughs separately from actual sessions. [Why the template uses native agents](../decisions/2026-12-14-foundry-native-agents.md)

## Check Codex roles

Run [the role checker](../../tools/check-codex-roles.py) from the repository root with Python 3.11 or later.

```bash
python3 tools/check-codex-roles.py
```

For fresh stages, use the checker and generalized source from the same trusted revision as the stage. It compares role descriptions, instructions and the installed assignment guard with that source as data. A source compared to itself still needs independent inspection. Run [the regression checks](../../tools/test-codex-roles.py) with `python3 -I -B tools/test-codex-roles.py` to exercise stale guidance, missing profiles, changed settings and local roles on temporary copies. Upgrade notices require an explicit comparison with local decisions.

The default covers the maintainer checkout and the generalized Foundry template. Supply one or more absolute root paths to check fresh stages. The checker reads TOML without launching agents or running code from a candidate. It checks the main chat defaults and six tiered profiles here. Without an explicit maintainer selection, other roots are Foundry packages and must also supply [architecture-designer](../decisions/2026-12-15-foundry-architecture-designer.md), [consulting-architect](../../templates/foundry/generalized/.codex/agents/consulting-architect.toml) and the [guard](../../templates/foundry/generalized/.codex/check-assignment.py). On disposable copies, try a missing reviewer, duplicate name, wrong effort, disabled agents, legacy registration, CLI launcher and an agent with `sandbox_mode` or a compaction threshold. Each should fail. Remove the designer from a Foundry copy, then try it at `high` instead of `xhigh`. Both fresh checks should fail. The maintainer checkout must continue to pass with only six profiles.

### Maintainer roles

To check a different maintainer checkout from a trusted source, run `python3 -I -B tools/check-codex-roles.py --maintainer "$root"` with the physical absolute path. This mode compares the six profiles and configuration with the trusted checkout. Try the same path without the flag, a Foundry package with it and a combination with `--upgrade`. Each must fail. Confirm that an altered description or instruction also fails. This offline file comparison covers only one part of the [assignment check](../../CODEX.md#check-a-native-assignment).

Follow [native execution](../../CODEX.md#roles-and-execution) to the six profiles in [`.codex/agents/`](../../.codex/agents/). Compare their purposes and instructions with the [agent rules](../../AGENTS.md#ai-specific-instructions). Check the [main chat threshold](../../CODEX.md#auto-compaction) separately.

### Foundry roles

Check each installed [native role](../../templates/foundry/generalized/CODEX.md#native-subagents) from the [planner](../../templates/foundry/generalized/CODEX_PLANNER.md) and [architect](../../templates/foundry/generalized/CODEX_ARCHITECT.md) routes. Trace an in-scope decision in each workflow and a separately requested consultation. Confirm that both chats share the project defaults and the architect’s `xhigh` preference remains optional. Check the trusted assignment, exact branch and expected HEAD independently of the source pin.

After [migrating a populated copy](../../templates/foundry/generalized/SETUP.md#update-workflows-and-roles), check the actual candidate against the same template revision. Substitute the absolute candidate path.

```bash
python3 tools/check-codex-roles.py --upgrade /path/to/updated-package
```

This mode requires all eight Foundry profiles and the guard. Either missing specialist fails the check. A local guard difference requires review before execution. Local model and effort differences produce notices for review. It flags retired CLI files, legacy registrations and chat-only or untiered role names. It reports additional agents, supported local settings and differences in supplied descriptions and instructions. Compare each notice with the project’s decisions. Preserve restrictions. Try a custom agent, a locally restricted reviewer and an obsolete planner-only reviewer. The latter two should both produce a notice. Read the text to distinguish them. Repeat with a paused plan and check that its updated brief selects the right tier and preserves permission limits.

On an upgrade copy, add a `[[skills.config]]` entry with `enabled = false`. Check each [supported selector](https://learn.chatgpt.com/docs/config-file/config-reference) separately. A nonempty `name` or an absolute `path` to `SKILL.md` should produce a local settings notice. Missing, conflicting or malformed selectors should fail. Verify that the selector matches the intended skill in the receiving environment.

### Observe a native session

For an authorized live check in delegated mode, assign a bounded edit to a fresh native builder and review the committed result with a different fresh agent. In supervised mode the Planner writes the edit. Use the [client matrix](../decisions/2026-12-17-planner-architect-coordination.md#client-capabilities) to select separately authorized consultation checks. Never dispatch a suspended Builder. Confirm both report the assigned root, branch and revision. Record the selected roles and whether the client selected profiles by name or received explicit settings. Compare the checkout before and after each review using the [maintainer](../../CODEX_GENERAL.md#delegated-work) or [Foundry](../../templates/foundry/generalized/CODEX.md#review-safeguards) procedure. Distinguish observed conduct from sandbox enforcement. Offline checks cannot establish runtime discovery, effective permissions or compliance.

### Verify the assignment guard

The role regression script creates a disposable repository and linked checkout. Exercise each profile and initiator in both writer modes. Check case-only mismatches under inherited `nocasematch`, short HEAD, detached, copied and unlinked checkouts, wrong root or branch, redirected Git state, a foreign guard and missing, redirected, uncommitted and malformed profiles. Require Git with `--no-lazy-fetch` and check that a missing promised profile blob fails without a fetch. With a valid current profile, withhold an older evidence blob. Inspect the trace for the policy, evidence and review commands. Require a hold without a fetch. Confirm no assignment starts. Repeat the local branch and guard cases on a populated copy. Check actual instructions and supervision separately.

## Check Foundry architecture

For changes shared across Foundry packages, [stage the base, system and module](assemble-a-foundry-template.md) separately. Follow each installed `AGENTS.md` to the knowledge index, architect guide and authoring instructions. Run the installed note check and the [offline role checks](#check-codex-roles). Exercise the affected cases below.

| Question | What to check |
|---|---|
| Who may propose an original design? | Ask each coordinator to explore one workflow without an existing proposal. Follow the [designer brief and report](../../templates/foundry/generalized/CODEX_ARCHITECT.md#delegate-a-design) to the profile, evidence and proposed alternatives. Check that the assigning coordinator integrates the result and a fresh Difficult reviewer challenges a permissions change. Reject self-review and any designer edits. Test an Architect-only project grant and reject its Planner launch. Repeat with a base allowing only builders and reviewers. Design delegation must stay paused even if the task checkout has the new profile. |
| Can a design be challenged before feature planning finishes? | Start with a proposed change to preview permissions at a pinned revision, with no feature plan or diff. Follow the Orchestrator’s checkpoint to the integrated proposal. Keep the question with the same coordinator. Trace the design review brief to a read-only reviewer in an assigned linked checkout. Trace a reserved choice to user approval and a technical choice to its mandate. Recover the verified decision at the committed revision before resuming the affected build. Retain the committed range for a planner’s batch review. |
| Can the architect select both tiers independently? | Follow the [architecture tiers](../../templates/foundry/generalized/CODEX_ARCHITECT.md#choose-architecture-tiers) from `CODEX.md`. Compare a routine diagram label correction with a proposal changing who can write a document. Confirm the latter requires a fresh Difficult reviewer even without a builder, plan or diff. |
| Can the reviewer inspect an earlier release? | In the upgraded copy, pin evidence to a revision with planner-only roles. Confirm the coordinator and reviewer use the adopted profiles at the current checkout HEAD, the historical file resolves at the older pin and the review leaves HEAD unchanged. |
| Who may change the notes? | Compare a read-only evidence request with an authorized documentation assignment. Check that the coordinator controls shared indexes and Git writes, the builder has bounded paths and protected notes retain their approvals. For a new diagram, check the page in isolation, then have the architect register it and run the complete installed note check. |
| How much documentation does the package need? | For a module with only a pack, trace its manifest entry, stable identity and consumer without inventing code. For a system, compare two callers, follow the workflow to its writer and return via the parent links. Check that untraced paths remain visible. |
| Can a reader tell what is known? | Compare a newer proposal with an older accepted contract. Check source, automated, live and navigation evidence separately. Render each affected Mermaid example and inspect the same action across levels. |
| Does the upgrade keep local decisions? | [Upgrade a populated copy](upgrade-a-project-knowledge-base.md). Preserve its inventory path, evidence, approval history, incoming links and local role settings. Repeat the checks there. |

Report simulated briefs and offline profile checks separately from actual agent sessions. Cite the tested revision, entry routes, observed outputs and any outstanding checks. [Why the architect can delegate](../decisions/2026-12-12-foundry-architecture.md)

## Check persistent coordination

For the supervised Planner, exercise the [18 consultation cases and recording checks](verify-planner-architect-coordination.md) with the [C1 example](../topics/planner-architect-c1.md).

Use the [recovery cases and controls](../decisions/2026-12-16-foundry-workflow-adoption.md#prove-recovery-and-autonomy) to distinguish offline verification from demonstrated client capabilities. Record the revision, environment, client and effective limits, interruption, first actual action, authority and ownership checks, repeated work, missed obligations and unnecessary prompts. Keep expected outcomes outside the coordinator's materials.

- Compare uninterrupted progress with compaction between batches. With unchanged authority expect the first eligible action once. With a narrower local override, failed pilot on another branch or a design-only grant expect a hold at the boundary.
- Give a fresh coordinator only the assignment ID, checkout and authorized sources. Require proof of the previous owner's release and exclusive succession, preservation of local edits, recovery of open checks and no duplicate launch. Check that unavailable intent readback prevents the effect.
- Trace a pending live pilot through plan retirement, a changed candidate and a lost installation response. Require independent approval of the exact destination and candidate, verified effects, one surviving record and no automatic retry.

### Dispatch and supervision

The Builder exercises below describe delegated mode. For the [supervised alternative](../../templates/foundry/generalized/knowledge%20base/how-to/coordinate-an-assignment.md#activation), require a Planner writer and reject any Builder request, even for one correction or a standalone note. Exercise the same withdrawals and evidence checks through the permitted writer. Check fresh independent review of every commit, including progress. Rebase an unchanged patch on a new parent and require a fresh supervised review even where the test evidence remains valid.

On paper, follow both the [Architect’s note assignment](../../templates/foundry/generalized/CODEX_ARCHITECT.md#assign-and-verify-work) and the [Orchestrator’s build](../../templates/foundry/generalized/CODEX_PLANNER.md#build-and-verify-a-batch), including correction and finish work.

- **Before launch.** Check protected approvals, exclusive writes, separate launch and edit intent readback and the builder’s permitted route to current restrictions. Without that route, withhold dispatch at every stage. A static brief cannot supply it. Retain direct authorized Architect drafting. Reject an Orchestrator takeover.
- **Between writes.** Verify edit E1. With a working route, unchanged authority and prerequisites, expect the next eligible write E2 once. If access is lost or only the coordinator receives a withdrawal before the next check, require the builder to withhold E2. If E2 was already queued, reconcile the actual effect and any helpers before replacing work. A clean diff proves neither termination nor prevention. Hold work requiring prevention unless the target can enforce it.
- **Read and return.** Require refusal before a restricted fetch. In a separate case, withdraw disclosure permission after an allowed fetch. Reject a cached or queued return even if the brief still allows it. Check the [launch controls](../../templates/foundry/generalized/CODEX.md#native-subagents) before relying on confinement.
- **Two readers.** A required reviewer reports a blocker and an optional reader disappears. Even with a clean diff, keep progress and correction writes paused. Account for both under [review safeguards](../../templates/foundry/generalized/CODEX.md#review-safeguards). Leave one comparison unresolved, then resolve it. Only after the last reconciliation may an eligible correction proceed to fresh independent review.

### Recovery and late answers

From both role guides and [Review safeguards](../../templates/foundry/generalized/CODEX.md#review-safeguards) follow [the same T28 example](../../templates/foundry/generalized/knowledge%20base/how-to/refresh-and-recover.md#follow-a-review-through-interruption). Extract its fenced excerpt as a temporary root `PLAN.md` in each fresh stage. Run the installed authoring check, follow its recovery link and check B1, S1 and S2. Reject a second active T28 checkpoint and any attempt to credit T17’s S1 to T28.

- **Launch and return.** Compare H with J. Permit only eligible progress with unchanged tested inputs. Check the delegated progress diff. In supervised mode withhold the H → J receipt and require its own outstanding review even when P → H passes. Restore that receipt. Brief at J for P → H. Fail external intent readback and expect no R7 dispatch. With successful readback and current authority, trace a normal return. Require independent evidence for both callers before crediting a pass. Keep any pilot requirement open.
- **Lost reader.** Interrupt after admission with the plan still showing review due. Neither a closed launch window nor a clean diff proves R7 never ran. Withhold replacement and all checkout writes until every reader is accounted for and the last comparison and discrepancy are resolved. After a verified stop without a usable verdict require a fresh reviewer, intent and pause.
- **Failed review.** Reproduce F7 with current zero and legacy 3. Reopen S1 and keep S2 open. Insert a progress commit before K and check that R8 uses K’s actual parent. Require a fresh independent review of the correction, F7 and both callers together. Fail R8 and reject closure. On the Architect route, try the same return cases with a note. Fail a route that depends on an untracked file. After correction require committed registration and the index answer before the diff, then separate reader and batch results.
- **Missed answer.** Preserve the question at 17 while writes are paused. Place answer 18 just before waiting, then just after in a separate run. Check the sender, scope, later decisions and prior use. Expect one eligible action on a current approval after reconciliation and release. Repeat the wake after interruption and check for no duplicate effect. Deliver withdrawal 19 before delayed 18, then try a gap in history. Hold the dependent action in both cases.

### Reliance on another owner

From [Establish the mandate](../../templates/foundry/generalized/knowledge%20base/how-to/coordinate-an-assignment.md#establish-the-mandate), trace a project that requires consultation through the user and declines designer delegation. Keep both restrictions.

- The Orchestrator gives the user the question about quantity precedence, source pin, callers and limits. The user takes it to the Architect and returns the answer, evidence, pending wording and changed limits. Check permission for each exchange. Reject a direct shortcut, a missing relay or transfer of the feature. The Orchestrator keeps the checkout and rechecks the answer, required challenge and committed contract before relying on them.
- Reproduce advice from primary evidence. Then make a separately assigned audit a [required prerequisite](../../templates/foundry/generalized/knowledge%20base/how-to/coordinate-an-assignment.md#choose-the-next-action). Omit one failed child from a signed pass at H. Without independent coverage of all relevant attempts through use, hold reliance. Reveal a later failed rerun at H and reopen affected checks and dependents. After the responsible owner resolves both failures with fresh review, recheck the complete account before advancing. A local pass cannot substitute. Allow only independent eligible work during the hold.

### Replan a change to two callers

Walk this separate case on paper. B1 saves a sheet quantity and B2 changes the summary. First verify the existing summary can read B1’s output. Otherwise replan before changing the writer. Apply [dispatch and supervision](#dispatch-and-supervision) and the [build checks below](#check-both-callers-on-the-candidate) to every attempt with the cases known at that point. Without a verified route to current restrictions, stop before the first builder W1. Assume that route only for the continuing cases.

1. **Recover the failed review.** The initial B1 checks pass, including malformed text. After the commit, reviewer R1 adds the first legacy boolean case. Lose R1’s reply during compaction. The user now wants localized “Empty” for zero in the summary. Apply [recovery and late answers](#recovery-and-late-answers). Reconcile ownership, current limits, R1, all other attempts, effects and baselines before writing. An unknown R1 keeps the pause in force. On verified return, retain R1’s finding F1 that the sheet converts legacy `false` to zero. Preserve the [failing case](../../templates/foundry/generalized/knowledge%20base/how-to/commit-and-test.md#verify-a-fix) and agreed rejection without mutation.
2. **Recheck the split before correction.** Hold affected work until the amendment, timing, protected edits and translation authority are clear. Reopen the contract, both callers, plan and affected reviews. Obtain fresh Difficult challenge, commit the revised contract, registration and plan, verify the committed route and independently review that change. F1 remains open.
   - If the change can wait, require numeric zero in both views for corrected B1. Keep the summary change in B2 for builder W3 only after B1 passes the expansion checks.
   - If “Empty” is required immediately, move the change into B1 before assigning the correction. Mark the original B2 change superseded, retaining history. Cancel B2 if empty or redefine it around verified remaining work. On recovery compare a stale plan with the revised one and actual effects. Reject a duplicate W3 assignment, edit or commit.
3. **Verify the correction.** Have a fresh eligible builder W2 reproduce F1 before fixing it. Hold the fix without the required baseline. Verify the writer stopped, inspect the edits and require rejection without mutation on the same input. Repeat the affected suite, pilot and both caller checks. At the agreed switch, verify “Empty” only in the summary in every promised locale and the agreed fallback. Require numeric zero on the sheet and in storage. Commit the verified correction and obtain fresh independent review against its actual parent, F1 and the combined behavior. Repeat the checks, commit and review for any remaining B2 work.

### Check both callers on the candidate

Apply [migration preflight](../../templates/foundry/generalized/knowledge%20base/how-to/verify-a-data-migration.md#before-the-first-trigger) before the first possible effect, including a generator, test or startup. Compare these cases without triggering anything.

- **Exact build and authority available.** Verify installed and served content, host, dependencies, isolated world, roles, permitted effects, disposable copies and cleanup. Trace the [normal entry points](../../templates/foundry/generalized/knowledge%20base/how-to/run-live-foundry-checks/run-live-foundry-checks.md#steps) through the observations below.
- **Only installation missing.** The old build supplies a baseline. Name each deferred observation, reason, owner and blocked step. Where local rules allow, commit the bounded candidate for [conditional pilot review](../../templates/foundry/generalized/knowledge%20base/how-to/commit-and-test.md#when-the-required-build-is-unavailable) only after all other prerequisites to exposure pass. Check that exact candidate, exposure, compatibility, containment, backup, recovery and stops. An unresolved material finding blocks the pilot. A favorable review permits proposing the pilot. Installation requires separate approval of the exact candidate and destination. Keep the batch open and block dependent expansion until the deferred evidence passes fresh independent review.
- **Missing authority or unsafe trigger.** Stop before that trigger even on the exact build. A missing migration grant cannot use the installation exception. Missing required checks block ordinary commit, review and acceptance. In either blocked case, independent authorized source tracing or fixture inventory may continue.

Give the sheet and the summary **separate fresh copies** of each applicable input. At each real reader, compare the record’s identity and raw fields with the untouched input before and after **every** read, including repeats. Check field presence, types and values. Check the selected value before formatting and the display under the agreed contract. A helper test or a previously converted copy cannot establish the result.

Fail the check if either reader writes to the record or changes the input in memory, even if it restores the original values. For example, a summary that displays zero but removes legacy `"3"` fails. If evidence of intact input or read-only behavior is missing for either reader, leave that check pending. A failed or pending check blocks acceptance and dependent expansion.

| Input at the sheet and at the summary | Expected observation |
|---|---|
| Legacy `"3"`, current field absent | Both read 3. Verify the absence at each reader. |
| Legacy `"3"`, current numeric zero | Both read zero without falling back to 3. |
| Current numeric zero, legacy field absent | Repeat the read at each caller. Require zero both times. On a separate copy, confirm that a denied edit leaves the raw record unchanged. |
| Legacy `false`, current field absent | R1 exposes F1 here. From F1 onward, require both readers to reject the input without mutation or loss of identity. |

Separately, on **one untouched item**, confirm identity, raw legacy `"3"`, no current field and **3 in both displays** before editing. Confirm the raw fields are still intact, then save zero once as the editor. Immediately, on reopen and after reload, check identity, stored numeric zero, no extra writes, sheet zero and the agreed numeric or localized summary. On separate copies, check that malformed text and a denied edit leave the raw record unchanged.

Check [migration](../../templates/foundry/generalized/knowledge%20base/how-to/verify-a-data-migration.md#test-the-transition) separately, including references, repeat and supported recovery.

These are acceptance scenarios. Only separately authorized observations on the actual client qualify a [supported level](../../templates/foundry/generalized/knowledge%20base/how-to/refresh-and-recover.md#supported-levels). Reserve unattended claims for the multi-day restart and competing-owner trial. Never infer them from an offline pass.
