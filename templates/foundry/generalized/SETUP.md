# Set up the generalized package base

Use this base on its own for a Foundry package that needs the common agent instructions, Codex roles and starter knowledge records. Begin with [Prepare a fresh stage](../../../knowledge/how-to/assemble-a-foundry-template.md#prepare-a-fresh-stage).

```bash
stage_package
```

## Verify the stage

Open the staged [agent instructions](AGENTS.md). Follow the knowledge index to shared gotchas and note templates. Run the check in the staged [authoring guide](knowledge%20base/how-to/write-notes.md#check-it-worked) from the staging root.

From [CODEX.md](CODEX.md), follow the [Planner](CODEX_PLANNER.md) and [Architect](CODEX_ARCHITECT.md) routes and the delegated instructions. Confirm the user carries the [manual handoff](AGENTS.md#hard-rules) both ways. Follow [native subagents](CODEX.md#native-subagents) to all seven profiles in `.codex/agents/`. Verify that only the main architect can request an original proposal from [architecture-designer](CODEX_ARCHITECT.md#delegate-a-design). Check each assignment against the installed workflow and [chat defaults](CODEX.md#models-and-auto-compaction). From the template checkout, run `python3 tools/check-codex-roles.py "$stage"` with Python 3.11 or later. This offline check requires no delegate launch.

Follow [task checkouts](CODEX.md#task-checkouts) from both workflows. Check that the stage includes `/.worktree/` in `.gitignore`. On a disposable copy, verify a new external link, reuse of a matching link, refusal to overwrite a conflict and [cleanup after release](knowledge%20base/how-to/merge-a-task-branch.md#release-a-worktree). Set `status.showUntrackedFiles=no` on the copy and confirm the release check still shows an ignored file and an ignored directory containing local evidence.

## First use

[Verify the stage](#verify-the-stage) before installing it. For an existing package, use the [upgrade steps](#upgrade-an-existing-package). For a new package, install the verified stage beside the manifest, including hidden files. Complete the [project settings](AGENTS.md#what-this-is) in the installed `AGENTS.md` with the operator.

1. **Package and Languages.** Record the package ID and other manifest details in the [package map](knowledge%20base/architecture/current-system-map.md). Confirm the working language and supported locales.
2. **[Commands](AGENTS.md#commands).** Replace placeholders with the project’s setup, test, lint and build commands or procedures. Mark a check inapplicable only if the project has no corresponding tool or artifact.
3. **Delivery.** Record the approved local base branch, what Foundry loads, its installed location and the server base URL. Confirm the local worktree directory and its links stay out of served content and release packages. Document how to [verify the served revision](knowledge%20base/how-to/deploy-to-live.md#check-it-worked) and match any build identifier to its source revision. Obtain user approval before updating an installation.
4. **Test environment.** Record the approved world, host system, test roles and, for modules, the module ID to enable. If the world, roles or served build cannot be confirmed, mark the affected [live check](knowledge%20base/how-to/run-live-foundry-checks/run-live-foundry-checks.md#steps) Pending with the reason and stop before that case.
5. **Delegation.** [Check the native workflow](#set-delegation-scope) and record local restrictions.

[Review project principles](#review-project-principles) and [initialize architecture](#initialize-architecture). Commit the knowledge base in the package repository.

## Set delegation scope

Use a trusted project in a Codex client that supports fresh native subagents. Review [delegation approval](CODEX.md#delegation-approval) and record any narrower limits under **Delegation** in [project settings](AGENTS.md#what-this-is). Check the approved base branch, the available roles and the parent’s permissions before first use. Neither chat needs a CLI launcher.

## Review project principles

From the installed `AGENTS.md`, follow the [inherited defaults](knowledge%20base/principles/_overview.md#inherited-defaults). For a fresh installation, verify that all nine supplied notes and their catalog rows are active. Apply each rule when its scope matches. New local proposals start as drafts. Follow [adoption and revision](knowledge%20base/principles/_overview.md#adopt-or-revise-a-principle) for exceptions and local changes.

## Initialize architecture

Keep `architecture/`, `how-to/architecture/` and `principles/` together under `knowledge base/`, including when restoring a [snapshot](../../../knowledge/how-to/render-a-knowledge-base-snapshot.md). Start from the [package map](knowledge%20base/architecture/current-system-map.md) and follow [Author architecture notes](knowledge%20base/how-to/architecture/author-architecture-notes.md) for the first trace or proposed boundary.

## Upgrade an existing package

[Verify the stage](#verify-the-stage) and follow the [upgrade procedure](../../../knowledge/how-to/upgrade-a-project-knowledge-base.md) on a copy first. Preserve project facts, commands, approvals, notes and intentional overrides. Match **Delivery** and **Delegation** to the local field names and use those names in the [approval instructions](CODEX.md#delegation-approval).

Adopt the [worktree rule](AGENTS.md#hard-rules), [link setup](CODEX.md#link-an-external-worktree) and [cleanup](knowledge%20base/how-to/merge-a-task-branch.md#release-a-worktree) together. Preserve the project’s local worktree directory and branch rules. Match the directory in the instructions, root ignore rules, serving exclusions and packaging exclusions. Add `/.worktree/` alongside existing ignore rules for the default directory if missing. Leave existing checkouts and links untouched unless the user requests a backfill.

Apply [note templates](knowledge%20base/INDEX.md#note-templates) to new records. On the populated copy, match existing templates, fields, status meanings, index sections and checks to the [authoring guide](knowledge%20base/how-to/write-notes.md). Preserve local formats, approvals, historical evidence and stricter checks. Reconcile differences before adopting new checks. A new default never changes an existing record's status or verification date. Test both a new note and existing records through the local index.

Preserve the project’s principle notes and catalog entries, including drafts and retired rules. Merge the [inherited defaults](knowledge%20base/principles/_overview.md#inherited-defaults) and adoption guidance into the catalog when adopting the new checker. Verify incoming links to those sections. Offer missing or changed defaults for explicit adoption. Carry forward only previously inherited `template` origins. Treat older three-column rows as `local`. Compare the candidate catalog and notes against the pre-upgrade copy for lost local exceptions, even when a status is unchanged. Record approved changes with their local source and `local` origin. Preserve existing inherited rules together with their matching checks until any replacements are authorized.

Map each current principle to its proposed home before replacing notes or checks. Record its approved scope, source, exceptions and incoming links. Preserve local names and stricter rules. For a split, trace every obligation to its destination. Keep each existing active rule in force until the user approves replacements covering that scope. A new draft cannot carry an existing obligation. Do not copy approval to expanded wording. Follow [adoption and retirement](knowledge%20base/principles/_overview.md#adopt-or-revise-a-principle) for agreed changes. Reconcile local formats and catalog paths with the checker on the copy first. Keep local checks until the candidate preserves those rules and passes.

Check retirement links for advisory gotchas, including pages kept under local names. If a replacement relies on a warning, preserve the history and resolve the obligation with the project owner before adopting the check. Keep example links separate from the [replacement guidance](knowledge%20base/how-to/write-notes.md#check-it-worked).

For earlier versions, compare these responsibilities before moving them.

| Earlier guidance | What to preserve |
|---|---|
| Saved data compatibility and reuse of existing owners | Map any guarantees about original subjects, permissions, retry identity, receipts and partial recovery to [write and recovery](knowledge%20base/principles/authorized-writes-and-safe-retries.md). Keep them in their current home until the project approves the transition. Preserve local [visibility](knowledge%20base/principles/information-visibility.md) and revocation decisions separately. |
| Working and player-facing languages | Trace the working language to [project settings](AGENTS.md#what-this-is) and player-facing commitments to [localization](knowledge%20base/principles/languages.md). |
| Regression evidence | Preserve the [required fix checks](knowledge%20base/how-to/commit-and-test.md#verify-a-fix) even when a project has no active principles. |
| Isolated work and approved deployment | Compare the local rule with [hard rules](AGENTS.md#hard-rules), [merge](knowledge%20base/how-to/merge-a-task-branch.md) and [deployment](knowledge%20base/how-to/deploy-to-live.md), including the exact build and source revision. Keep stricter safeguards. After approved retirement, retain the old note with replacement links and update callers. |

### Update workflows and roles

1. **Inventory the current workflow.** On the populated copy, find the four entry files, handoff guides, active and paused plans, role callers, local profiles, registrations and overrides. Reconcile [delegation scope](#set-delegation-scope) with the project user. Preserve narrower permissions, refusals, withdrawals, branch rules and pending changes. A task-only or CLI grant cannot become general native authorization through an upgrade.
2. **Check the permission change.** Native agents inherit the parent’s permissions. The old CLI reviewer’s `read-only` sandbox and per-role compaction thresholds do not transfer. Compare local controls and [chat defaults](CODEX.md#models-and-auto-compaction). Resolve incompatible settings with the operator before switching. Keep assignments requiring enforced isolation paused until the environment provides it.
3. **Map callers and profiles.** Adopt `AGENTS.md`, `CODEX.md`, both workflow files, the handoff and architect guides and the seven [native profiles](CODEX.md#native-subagents) together. Merge local instructions, approved model and effort settings and supported capability limits. Match model and effort settings in `AGENTS.md` to the adopted profiles. Check both workflows and `CODEX.md` for conflicting launch instructions. Compare existing `.codex/agents/` and `.codex/roles/` files by purpose. Map untiered builders and reviewers to the appropriate tiers. Preserve custom roles and callers under agreed names. Reserve `planner` and `architect` for separate chats and route handoffs through the user.

   When upgrading from six roles, get agreement to extend **Delegation** to `architecture-designer` before enabling it. An existing grant for builders and reviewers alone stays in force until then. Reconcile any same-name local role and any assignment checks with the approved profile. Leave design delegation paused until both the approved base and assigned checkout allow it. The architect can still design directly.
4. **Verify before retirement.** Trace each caller to its replacement, including resumed assignments. Check tier, instructions, permissions and links. After resolving customizations, retire the superseded `.codex/run-role.py`, CLI defaults and profiles, obsolete agent files and legacy `[agents.<name>]` registrations on the copy. Preserve unrelated files. Follow [handoffs](CODEX.md#handoffs-and-host-approvals) to brief returning coordinators before they resume. Leave other tasks’ checkouts untouched.
5. **Exercise both chats.** Trace an [original design question](CODEX_ARCHITECT.md#delegate-a-design) without a feature plan or diff through a read-only proposal, integration by the architect and any required independent review. Confirm that a review-only grant excludes the designer. Check a planner review against a committed range. Verify both observe local restrictions and [review safeguards](CODEX.md#review-safeguards). Confirm a newer proposal leaves an accepted decision in effect.
6. **Preserve architecture evidence.** Match notes by purpose. Keep the local workflow inventory, recorded approvals, source pins, evidence and incoming links. Use the Level 3 index to reach the inventory. Register the authoring and design review procedures and verify the affected routes.
7. **Check the candidate.** Update local knowledge checks for both workflows and repeat the navigation and knowledge checks. From the template checkout, run the [offline role checker](../../../knowledge/how-to/verify-a-knowledge-base-change.md#check-codex-roles) on the fresh stage and with `--upgrade` on the actual candidate. Compare each notice with the project’s decisions. Inspect the instructions for outdated restrictions. Verify the approved settings at the base tip after authorized delivery.
