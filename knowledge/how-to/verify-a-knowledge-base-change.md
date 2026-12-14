# Verify a knowledge-base change

Start with the intended result, the checkout or source revision under test, and the files that changed. Choose each applicable row below. A change to a template’s Codex roles, for example, needs both the installation and role checks.

| Change | Check | Passing result |
|---|---|---|
| Maintainer note or index | Start at the maintainer’s entry point and follow the affected links, including heading fragments. For a move, search for the old path. | The reader can reach the answer or complete the procedure. |
| Distributed template | [Stage the selected template](assemble-a-foundry-template.md) in a fresh directory, including hidden files. Follow the changed route from the package’s `AGENTS.md`. | Links and commands resolve from the receiving project’s layout. [Modify a template](modify-a-template.md) |
| Foundry note templates and authoring | [Check new and populated records](#check-foundry-note-templates) in each layout. | New copies have the intended defaults. Existing approvals and evidence survive. |
| Foundry architecture guidance | [Exercise the architecture workflow](#check-foundry-architecture) from the installed entry points. | The reader can trace a contract, challenge a design and distinguish approval from evidence. |
| Delegation approval | [Trace permissions](#check-delegation-approval) for the affected workflow. | Maintainers use native agents. Foundry CLI assignments respect the project’s own authorization. |
| Codex configuration or role | Run the [role checks](#check-codex-roles) and inspect the instructions and paths in the checkout that uses them. | Each changed role resolves its instructions and points to files present in that checkout. |
| Snapshot | Restore the recorded files and empty directories into a fresh scratch directory. Compare the restored inventory and file contents with the named source. | Paths and contents match the stated scope, and a link between two captured notes still works. [Render a snapshot](render-a-knowledge-base-snapshot.md) |
| Upgrade to an existing project | Inspect the target diff, follow the changed route from its own entry point, and check affected local rules and decisions against the pre-upgrade revision. | The requested change is reachable and every material change to local guidance is accounted for. [Upgrade a project](upgrade-a-project-knowledge-base.md) |

Prefer automation for recurring checks with a clear pass or fail result. Pair each check with any judgment it leaves to a reader. For example, a link checker can confirm that a heading exists. Follow the link yourself to see whether it answers the reader’s question. Record any manual checks still pending.

Report the revision or working copy, the check performed, the result, and any gap. If the branch changes before delivery, repeat checks whose inputs changed. When reusing a result, identify the revision it covered.

## Check Foundry note templates

From the root of a trusted checkout, run `python3 tools/check-note-templates.py`. The [test script](../../tools/check-note-templates.py) executes the embedded Python check in temporary copies of all three layouts. It exercises valid and broken decision histories, metadata, template links and bug locations. Check permissions and the meaning of recorded evidence manually.

Before adding project records, the suite follows links from both `AGENTS.md` and `knowledge base/INDEX.md` to every shipped Markdown page. It checks relative inline links, including encoded paths and same-page fragments, against files, directories and headings inside the stage. Code examples and hidden comments do not establish routes. A pair of guides linking only to each other fails until a reader can reach them.

For systems and modules, follow the package overview to the smoke checklist and its results link to the [live result table](../../templates/foundry/generalized/knowledge%20base/how-to/run-live-foundry-checks/run-live-foundry-checks.md#check-it-worked). The suite checks a clean copy, a missing or empty checklist, an absent or incorrect heading and a table moved outside the linked section. Read the steps to confirm they exercise the intended behavior.

These checks apply to the supplied templates. During an upgrade, follow the project’s own routes and review renamed topics, local headings, status meanings and historical records with the [upgrade procedure](upgrade-a-project-knowledge-base.md).

For [gotchas](../decisions/2026-12-13-foundry-gotchas.md), check the shared list from the installed index and the applicable list from its package guide. Follow both package guides to the Babele warning. Review alphabetization, symptoms, practical checks and source evidence manually. On a populated copy, preserve local examples, verification dates and evidence links, including a translation warning already owned by a local note.

The maintainer test checks the [shared procedure format](../../templates/foundry/generalized/knowledge%20base/how-to/write-notes.md#write-a-procedure) on the how-to template and generalized guides before adding overlays or project records. Keep historical creation dates unset when unknown. Check the source and recovery instructions by reading them. Follow existing fragments after heading changes. [Why the paths stay stable](../decisions/2026-12-13-foundry-how-tos.md)

In each layout, check that a retired principle linking to a draft procedure fails, including a nested path with a heading fragment. Try each supplied gotchas page as a replacement, both active and draft. Expect rejection even alongside a valid replacement on the same line. A separate example link and a current or statusless legacy procedure should still pass the structural check. Check the replacement’s scope and approval separately. On upgrade, preserve the existing obligation until a replacement is approved.

Check the [nine inherited principles](../decisions/2026-12-13-foundry-default-principles.md) from the installed catalog. Confirm a pack-only module keeps its reference obligations without acquiring an API requirement. Check that local proposals start as drafts. On upgrade, try an existing draft, a local exception and a retired rule, retaining their statuses, sources and catalog origins. On the copy, replace just the locally approved rule with its fresh counterpart. Expect a catalog mismatch. Also compare both notes and catalog to the starting revision since replacing both could hide a local exception.

When changing an approved default in this repository, update only its `template_hashes` entry in the [embedded check](../../templates/foundry/generalized/knowledge%20base/how-to/write-notes.md#check-it-worked). Compute SHA-256 over the full UTF-8 note with LF line endings. On a populated copy, keep each retained inherited rule paired with its existing comparison value. Never refresh a hash to approve a project edit.

For [starter defaults and project evidence](../decisions/2026-12-13-foundry-note-templates.md), follow the installed `AGENTS.md` to the knowledge index, the seven templates and the authoring guide. Check each destination and required permission. The suite checks all seven starters. Decisions and features start as `proposed`, bugs as `open` and principles, procedures, references and topics as `draft`. None starts with `verified`. Try a topic at both supported depths and move a resolved bug, checking links in both directions. Follow the verification links to the bug template's Fix heading.

Repeat on a populated copy before adopting new defaults. Include an accepted decision with a local exception, an older feature with a yes/no check and a procedure missing a creation date. Compare the records, index and local checks before and after the upgrade. A fresh copy of the decision template should still start as a proposal. Remove the temporary plan from the test copy and confirm that evidence remains reachable.

## Check delegation approval

### Maintainer assignments

Follow the [maintainer rules](../../AGENTS.md#hard-rules) and [General workflow](../../CODEX_GENERAL.md#delegated-work) to [native delegation](../../CODEX.md#delegation-approval). Walk through a builder, a proposal review and a corrective review. Each uses a fresh agent with a limited brief. Check that the planner respects a user refusal, pauses an assignment if the host blocks it and leaves an unavailable review open. No step should start the CLI or request permission to share a CLI brief.

### Foundry CLI assignments

In a staged package, follow `AGENTS.md`, Planner and Architect to the [project’s approval procedure](../../templates/foundry/generalized/CODEX.md#delegation-approval). Walk through these cases without sending project data.

- With standing approval and a confirmed match, trace a design review, a builder assignment and a corrective review. Repeat for a new assigned task in the same repository. Expect no new sharing request. Check that the normal plan, protected edit and delivery approvals still apply.
- Draft the [installed host justification](../../templates/foundry/generalized/CODEX.md#cli-execution-approval-requests). Read it without the brief. Can you identify the task, repository, role, sandbox, recipient, authorized material and exclusions? Check the confirmed OpenAI match and cite the project’s `AGENTS.md` on its approved base at the revision checked. Repeat with a task-only grant. Check the stated limits and remove any unsupported claim of standing approval or a matching setup. Omit account identifiers.
- Change one condition at a time. Try an unconfirmed sign-in, another account or workspace, a different service, a different repository, a custom role or extra material. Check for explicit coverage or pause the affected launch. Exclude secrets and unrelated private data in every case.
- Try a fresh installation without local approval and an upgrade with stricter limits. A proposal-only review grant cannot authorize implementation diffs or builders. An explicit grant covering batch and corrective reviews permits both within its scope.
- Carry the [planner’s prompt](../../templates/foundry/generalized/knowledge%20base/how-to/architecture/run-the-architect.md#architect-prompt) into a separate chat. Check the match there. Withdraw review permission and carry it back in the [return message](../../templates/foundry/generalized/knowledge%20base/how-to/architecture/resolve-a-planner-architecture-question.md#return-message). Confirm the planner honors the withdrawal even with standing approval.
- Refuse a builder for this task. Confirm no further request or launch for that assignment and no change to the standing setting. Then revoke builder access across tasks. Check the pending-update warning, simulate an authorized setting update on the copy, and start a fresh task without a handoff. The coordinator must refuse builders without prompting and retain any unaffected reviewer permission.
- Start with a paused assignment whose older instructions allow standing delegation without reading the base. Follow the [rollout step](../../templates/foundry/generalized/CODEX.md#handoffs-and-host-approvals) and [package upgrade](../../templates/foundry/generalized/SETUP.md#upgrade-an-existing-package). Confirm the returning coordinator has the updated procedure before relying on a grant. Updating the base alone leaves the old instructions in place.
- Keep an older worktree with builder approval while delivering a reviewer-only setting to the approved base. From the old worktree, resolve the new base tip and read its setting. Confirm builders remain prohibited. Reverse the restrictions and check that the stricter worktree also wins. An unresolved base cannot establish standing approval.
- Simulate an automatic approval denial. Check that the coordinator stops that launch, reports the gap and preserves the independent review requirement. Standing authorization cannot override host controls.

Report walkthroughs separately from actual launches. [Why authorization can carry across tasks](../decisions/2026-12-13-standing-delegation.md)

## Check Codex roles

Run [the role checker](../../tools/check-codex-roles.py) from the repository root with Python 3.11 or later.

```bash
python3 tools/check-codex-roles.py
```

By default the checker covers both the maintainer checkout and the generalized Foundry template offline. It starts no agents.

### Maintainer roles

Follow [native execution](../../CODEX.md#roles-and-execution) to the six profiles in [`.codex/agents/`](../../.codex/agents/). Check the names, purposes, instructions, model and effort against [the agent rules](../../AGENTS.md#ai-specific-instructions). On a disposable copy try a missing reviewer, a mismatched name, a wrong tier, a `sandbox_mode` override and the retired launcher. Each should fail. Check the [main chat threshold](../../CODEX.md#auto-compaction) separately.

For an authorized live check, assign a bounded edit to a fresh native builder and review the committed result with a different fresh agent. Confirm both report the assigned root, branch and revision. Record the selected roles and whether the client selected profiles by name or received explicit settings. Compare the checkout [before and after review](../../CODEX_GENERAL.md#delegated-work). Distinguish observed conduct from sandbox enforcement. Report offline validation separately from actual assignments.

### Foundry roles

[Foundry packages](../../templates/foundry/generalized/CODEX.md) retain six delegated CLI profiles. The checker rejects native role files and registrations, tests rejection of `planner`, `architect` and untiered role commands, and verifies that the launcher rejects missing or writable reviewer sandbox settings. Each profile must supply a positive integer for `model_auto_compact_token_limit`. The checker tests that the launcher forwards a valid override and rejects a missing value, zero, a negative number, a Boolean and a quoted number before dispatch. Follow the installed [Planner](../../templates/foundry/generalized/CODEX_PLANNER.md) and [Architect](../../templates/foundry/generalized/CODEX_ARCHITECT.md) routes. Trace the prompt and decision through the user. Verify that both chats share the project defaults, the architect’s `xhigh` preference is optional and only delegates use `codex exec`.

Pass one or more root paths to check only those locations. The checker uses maintainer expectations for its own repository root and Foundry expectations for every other root, including staged installations. Use trusted checkouts only. The checker compares each Foundry launcher with the template in this checkout before execution. Use the same template revision as the candidate. If the launcher differs, inspect and reconcile local changes first. The check intercepts the Foundry launcher’s calls to Codex.

For a populated Foundry upgrade, run the checker on the actual trusted candidate as well as the pristine stage. Substitute the absolute candidate path.

```bash
python3 tools/check-codex-roles.py --upgrade /path/to/updated-package
```

This mode requires the six supplied roles and checks launcher arguments against the installed `*.config.toml` profiles. It ignores unrelated metadata in the roles directory. It rejects leftover native registrations, chat-only profiles and retired untiered `builder` or `reviewer` profiles. Use the [role migration steps](../../templates/foundry/generalized/SETUP.md#update-workflows-and-roles) to preserve local restrictions and move callers to the appropriate tier before retiring either profile.

The checker reports additional delegates and local model, effort or compaction differences. It also names each supplied role whose `developer_instructions` text differs from this template revision. These notices are advisory. Compare the differences and each custom sandbox with the project’s decisions. Preserve intentional restrictions.

A passing check confirms argument forwarding. Read the instructions for obsolete branch requirements, references to removed files and reviewers that require a committed diff even for an architect’s proposal.

On a disposable copy, try a supplied reviewer with older planner-only instructions and one with an intentional local restriction. Both should pass with a notice naming the role. Confirm that unchanged instructions produce no notice, a custom read-only delegate keeps its settings and each retired profile name produces a migration error.

Check active plans and briefs separately. The role checker does not inspect callers. Walk through resuming a paused feature assignment that previously used an untiered `reviewer`. Verify its amended brief selects a [risk-appropriate tier](../../templates/foundry/generalized/CODEX_PLANNER.md#review-each-batch) and a read-only sandbox.

On a copy with the new launcher, keep a legacy `architect.config.toml` with an explicit sandbox. Confirm that launcher help omits `architect` and `--upgrade` flags the profile. Follow the [migration steps](../../templates/foundry/generalized/SETUP.md#upgrade-an-existing-package), verify local restrictions survived and repeat the check.

Compare the role table and commands with the checked settings. Follow the agent instructions to the local knowledge index and confirm that the selected review tier covers the risk of the change.

## Check Foundry architecture

For changes shared across Foundry packages, [stage the base, system and module](assemble-a-foundry-template.md) separately. Follow each installed `AGENTS.md` to the knowledge index, architect guide and authoring instructions. Run the installed note check and the [offline role checks](#check-codex-roles). Exercise the affected cases below.

| Question | What to check |
|---|---|
| Can a design be challenged before feature planning finishes? | Start with a proposed change to preview permissions at a pinned revision, with no feature plan or diff. Follow the planner checkpoint into the separate architect chat. Trace the design review brief to a read-only reviewer in an assigned linked checkout. Return agreed wording for a pending note and locate the planner’s recording step before implementation. Retain the committed range for a planner’s batch review. |
| Can the architect select both tiers independently? | Follow the [architecture tiers](../../templates/foundry/generalized/CODEX_ARCHITECT.md#choose-architecture-tiers) from `CODEX.md`. Compare a routine diagram label correction with a proposal changing who can write a document. Confirm the latter requires a fresh Difficult reviewer even without a builder, plan or diff. |
| Can the reviewer inspect an earlier release? | In the upgraded copy, pin evidence to a revision with planner-only roles. Confirm the launcher and reviewer use the adopted profiles at the current checkout HEAD, the historical file resolves at the older pin and the review leaves HEAD unchanged. |
| Who may change the notes? | Compare a read-only evidence request with an authorized documentation assignment. Check that the architect controls shared indexes, the builder has bounded paths, protected notes retain their approvals and the original planner retains feature Git writes. For a new diagram, check the page in isolation, then have the architect register it and run the complete installed note check. |
| How much documentation does the package need? | For a module with only a pack, trace its manifest entry, stable identity and consumer without inventing code. For a system, compare two callers, follow the workflow to its writer and return via the parent links. Check that untraced paths remain visible. |
| Can a reader tell what is known? | Compare a newer proposal with an older accepted contract. Check source, automated, live and navigation evidence separately. Render each affected Mermaid example and inspect the same action across levels. |
| Does the upgrade keep local decisions? | [Upgrade a populated copy](upgrade-a-project-knowledge-base.md). Preserve its inventory path, evidence, approval history, incoming links and local role settings. Repeat the checks there. |

Report simulated briefs and intercepted launcher arguments separately from actual agent sessions. Cite the tested revision, entry routes, observed outputs and any outstanding checks. [Why the architect can delegate](../decisions/2026-12-12-foundry-architecture.md)
