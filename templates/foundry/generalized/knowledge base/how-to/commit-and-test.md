---
title: "Check and commit a package change"
updated: 2026-12-16
tags: [procedure, git, testing, workflow]
status: draft
source: Foundry generalized template, AGENTS.md commands and CODEX.md delegated work at the installed revision
---

# Check and commit a package change

## When to use

Use this for a batch from either [coordinator](coordinate-an-assignment.md#run-a-batch). Builders run assigned checks and [leave edits unstaged](../../CODEX.md#delegated-work). Only the coordinator stages, commits and arranges independent review.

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
| Pack sources, builders or translations | Run the project's build and validation steps for the affected content. [Check the emitted pack](build-and-verify-compendium-packs.md) where applicable and inspect translated entries in all promised locales. |
| Saved formats, meanings or identities | [Verify a data migration](verify-a-data-migration.md) with older inputs and current readers. |
| Markdown | Run the [knowledge checks](write-notes.md#check-it-worked) after registration. Follow changed routes from the reader's entry point. Check substantive claims against their sources, including in documentation-only batches. |
| Codex role settings | Parse the changed TOML files. Compare [native profiles](../../CODEX.md#native-subagents) with the intended names, instructions, model settings and local restrictions. Check that the [designer](../../CODEX_ARCHITECT.md#delegate-a-design) accepts a scoped brief from either authorized coordinator, returns read-only advice and leaves independent review to a fresh reader. Check [chat defaults](../../CODEX.md#models-and-auto-compaction) separately. Report actual agent sessions separately from configuration checks. |
| Behavior observable only in Foundry | Use the [live procedure](run-live-foundry-checks/run-live-foundry-checks.md) on the authorized build and record the role, action and result. |

### Reuse a result

[Check for later observations](refresh-and-recover.md#recover-the-assignment) even at the same commit. Compare relevant files, generated outputs, dependencies, configuration, roles and environment. After a rebase map the original review to the new base and inspect conflict resolutions. Repeat affected checks and obtain fresh review for changed work or risk. Unknown equivalence leaves the check open. Reused evidence conveys no delivery authority.

### When the required build is unavailable

If Foundry serves A, observations on A can establish a baseline. To exercise B, look for an authorized environment already running that exact build. Prefer an isolated pilot with disposable data if B needs installation.

1. List only observations requiring B installed, why they must wait, who can perform them and what they block. Complete every prerequisite to exposure. A failed or missing prerequisite, unresolved material finding, missing required review or stricter local sequence blocks the pilot.
2. Where local rules allow, commit the bounded change and obtain [independent review](#check-it-worked) of that exact pilot. Cover deferred cases, exposed users and data, compatibility, containment, backup, recovery and stop conditions. Record the review's limits. A favorable review allows proposing the pilot. Keep the affected batch open and block dependent expansion until deferred evidence passes independent review.
3. If isolation is unavailable, consider a directly served pilot only where permitted and controllable before the update. Disclose unverified behavior. [Freeze and obtain approval](merge-a-task-branch.md#steps) even for an isolated installation. [Prepare the destination](deploy-to-live.md#prepare-the-destination) and preserve restrictions throughout.
4. After installation exercise the authorized outstanding cases. Have a fresh independent reviewer check the permitted evidence against the original criteria and exact build. Keep the review open if evidence cannot be shared or independently checked. A failure [stops expansion and updates](deploy-to-live.md#if-it-goes-wrong).
5. Apply [pilot and caller checks](../principles/refactor-pilot-and-caller-verification.md) to each materially different path. Check [access limits](deploy-to-live.md#keep-the-pilot-restricted) even after a pass. An isolated pass leaves installation and applicable checks at the final destination outstanding. For authorized expansion or correction, [resume on a descendant](manage-a-roadmap.md#continue-after-a-frozen-pilot). A corrected build needs its own checks, review and exact installation approval.

### Investigate a bug

Respect the [read-only boundary](../../AGENTS.md#hard-rules) during investigation. Confirm write permission before any reproduction that needs it.

1. Search for the symptom in the [index](../INDEX.md) under Open bugs or the local reports section, `bugs/fixed/` and [shared gotchas](../gotchas.md). If the index has a package guide, follow it to the system or module gotchas. Include any local topic that owns the symptom. Identify the entry point, version, role, starting state and expected result.
2. Compare the observed behavior with a known working case. Trace the caller through the first value, decision or write that differs. Distinguish a suspected cause from one supported by evidence.
3. For an investigation, report the evidence and gaps without changing files or game state. Stop here unless a fix is authorized.
4. For an authorized fix, follow the [planner workflow](work-as-a-planner.md). Update or create the [bug record](../templates/bug.md) within scope. Preserve the failing case and unsuccessful attempts. After verification, follow [resolution and registration](write-notes.md#feature-and-bug-evidence).

### Verify a fix

These checks apply even when no principles are active.

1. Start with a failing test that reproduces the reported behavior. Preserve the assertions that expose it. Never weaken or remove a test to obtain a pass.
2. When only a running world can reproduce the bug, explain why and use the [live procedure](run-live-foundry-checks/run-live-foundry-checks.md) for both observations in place of an automated test. Require an authorized failing baseline before changing behavior. If missing, preserve the original fixture and hold the fix. Keep the bug open and report either missing observation as pending.
3. Repeat the same input, role, action and expectation after the change and require the expected result. Cover changed behavior with an applicable regression check. Record the entry point, inputs, tested revisions and both outcomes in the [bug record](../templates/bug.md#fix) or [surviving report](deploy-to-live.md#record-the-outcome) after freeze.
4. If a failure remains and its cause cannot be resolved, hold the fix, record the reason and tell the user. Apply any additional [regression evidence](../principles/regression-evidence.md) obligations when that principle is active.

## Check it worked

TODO: unverified in this project. Record the checked revision, outcome and remaining gaps.

Record the tested commit with `git rev-parse HEAD` and its immediate parent, if any, with `git rev-parse HEAD^`. Compare the committed tree and diff with the tested inputs and staged changes. Check the [committed record](coordinate-an-assignment.md#verify-the-committed-record) where applicable. Supply the range, criteria, evidence, risks and gaps for [independent review](coordinate-an-assignment.md#run-a-batch). Verify and independently review each corrective batch too.

### Details

After required review and corrections, follow [Merge a task branch](merge-a-task-branch.md) for authorized delivery. Keep conditional reviews open through the [pilot evidence check](#when-the-required-build-is-unavailable).

## If it goes wrong

[Reconcile an interrupted commit](refresh-and-recover.md#if-it-goes-wrong) before another attempt. Stop if the checks fail or the staged files differ from the tested edits. Preserve local changes. Resolve the discrepancy with the coordinator and rerun affected checks. Report unavailable checks with the reason and the behavior still unverified.
