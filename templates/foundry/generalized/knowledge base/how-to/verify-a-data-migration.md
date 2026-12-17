---
title: Verify a data migration
created: 2026-12-13
updated: 2026-12-17
tags: [procedure, foundry, migration]
status: draft
source: Foundry generalized template, content compatibility and saved data rules at the installed revision
---

# Verify a data migration

## When to use

Check risk before any trigger, including a join on an existing installation. Use the full procedure when a document, flag, setting, schema marker, saved result or pack reference can change shape, meaning or identity. Identify [supported inputs and readers](../architecture/content-and-compatibility.md), the migration owner and the expected handling of unsupported inputs.

## Steps

### Before the first trigger

For a live bug baseline, [define the symptom and isolation](commit-and-test.md#establish-a-live-baseline) before testing. A known defect never waives preflight.

1. Trace possible writes in the package, host and dependencies, including unchanged startup hooks. For example, an active GM joining an unmarked world could set a schema version. Identify the earliest trigger, including installation with immediate client access, launch, module enablement, browser navigation, automated tests, join, reload or reconnect. Coordinate protection with the operator before exposure.
2. Confirm [current authority and intent](refresh-and-recover.md#before-a-consequential-action) for the actual effects, role, data, time window and cleanup. An approved world cannot authorize an [installation](deploy-to-live.md#prepare-the-destination) or migration. Recheck before each trigger. If migration is ruled out, return to the applicable checks.
3. If migration is possible, prepare [approved disposable copies](#test-the-transition) with an untouched baseline. Keep the installation isolated until ready to test. Use the same preflight for that test. A disposable scene cannot isolate world-wide effects. Before a transition on real data require successful verification, separate explicit authority, a recoverable backup and an agreed restoration procedure. If risk, target, permission or safeguards are uncertain, hold the trigger and mark the case pending.

### Test the transition

1. **Choose representative inputs.** Include each supported older shape, an already current record and an unsupported case when its handling is defined. For an existing pack entry, include a [previously saved reference](build-and-verify-compendium-packs.md#steps) even when only the reader changes. Record the old and new builds and relevant Foundry and host versions.
2. **Preserve the originals.** Before the new reader or migration can touch them, keep an untouched baseline and make fresh working copies. Keep each input’s type, identity, raw values and expected meaning in a private test fixture. Use sanitized examples in shared notes. For example, capture both the saved quantity and the quantity shown on the sheet.
3. **Verify the target before the trigger.** For offline runs, check the tool revision and copy path. For a live run confirm the disposable world and baseline, [installed and served build](deploy-to-live.md#check-it-worked), host, modules and roles with the operator without triggering the transition. Complete [live setup](run-live-foundry-checks/run-live-foundry-checks.md#steps) through step 3 for this same case. Count its migration preflight once. If proof would require a possible write, stop and mark the case pending.
4. **Trigger the transition.** [Recheck the operation](refresh-and-recover.md#before-a-consequential-action). Follow the project’s migration procedure on the copy, using the normal trigger and authorized role. For a live trigger follow [live steps 4–6](run-live-foundry-checks/run-live-foundry-checks.md#steps) for the transition itself. If startup or joining triggers it, observe that event once. Confirm the loaded build, roles, actual writer, console results and effects on each client. Record any errors and which records changed. Reconcile uncertain effects before continuing.
5. **Read the result.** Compare stored and displayed values with the expected mapping. Follow existing references to their intended subjects. Reopen or reload through the normal consumer using [live checks](run-live-foundry-checks/run-live-foundry-checks.md) when needed.
6. **Check repeat and recovery paths.** Where supported, repeat the trigger on completed records. Simulate interruption on a separate disposable copy using a supported test fixture or harness, then resume. Verify that completed records stay correct and only unfinished work runs. Mark unavailable recovery checks pending.
7. **Check the boundaries.** Confirm current records retain their meaning. Compare unsupported inputs with the agreed fallback or rejection. Report missing policy decisions before treating a result as correct. After every live case, including a failed or interrupted trigger, [reconcile cleanup](run-live-foundry-checks/run-live-foundry-checks.md#reconcile-cleanup) and report any outstanding work.

## Check it worked

TODO: unverified in this project. Record the checked revision, outcome and remaining gaps.

For each input, record the starting version, expected and observed meaning, saved identity, consumer, reload and any retry results. Link permitted evidence from the feature or bug record or use the [surviving report](deploy-to-live.md#record-the-outcome) after freeze. Before proposing to remove legacy support, follow the project’s approved requirements. Include the [reader retirement checks](../principles/saved-data-compatibility.md#checks) when that principle is active and applicable.

## If it goes wrong

Stop on unexpected data loss, a broken reference or a repeated effect. Preserve the baseline and failed copy privately. Record the first divergent value and the last completed step. [Reconcile effects](refresh-and-recover.md#if-it-goes-wrong) through permitted observation before any retry, including a new join. Use a fresh copy or documented recovery path only when safe and authorized. For a live failure [stop updates and coordinate recovery](deploy-to-live.md#if-it-goes-wrong). Apply [live failure handling](run-live-foundry-checks/run-live-foundry-checks.md#if-it-goes-wrong) even for a reproduced defect. Report which supported inputs still need the legacy reader.
