# Set up the generalized package base

Use this base on its own for a Foundry package that needs the common agent instructions, Codex roles and starter knowledge records. Begin with [Prepare a fresh stage](../../../knowledge/how-to/assemble-a-foundry-template.md#prepare-a-fresh-stage).

```bash
stage_package
```

## Verify the stage

Open the staged [agent instructions](AGENTS.md). Follow the knowledge index to shared gotchas and note templates. Run the check in the staged [authoring guide](knowledge%20base/how-to/write-notes.md#check-it-worked) from the staging root.

From [CODEX.md](CODEX.md), follow the [Planner](CODEX_PLANNER.md) and [Architect](CODEX_ARCHITECT.md) routes and the delegated instructions. Confirm the user carries the [manual handoff](AGENTS.md#hard-rules) both ways. With Python 3.11 or later and `codex` on `PATH`, run `python3 .codex/run-role.py --help` in the stage. Expect three builder and three reviewer tiers. Compare their profiles with [the role table](CODEX.md#models-and-auto-compaction). These checks require no delegate launch.

## First use

[Verify the stage](#verify-the-stage) before installing it. For an existing package, use the [upgrade steps](#upgrade-an-existing-package). For a new package, install the verified stage beside the manifest, including hidden files. Complete the [project settings](AGENTS.md#what-this-is) in the installed `AGENTS.md` with the operator.

1. **Package and Languages.** Record the package ID and other manifest details in the [package map](knowledge%20base/architecture/current-system-map.md). Confirm the working language and supported locales.
2. **[Commands](AGENTS.md#commands).** Replace placeholders with the project’s setup, test, lint and build commands or procedures. Mark a check inapplicable only if the project has no corresponding tool or artifact.
3. **Delivery.** Record the approved local base branch, what Foundry loads, its installed location and the server base URL. Document how to [verify the served revision](knowledge%20base/how-to/deploy-to-live.md#check-it-worked) and match any build identifier to its source revision. Obtain user approval before updating an installation.
4. **Test environment.** Record the approved world, host system, test roles and, for modules, the module ID to enable. If the world, roles or served build cannot be confirmed, mark the affected [live check](knowledge%20base/how-to/run-live-foundry-checks/run-live-foundry-checks.md#steps) Pending with the reason and stop before that case.
5. **Delegation.** [Set the sharing scope](#set-delegation-scope) with the project user. A missing setting grants no permission.

[Review project principles](#review-project-principles) and [initialize architecture](#initialize-architecture). Commit the knowledge base in the package repository.

## Set delegation scope

Review [delegation approval](CODEX.md#delegation-approval) with the project user during setup. In [project settings](AGENTS.md#what-this-is), record their choice and limits. A single approval can cover builders, reviewers and corrections across assigned tasks on the same confirmed OpenAI account and workspace. Installing the template alone grants no sharing permission.

## Review project principles

From the installed `AGENTS.md`, follow the [inherited defaults](knowledge%20base/principles/_overview.md#inherited-defaults). For a fresh installation, verify that all nine supplied notes and their catalog rows are active. Apply each rule when its scope matches. New local proposals start as drafts. Follow [adoption and revision](knowledge%20base/principles/_overview.md#adopt-or-revise-a-principle) for exceptions and local changes.

## Initialize architecture

Keep `architecture/`, `how-to/architecture/` and `principles/` together under `knowledge base/`, including when restoring a [snapshot](../../../knowledge/how-to/render-a-knowledge-base-snapshot.md). Start from the [package map](knowledge%20base/architecture/current-system-map.md) and follow [Author architecture notes](knowledge%20base/how-to/architecture/author-architecture-notes.md) for the first trace or proposed boundary.

## Upgrade an existing package

[Verify the stage](#verify-the-stage) and follow the [upgrade procedure](../../../knowledge/how-to/upgrade-a-project-knowledge-base.md) on a copy first. Preserve project facts, commands, approvals, notes and intentional overrides. Match **Delivery** and **Delegation** to the local field names and use those names in the [approval instructions](CODEX.md#delegation-approval). Add `/.worktree/` alongside existing root ignore rules if missing.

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

1. Adopt the four entry files together. Reconcile [delegation scope](#set-delegation-scope) with existing approvals and withdrawals. Preserve stricter local restrictions and task-only permissions. Never promote them to standing authorization during an upgrade. For existing standing grants, [update the instructions given to returning coordinators](CODEX.md#handoffs-and-host-approvals) even when their worktrees keep older files. Merge local planner and architect procedures into the corresponding workflow. Update links to moved sections. Check active plans and briefs for the manual handoff. Migrate any native or untiered builder and reviewer assignments to the [tiered CLI commands](CODEX.md#codex-cli).
2. Inventory callers of `.codex/roles/architect.config.toml` and any local `planner` profile. Both names are reserved for chats. For a custom delegate using either name, agree on a new name with the operator and update its callers. For a coordinator, replace CLI calls with a user handoff or standalone chat. Preserve local instructions in the corresponding workflow. Check model, effort, compaction and sandbox settings against the [project defaults](CODEX.md#models-and-auto-compaction) and actual chat permissions. Resolve differences with the operator and verify stricter controls still apply before retiring the old profiles.
3. Adopt the launcher and six builder and reviewer profiles together. Compare local instructions under `.codex/agents/` with the corresponding `.codex/roles/<role>.config.toml` files. Preserve approved delegate names and callers except for agreed renames. Carry forward each local delegate’s `developer_instructions`, model, effort, compaction and explicit `read-only` or `workspace-write` sandbox. Resolve incompatible settings with the operator before switching launchers.
4. Before retiring obsolete roles, check each active caller against the new launcher on the copy. Verify the selected role, tier and permissions. Include paused plans and briefs that will resume after the upgrade. Retire the six superseded template files `.codex/agents/{builder,reviewer}-{routine,standard,difficult}.toml` and any legacy `.codex/agents/reviewer.toml` and `.codex/roles/reviewer.config.toml`. Retire migrated custom agent definitions and their `[agents.<name>]` registrations in `.codex/config.toml` after checking their replacements. Preserve unrelated files. Resolve conflicts with local decisions before removing customized roles.
5. Reconcile [architecture assignments](CODEX_ARCHITECT.md#delegate-architecture-work) with local approvals. Keep stricter local branch, worktree and sandbox rules. Check that the architect can request an independent review of a proposal before a feature plan exists, while a planner’s reviewer still requires a committed range. Confirm the receiving project distinguishes accepted decisions from newer proposals.
6. Match architecture notes by purpose. Retain the local workflow inventory, recorded approvals, source pins, evidence and links. Use the Level 3 index to reach that inventory. Preserve incoming links to existing headings when consolidating guidance. Register the authoring and design review procedures in the installed index or overview and verify all affected reader routes.
7. Update the knowledge checks to cover both new workflows and remove obsolete mode guidance. Repeat the navigation and knowledge checks. From the template repository, run the [offline role checker](../../../knowledge/how-to/verify-a-knowledge-base-change.md#check-codex-roles) on the trusted fresh stage and with `--upgrade` on the actual trusted candidate. Check the reported settings against local decisions and confirm that each retained command selects the intended role. Verify that `planner` and `architect` are rejected by the CLI. Inspect the instructions for outdated branch restrictions. Launcher help lists names only.
