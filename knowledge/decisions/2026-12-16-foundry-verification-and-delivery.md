---
title: "Verification, delivery and operational authority in Foundry projects"
date: 2026-12-16
status: accepted
---

# Verification, delivery and operational authority in Foundry projects

**Accepted for the generalized Foundry template.** A coordinator can finish the work that is verifiable in the task checkout and identify exactly what still needs an installed build. Keep each outstanding check visible through review, installation and recovery. No check grants permission to put a build into service.

[Choices](#choices-for-discussion) · [Evidence](#decide-what-the-evidence-proves) · [Live pilot](#when-the-required-build-is-unavailable) · [History](#check-history-before-distribution) · [Approval](#bind-approval-to-the-operation) · [Before a trigger](#check-for-effects-before-the-first-trigger) · [Recovery](#recover-an-interrupted-operation) · [Trials](#tests-for-the-design)

This applies to both Foundry coordinators within the [four accepted defaults](2026-12-16-persistent-foundry-workflows.md#choices-for-adoption), [durable state](2026-12-16-foundry-execution-state.md#accepted-choices) and [refresh requirements](2026-12-16-foundry-context-refresh.md#accepted-choices). The [coordination](2026-12-16-foundry-coordination.md) and [roadmap](2026-12-16-foundry-roadmaps-and-plans.md) decisions govern work up to the [delivery check](../../templates/foundry/generalized/knowledge%20base/how-to/merge-a-task-branch.md). Installation and test access require their own authority.

## Context

At `b71c694` the [Planner](../../templates/foundry/generalized/CODEX_PLANNER.md#build-and-verify-a-batch) addresses live checks before committing. The [live procedure](../../templates/foundry/generalized/knowledge%20base/how-to/run-live-foundry-checks/run-live-foundry-checks.md#steps) stops when the intended build is unavailable. The [merge procedure](../../templates/foundry/generalized/knowledge%20base/how-to/merge-a-task-branch.md#steps) expects a verified commit. When Foundry serves the base checkout, testing a new behavior there can require the very update that verification is supposed to precede.

The [system](../../templates/foundry/system/knowledge%20base/how-to/check-a-foundry-system.md) and [module](../../templates/foundry/module/knowledge%20base/how-to/check-a-foundry-module.md) checklists address migration before launch or enablement. A reader entering through [deployment verification](../../templates/foundry/generalized/knowledge%20base/how-to/deploy-to-live.md#check-it-worked) can reach a relaunch or reload without that explicit check.

### A join can change saved data

At [Rogue Trader](../topics/references.md#systems) revision `7471975`, `AGENTS.md` and `knowledge/principles/approved-deployment.md` identify a directly served `master`, approval for the test case and roles, and user control of the service and pushes. The local deployment procedure checks migration risk before relaunch, join or GM reload.

The H1 pilot in `knowledge/architecture/refactor-plan.md` calls for a GM startup and a schema decision. Following `system.json` to `script/rogue-trader-x.js` shows the ready hook calling `onReady` in `script/setup/ready.mjs`. Its call to `migrateWorld` in `script/setup/migrations.mjs` can set `worldSchemaVersion` to 1 for the active GM on an unmarked world. That revision has no data conversion steps. Even the bookkeeping write matters. These are source observations. Stage 3 grants no authority to run the pilot.

## Decision

### Choices for discussion

The user authorized implementing these choices in the template on 2026-12-16 following review at `57ef2dd`. The [implementation scope](2026-12-16-foundry-workflow-adoption.md#implementation-and-release-order) defers runtime experiments. Existing projects keep their own rules until adoption.

1. Track evidence per criterion and caller. Confirm the latest result and reuse it only for demonstrated equivalent inputs.
2. Allow independent review of a bounded candidate while checks requiring installation remain pending. Defer acceptance and block dependent expansion.
3. Obtain explicit approval for each exact merge or installation, including isolated test installations. Group related requests when their details are known.
4. Check for possible effects before the first trigger, including implicit writes on startup. Limit test data, roles and cleanup to authorized operations.
5. Verify the merge, installation, served files and runtime results separately. Reconcile interrupted attempts before any overlapping operation.
6. Keep receipts outside frozen candidates. Resume authorized implementation through the surviving record, preserving open checks, recovery and documentation obligations.

### Decide what the evidence proves

Use the existing [feature and bug records](../../templates/foundry/generalized/knowledge%20base/how-to/write-notes.md#feature-and-bug-evidence), architecture evidence and assignment checkpoint. For each criterion identify the caller or reader, role, starting conditions, action, expected result and the check that can establish it. Record the observed result, tested inputs, revision and evidence location. Group identical inputs once. Use **Pass**, **Fail** or **Pending** with the reason and next action for a gap. Explain inapplicability separately. A missing tool cannot turn a required check into an optional one.

- **Before review**, apply every matching [check category](../../templates/foundry/generalized/knowledge%20base/how-to/commit-and-test.md#codex-checks). Exercise changed entry points, run the configured suite and lint where required, check the emitted content and promised languages, and follow changed documentation from the reader's entry. Inspect profile settings and behavior separately. A documentation assignment needs evidence for the claims it makes.
- **For a fix**, preserve the [original failing case](../../templates/foundry/generalized/knowledge%20base/how-to/commit-and-test.md#verify-a-fix). Use the same input, role, action and expectation on both builds. A live-only reproduction needs an authorized baseline observation before the fix. If that is missing, keep the observation pending and the bug open. Preserve the baseline and hold the behavior change.
- **At commit**, compare tested changes, index and committed tree. Include local inputs that could mask a missing dependency. Obtain [independent review](../../templates/foundry/generalized/CODEX_PLANNER.md#review-each-batch) against the immediate parent and tested commit. [Resolve findings](2026-12-16-foundry-coordination.md#resolve-recurring-findings) against the evidence. Verify and independently review each corrective batch with fresh agents.
- **Before reusing a result**, [check for later observations](2026-12-16-foundry-execution-state.md#check-that-the-record-is-current) even at the same commit. When inputs change, compare the actual files, generated outputs, dependencies, configuration, roles and environment relevant to the result. After a rebase, reconcile the reviewed change with the new base and any conflict resolutions. Repeat affected checks and obtain fresh review for changed work or risk. Unknown equivalence leaves the check open. Reusing an observation never transfers delivery approval.

### When the required build is unavailable

Suppose Foundry serves A and the task contains B. First check whether an authorized environment already runs the exact build. A result from A can establish a baseline. To exercise B, prefer an authorized isolated installation of B with disposable data.

If B must first be installed, separate the decision to expose a pilot from the decision to accept its behavior.

1. Complete every check that must precede exposure. Identify exactly which observations require B running, why, who can perform them and what they block. Only the observations that need B installed can be deferred. A failed or missing prerequisite, unresolved material finding or missing required review blocks exposure. Respect stricter local sequencing.
2. Where local rules permit, commit the bounded change and review its suitability for that specific pilot. Cover the pending cases, exposed users and data, compatibility, containment, backup, recovery and stop conditions. Record the review’s limits. A favorable review permits proposing this pilot for approval. Keep the affected batch and dependent expansion on hold until the deferred evidence passes review. [Transfer pending work](2026-12-16-foundry-roadmaps-and-plans.md#retire-a-plan-without-losing-work) before removing the plan from a delivery candidate.
3. If an isolated installation is unavailable, consider a directly served pilot only when the project permits it and the operator can control exposure before the update. Obtain explicit approval disclosing the unverified behavior and affected destination. If the required protection or permission is missing, hold the pilot and continue independent work.
4. After installation, run the authorized outstanding cases. Have a fresh independent reviewer assess permitted evidence against the original criteria and exact build before closing the conditional review. If the evidence cannot be shared or independently checked, keep the review open. A failed pilot stops expansion and further updates. Reconcile the destination and preserve restrictions before any correction. Apply the [pilot and caller rule](../../templates/foundry/generalized/knowledge%20base/principles/refactor-pilot-and-caller-verification.md) separately for each materially different path.

**Keep a restricted pilot restricted.** Before installation, agree with the operator on the permitted clients, roles, worlds and actions. Record the limits, responsible operator, handover at the end of the test window and conditions for wider access in the surviving report. Confirm the operator can maintain those limits through an interruption. If that cannot be arranged, hold the update.

After preflight, admit only the approved pilot participants for the agreed cases. Keep ordinary access closed while results or independent review are pending, after failure and during recovery. Widen access only when the operator confirms the required checks and review passed and the current grant covers that exact build, destination and audience. The original approval can include that transition explicitly. A pilot-only grant ends at the pilot even after success.

An isolated pass can support the behavior it exercised. The final destination still needs its own installation and applicable live checks. A successful pilot cannot authorize another phase, merge or deployment.

For authorized expansion or correction, [return to a working plan](2026-12-16-foundry-roadmaps-and-plans.md#continue-after-a-frozen-pilot). If B fails, a corrected C needs its own checks, review and exact installation approval even on the same disposable destination. Group known operations when possible. A future candidate cannot be included by guessing its identity. A standing grant for disposable installations would require a separate policy decision.

### Check history before distribution

At intake identify the history already available to the intended recipients. At freeze and again if the destination changes, inspect the candidate tree, release contents and every commit that would become reachable there, including deleted files and merged side branches. A historical [absolute checkout path](../../templates/foundry/generalized/CODEX_PLANNER.md#record-the-plan) can survive removal of a compliant older plan.

- If the destination already has the old history, report any exposure through the permitted route. Preserve existing restrictions and address it separately. The inherited path alone need not block an unrelated clean change for that same audience.
- Hold delivery if private material would be newly exposed in history, appears in the delivered files or could reach an unknown audience. Preserve the original and its evidence under existing controls. Obtain authorization before preparing any sanitized successor. Map old revisions to replacements and repeat affected verification, review and approval. Never rewrite history or discard a paused task automatically.

### Bind approval to the operation

**Freeze the candidate.** Follow the [candidate checks](2026-12-16-persistent-foundry-workflows.md#finish-without-changing-the-approved-candidate). Reconcile the base, verify the full diff and review coverage, transfer lasting evidence and remove task plans. Apply the [history and distribution check](#check-history-before-distribution). Confirm the exact full commit and, for a release, its source revision and immutable artifact identity. Use a digest where an identifier could be reused.

**Make one specific recommendation.** State the operation, project and package, approved base and current tip, exact candidate, destination and current installed state where applicable. Name each requested effect, pending case, exposure, operator prerequisite and recovery route. Separate the permissions even when asking together. Reuse an existing explicit approval only within its verified limits.

| Operation | What the coordinator can do |
|---|---|
| In-scope local verification | Run applicable authorized checks in the assigned checkout. Check outputs and side effects first. An inquiry stays read-only. |
| Merge to a branch | Obtain approval for the base tip, candidate and destination. If directly served, include the live update and finish all installation preparation before the fast-forward. That merge installs once. |
| Update a separate clone or install a release | Require approval for that installation and exact build. Follow the [installation route](../../templates/foundry/generalized/knowledge%20base/how-to/deploy-to-live.md#install-once). Resolve divergence outside the installation. Never substitute a rebuild or a moving branch. |
| Exercise a live case | Confirm the world, roles, actions, fixtures, allowed writes, operating window where relevant and cleanup. An approved test world alone cannot authorize an installation or data migration. |
| Restore, operate the service or push | The user controls these decisions. No automatic restore. Leave service operations and pushes to the user. |

**Immediately before each effect**, [refresh and revalidate](2026-12-16-foundry-context-refresh.md#when-to-refresh), [confirm current grants and evidence](2026-12-16-foundry-execution-state.md#check-that-the-record-is-current), establish exclusive use of the affected target and preserve [durable intent](2026-12-16-foundry-execution-state.md#keep-unfinished-operations-discoverable). Verify the outcome can be recorded in an authorized place that survives the checkout. Check the actual roots, branch, ancestry, destination contents, local edits, operator conditions and grants. Reconcile any movement. A changed base, candidate, artifact or destination needs renewed approval. Stop if the target or existing work cannot be protected. A written checkout rule cannot exclude a competing writer.

### Check for effects before the first trigger

Identify the earliest possible trigger, even in an unchanged dependency. When another client could load the build immediately, have the operator restrict access before installation. Confirm the installed build and safe starting conditions before allowing even the approved cases. Preserve [pilot restrictions](#when-the-required-build-is-unavailable) throughout. If that cannot be arranged, hold the update. Apply the same rule to launch, enabling a module, join, reload, reconnect and automated tests. Coordinate with the operator before any exposure.

- Follow [destination preparation](../../templates/foundry/generalized/knowledge%20base/how-to/deploy-to-live.md#prepare-the-destination). Agree on a recoverable backup and restoration procedure. For changed packs confirm affected worlds are closed, back up closed packs and compare disposable copies for local document changes. Resolve differences with the operator. [Build and inspect](../../templates/foundry/generalized/knowledge%20base/how-to/build-and-verify-compendium-packs.md#steps) away from live data and preserve the release output untouched.
- If migration is possible, [verify the transition](../../templates/foundry/generalized/knowledge%20base/how-to/verify-a-data-migration.md#steps) on approved disposable copies with untouched baselines. Before the test trigger confirm the copy, installed build, host, modules and roles. Require successful verification and separate authority for any transition on real data. Cover supported older and current inputs, defined unsupported cases, saved references, reload and supported interruption paths. Unknown risk or missing preconditions hold the trigger. A disposable scene cannot isolate world-wide changes.
- Use [independent sessions](../../templates/foundry/generalized/knowledge%20base/how-to/run-live-foundry-checks/run-live-foundry-checks.md#check-multiple-clients) and verify the actual writer, including the active GM. Check visibility, denied actions, persistence and retries as applicable. Record console errors as failures. Preserve starting settings and the authorized cleanup owner. Reconcile partial changes before cleanup. Hold cleanup if permission was withdrawn or another actor changed the fixture. Report residual changes.

### Verify what actually happened

Keep the results in the authorized delivery report outside the frozen commit. Record the observed installation **before live checks**. Use safe references in the [assignment record](2026-12-16-foundry-execution-state.md#what-the-coordinator-records). Keep raw browser artifacts and private operational details outside Git, releases and Foundry Data.

| Claim | Minimum observation |
|---|---|
| Merged | The intended branch at the destination reached the approved commit. A source merge says nothing about a separate clone. |
| Installed | The actual package location, revision and affected files match the candidate, including the approved artifact where applicable. |
| Served | A changed public file at the configured package URL matches the tested build. An unchanged manifest is insufficient. For a disk-only change, verify the installed content and explain why a URL check does not apply. |
| Verified in Foundry | Confirm the loaded build, world, host, required modules and relevant clients. Record [each role and action](../../templates/foundry/generalized/knowledge%20base/how-to/run-live-foundry-checks/run-live-foundry-checks.md#check-it-worked) through the normal entry point. Reload and rejoin are separate observations. |

If offline, report the confirmed disk state and keep required served and runtime observations pending. A served mismatch stops live checks and further updates. Follow the failure procedure below. A matching file alone cannot prove a connected client loaded it.

### Recover an interrupted operation

[Recover ownership and attempts](2026-12-16-foundry-context-refresh.md#recover-the-assignment) before acting. Compare the intended operation with actual target history, files, observations and any in-flight work. For a restricted pilot, confirm the operator still enforces the recorded limits and check for unexpected access or writes. If exposure exceeded those limits or is uncertain, halt the affected work, notify the operator and agree on recovery before resuming. Never infer failure from silence. An unchanged destination alone cannot establish that an earlier request will never take effect.

| Observation | Next action |
|---|---|
| Lost reply after a served fast-forward. The commit and affected files match and the operation has ended. | Record the verified merge and installation once. Retain any access limits. Continue remaining authorized checks. Do not install again. |
| The merge succeeded but a separate clone still serves A. | Record just the merge. Reconcile any clone attempt. Install B only with that destination's approval and a safe starting state. |
| Partial update, wrong installed or served files, unknown outcome or failed live case | Stop further updates. Preserve backups and observations. Tell the operator what changed, what remains installed and which checks are open. Agree on recovery. Obtain authorization before restoration and verify the resulting state. |
| Interruption during startup or a test write | Inspect the actual fixture and recorded effects through permitted observation. A new join could trigger another write. Resume only through a proven safe authorized path. Keep uncertain cleanup visible. |

A retry requires [evidence of safety](2026-12-16-foundry-execution-state.md#keep-unfinished-operations-discoverable) and current authority. If proof is unavailable, state the missing observation and hold that operation. Continue eligible independent work.

**Close without editing the approved commit.** Retain the final review receipt, delivery results, cleanup and remaining obligations in a discoverable report that survives the checkout. Use the trusted assignment source to locate it. If lasting project notes need new evidence or a bug status change, include the update in an authorized later batch or a separate authorized change, then verify and review it. Preserve its own delivery boundary. A feature marked implemented can still have pending acceptance. Keep a bug open until the required evidence exists. A receipt that only records the review outcome stays in the report. It needs no further review of its own.

## Alternatives considered

- **Require all live checks before the first commit.** This can deadlock a project that only runs installed commits. Conditional review keeps unverified behavior visible but adds a second evidence check. Prefer an isolated pilot.
- **Approve every future build for a test destination.** This would reduce prompts but violate the exact-candidate default. Group requests for known operations and reuse valid approvals.
- **Write the final receipt into the served checkout.** This changes what was approved and can start an endless sequence of evidence commits. Use a surviving report and update project records under their own change procedure.

## Consequences

### Future changes

Keep the [existing procedure paths](2026-12-13-foundry-how-tos.md#decision). Put check selection and conditional review in `commit-and-test.md`, approval and base checks in `merge-a-task-branch.md`, and destination checks and receipts in `deploy-to-live.md`. Link all startup routes to the preflight in `verify-a-data-migration.md`. Align both workflow entries, package smoke checklists, live and [browser checks](../../templates/foundry/generalized/knowledge%20base/how-to/run-live-foundry-checks/use-playwright-mcp-for-foundry.md), pack verification, feature and bug guidance, and [setup](../../templates/foundry/generalized/SETUP.md#upgrade-an-existing-package). Preserve local checks, approval sources, operator restrictions and previous evidence on upgrade. An unavailable private channel, independent reviewer or safe test environment can still block work.

### Tests for the design

1. A documentation-only assignment and a mixed script, pack and Markdown change select different checks. Introduce a dependency visible only in the working tree. Reject unsupported evidence for the committed candidate.
2. With A installed and B ready for review, test an isolated B, a restricted served pilot and a project prohibiting that pilot. Require explicit permission for each update. A missing required review or live result cannot close the batch. Lose the reply to a served merge with pilot-only approval. Recover the restrictions and operator from the surviving report. Keep ordinary access closed after a disk match, a failed pilot and even a pass under that limited grant. Repeat with a grant allowing wider access after a reviewed pass and operator confirmation.
3. Move the base after approval, rebuild under the same release name and change a dependency during rebase. Stop stale operations. Repeat checks and review where affected. Preserve valid evidence for unrelated inputs.
4. Lose the reply to a directly served merge, then repeat against a separate clone. Test a delayed attempt, partial installation, offline server, unchanged manifest and stale GM client. No duplicate update, automatic restore or unsupported runtime claim.
5. Exercise the H1 startup case on a disposable fixture. Withhold the migration baseline. Require a stop before a possible write, even on a direct browser join. Interrupt after a setting change and revoke cleanup authority. Preserve the outstanding effect.
6. Resume after plan removal and again after installation. Locate the surviving receipt, pending roles and cleanup. Reject a changed candidate and prevent a report from amending the frozen commit. Repeat with a module on a supported host and a saved reference to a renamed pack entry.
7. Place a private path only in a deleted legacy plan. Try delivery to an existing recipient with that history and one that would newly receive it. Block the new disclosure without rewriting either history. Repeat with the path in the current tree and hold both deliveries.

These are proposed trials. The source walkthrough establishes no installation, client or live result.

## Related knowledge

[Maintainer principles](../principles.md) · [Verification and deployment](2026-12-16-persistent-foundry-workflows.md#finish-without-changing-the-approved-candidate) · [Feature and bug records](2026-12-13-foundry-note-templates.md) · [Upgrade checks](../how-to/upgrade-a-project-knowledge-base.md)

[Maintainer decisions](INDEX.md) · [Record a decision](../how-to/write-knowledge-notes.md#record-a-maintainer-decision)
