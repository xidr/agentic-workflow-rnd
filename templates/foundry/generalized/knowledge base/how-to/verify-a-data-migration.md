---
title: Verify a data migration
created: 2026-12-13
updated: 2026-12-13
tags: [procedure, foundry, migration]
status: draft
source: Foundry generalized template, content compatibility and saved data rules at the installed revision
---

# Verify a data migration

## When to use

Use this when a supported document, flag, setting, saved result or pack reference changes shape, meaning or identity. Identify the [supported inputs and their readers](../architecture/content-and-compatibility.md), the migration owner and the agreed outcome for unsupported inputs. Use only approved disposable copies. Obtain [installation approval](deploy-to-live.md) before updating any package. Coordinate world launches with the operator.

## Steps

1. **Choose representative inputs.** Include each supported older shape, an already current record and an unsupported case when its handling is defined. For a pack, include a [saved reference](build-and-verify-compendium-packs.md#steps). Record the old and new builds and relevant Foundry and host versions.
2. **Preserve the originals.** Before the new reader or migration can touch them, keep an untouched baseline and make fresh working copies. Keep each input’s type, identity, raw values and expected meaning in a private test fixture. Use sanitized examples in shared notes. For example, capture both the saved quantity and the quantity shown on the sheet.
3. **Verify the target before the trigger.** For offline runs, check the tool revision and copy path. For a live run, confirm the approved disposable world, installed revision, artifact identity when applicable, system and enabled modules with the operator using [deployment evidence](deploy-to-live.md#check-it-worked). Do this before the first launch or enabling the package if either triggers migration. Stop and mark the case pending if the target is uncertain.
4. **Trigger the transition.** Follow the project’s migration procedure on the copy, using the normal trigger and authorized role. Record any errors and which records changed.
5. **Read the result.** Compare stored and displayed values with the expected mapping. Follow existing references to their intended subjects. Reopen or reload through the normal consumer using [live checks](run-live-foundry-checks/run-live-foundry-checks.md) when needed.
6. **Check repeat and recovery paths.** Where supported, repeat the trigger on completed records. Simulate interruption on a separate disposable copy using a supported test fixture or harness, then resume. Verify that completed records stay correct and only unfinished work runs. Mark unavailable recovery checks pending.
7. **Check the boundaries.** Confirm current records retain their meaning. Compare unsupported inputs with the agreed fallback or rejection. Report missing policy decisions before treating a result as correct.

## Check it worked

TODO: unverified in this project. Record the checked revision, outcome and remaining gaps.

For each input, record the starting version, expected and observed meaning, saved identity, consumer, reload and any retry results. Link the evidence from the feature or bug record. Before proposing to remove legacy support, follow the project’s approved requirements. Include the [reader retirement checks](../principles/saved-data-compatibility.md#checks) when that principle is active and applicable.

## If it goes wrong

Stop on unexpected data loss, a broken reference or a repeated effect. Preserve the baseline and failed copy privately. Record the first divergent value and the last completed step. Retry only on a fresh copy or through the documented recovery path. Report which supported inputs still need the legacy reader.
