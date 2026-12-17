---
title: "Check and commit a package change"
updated: 2026-12-17
tags: [procedure, git, testing, workflow]
status: draft
source: Foundry generalized template, AGENTS.md commands and CODEX.md delegated work at the installed revision
---

# Check and commit a package change

## When to use

Use this for a batch from either [coordinator](coordinate-an-assignment.md#run-a-batch). In delegated mode Builders run assigned checks and [leave edits unstaged](../../CODEX.md#delegated-work). Only the coordinator stages, commits and arranges independent review.

## Steps

1. Confirm the [assignment and authority](refresh-and-recover.md), checkout, branch, starting revision and changed paths. Check command inputs, outputs and side effects before running anything. For a bug, [investigate the symptom](#investigate-a-bug) and capture the failing case before changing behavior.
2. From the assigned root run every applicable [check below](#codex-checks). Check [possible triggers](verify-a-data-migration.md#before-the-first-trigger) before a test can start a client or touch saved data. Builders return their evidence here. Resolve failures and missing prerequisites. For checks requiring a different installation, use the [pilot procedure](#when-the-required-build-is-unavailable).
3. Confirm the writer stopped. Compare the work with the tested inputs, including local files that could mask a missing dependency. Follow the [write safeguards](refresh-and-recover.md#before-a-consequential-action) for staging and committing. Check the content for private data. Stage only approved changes, inspect `git diff --cached` and commit the verified scope using project conventions.
4. [Check the committed tree](#check-it-worked) and arrange fresh independent review. Resolve findings before relying on the result.

### Codex checks

Use the [project commands](../../AGENTS.md#commands). For each criterion identify the caller or reader, role, starting state, action and expected result. Record the command, tested inputs, environment, revision, observation and evidence location in the [working record](manage-a-roadmap.md#choose-the-smallest-useful-record) or linked [feature or bug](write-notes.md#feature-and-bug-evidence). Group shared inputs. Record **Pass**, **Fail** or **Pending** with the reason and next action for a gap. Explain inapplicability separately. A missing tool leaves a required check open.

| Change | Evidence for the batch |
|---|---|
| Package behavior, rules, tests or shared tooling | Exercise each affected entry point. Run the configured full suite before batch review and the applicable lint checks. For a bug, [verify the fix](#verify-a-fix). |
| Pack production, pack consumers or translations | [Choose pack and consumer checks](build-and-verify-compendium-packs.md#steps) for affected packs and their callers. Run the project's required builds and validation. Inspect changed artifacts, verify translations in all promised locales and follow affected saved references. |
| Saved formats, meanings or identities | [Verify a data migration](verify-a-data-migration.md) with older inputs and current readers. |
| Markdown | Run the [knowledge checks](write-notes.md#check-it-worked) after registration. Follow changed routes from the reader's entry point. Check substantive claims against their sources, including in documentation-only batches. |
| Codex role settings | Check the eight supplied profiles and [assignment guard](../../CODEX.md#delegated-work) against the active writer mode. Test the supervised Planner's read-only Architect, refused Builder, stale profile, wrong branch and main-Architect-only Designer restriction. Parse the changed TOML files. Compare [native profiles](../../CODEX.md#native-subagents) with the intended names, instructions, model settings and local restrictions. Check that the [designer](../../CODEX_ARCHITECT.md#delegate-a-design) accepts a scoped brief from either authorized coordinator, returns read-only advice and leaves independent review to a fresh reader. Check [chat defaults](../../CODEX.md#models-and-auto-compaction) separately. Report actual agent sessions separately from configuration checks. |
| Behavior observable only in Foundry | Use the [live procedure](run-live-foundry-checks/run-live-foundry-checks.md) on the authorized build and record the role, action and result. |

For coordination changes verify [activation and reversal](deploy-to-live.md#switch-coordination-workflows). Where calibration is required, record the actual writer, consultation route, effective role and effort, proposal version, latest completed independent review and remaining checks. Keep private references outside the package. Update after corrections and preserve prior findings. Never predict a final verdict. Keep the final receipt outside the frozen commit.

### Reuse a result

[Check for later observations](refresh-and-recover.md#recover-the-assignment) even at the same commit. Compare relevant files, generated outputs, dependencies, configuration, roles and environment. After a rebase map the original review to the new base and inspect conflict resolutions. Repeat affected checks and obtain fresh review for changed work or risk. In supervised mode obtain a fresh independent review of every rewritten commit against its actual parent, even for an equivalent patch. Equivalent test evidence can still be reused. Unknown equivalence leaves the check open. Reused evidence conveys no delivery authority.

### When the required build is unavailable

If Foundry serves A, observations on A can establish a baseline subject to the [fix requirements](#verify-a-fix). To exercise B, look for an authorized environment already running that exact build. Prefer an isolated pilot with disposable data if B needs installation.

1. List only observations requiring B installed, why they must wait, who can perform them and what they block. Complete every prerequisite to exposure. A failed or missing prerequisite, unresolved material finding, missing required review or stricter local sequence blocks the pilot.
2. Where local rules allow, commit the bounded change and obtain [independent review](#check-it-worked) of that exact pilot. Cover deferred cases, exposed users and data, compatibility, containment, backup, recovery and stop conditions. Record the review's limits. A favorable review allows proposing the pilot. Keep the affected batch open and block dependent expansion until deferred evidence passes independent review.
3. If isolation is unavailable, consider a directly served pilot only where permitted and controllable before the update. Disclose unverified behavior. [Freeze and obtain approval](merge-a-task-branch.md#steps) even for an isolated installation. [Prepare the destination](deploy-to-live.md#prepare-the-destination) and preserve restrictions throughout.
4. After installation exercise the authorized outstanding cases. Have a fresh independent reviewer check the permitted evidence against the original criteria and exact build. Keep the review open if evidence cannot be shared or independently checked. A failure [stops expansion and updates](deploy-to-live.md#if-it-goes-wrong).
5. Apply [pilot and caller checks](../principles/refactor-pilot-and-caller-verification.md) to each materially different path. Check [access limits](deploy-to-live.md#keep-the-pilot-restricted) even after a pass. An isolated pass leaves installation and applicable checks at the final destination outstanding. For authorized expansion or correction, [resume on a descendant](manage-a-roadmap.md#continue-after-a-frozen-pilot). A corrected build needs its own checks, review and exact installation approval.

### Investigate a bug

Respect the [read-only boundary](../../AGENTS.md#hard-rules) during investigation. Confirm write permission before any reproduction that needs it. For a live reproduction, [establish the baseline conditions](#establish-a-live-baseline) before any trigger.

1. Search for the symptom in the [index](../INDEX.md) under Open bugs or the local reports section, `bugs/fixed/` and [shared gotchas](../gotchas.md). If the index has a package guide, follow it to the system or module gotchas. Include any local topic that owns the symptom. Identify the entry point, version, role, starting state and expected result.
2. Compare the observed behavior with a known working case. Trace the caller through the first value, decision or write that differs. Distinguish a suspected cause from one supported by evidence.
3. For an investigation, report the evidence and gaps without changing files or game state. Stop here unless a fix is authorized.
4. For an authorized fix, follow the [planner workflow](work-as-a-planner.md). Update or create the [bug record](../templates/bug.md) within scope. Preserve the failing case and unsuccessful attempts. After verification, follow [resolution and registration](write-notes.md#feature-and-bug-evidence).

### Verify a fix

These checks apply even when no principles are active.

1. Start with a failing test that reproduces the reported behavior. Preserve the assertions that expose it. Never weaken or remove a test to obtain a pass.
2. When only a running world can reproduce the bug, explain why. Use the [live procedure](run-live-foundry-checks/run-live-foundry-checks.md) for both observations in place of an automated test. Establish the [failing baseline](#establish-a-live-baseline) before changing behavior. If either observation is unavailable, preserve the original fixture, record the gap as Pending and keep the bug open.
3. On the candidate repeat the same input, role, action, expectation and relevant configuration. Require the intended result. A different setup leaves the required repeat Pending. Record the entry point, inputs, tested revisions and both outcomes in the [bug record](../templates/bug.md#fix) or [surviving report](deploy-to-live.md#record-the-outcome) after freeze. Add applicable regression coverage. Keep the report open until the repeat and all required checks pass.
4. If a failure remains and its cause cannot be resolved, hold the fix, record the reason and tell the user. Apply any additional [regression evidence](../principles/regression-evidence.md) obligations when that principle is active.

#### Establish a live baseline

Before any trigger name the authorized disposable pre-fix build and data, intended behavior, exact known symptom, permitted effects, isolation and cleanup owner. Confirm with the operator that the fixture isolates the full scope of possible effects. Verify the installed and served build, [configuration](run-live-foundry-checks/run-live-foundry-checks.md#compare-configurations) and role. Complete [migration preflight](verify-a-data-migration.md#before-the-first-trigger) even for launch, startup or join. Withhold the trigger if isolation or authority is uncertain. Confirm what each client loaded before relying on its result.

Record the behavior against the original expectation. Separately state whether the declared symptom occurred on the verified baseline. A match is **Fail** and the defect was reproduced. Record other observed effects separately. An unverified build, role or setup leaves the intended baseline Pending. Preserve the failing observation. A clean run without the symptom cannot establish a failing baseline. An unrelated error also cannot establish it. Hold the behavior change without this evidence.

For any live failure, including successful reproduction, follow [live recovery](run-live-foundry-checks/run-live-foundry-checks.md#if-it-goes-wrong) before continuing. A candidate or [restricted pilot](deploy-to-live.md#keep-the-pilot-restricted) is never this pre-fix case.

## Check it worked

TODO: unverified in this project. Record the checked revision, outcome and remaining gaps.

Record the tested commit with `git rev-parse HEAD` and its immediate parent, if any, with `git rev-parse HEAD^`. Compare the committed tree and diff with the tested inputs and staged changes. Check the [committed record](coordinate-an-assignment.md#verify-the-committed-record) where applicable. Supply the range, criteria, evidence, risks and gaps for [independent review](coordinate-an-assignment.md#run-a-batch). Verify and independently review each corrective batch too.

### Details

After required review and corrections, follow [Merge a task branch](merge-a-task-branch.md) for authorized delivery. Keep conditional reviews open through the [pilot evidence check](#when-the-required-build-is-unavailable).

## If it goes wrong

For the original failure on a pre-fix baseline, follow [Verify a fix](#verify-a-fix). For an interrupted commit, [reconcile the attempt](refresh-and-recover.md#if-it-goes-wrong) before another try. Stop the commit if any required check fails or staged files differ from the tested edits. Preserve local changes. Resolve the discrepancy with the coordinator and rerun affected checks. Report unavailable checks with the reason and the behavior still unverified.
