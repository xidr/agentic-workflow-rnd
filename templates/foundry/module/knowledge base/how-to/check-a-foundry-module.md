---
title: "Check an enabled Foundry module"
created: 2026-12-07
updated: 2026-12-17
tags: [procedure, foundry, module, verification]
status: draft
source: Foundry module template, package guide and live checks at the installed revision
---

# Check an enabled Foundry module

## When to use

Identify each affected contribution in the [module guide](../topics/module/_overview.md). Include both runtime and content checks when both change.

## Steps

For a bug, [plan the baseline and repeat](commit-and-test.md#verify-a-fix) before any trigger. Before launch, enablement, join, reload or reconnect, follow [Run live Foundry checks](run-live-foundry-checks/run-live-foundry-checks.md) for permissions, setup and execution. Complete [migration preflight](verify-a-data-migration.md#before-the-first-trigger) before the first possible write, even on startup. For changes to a pack or its translations, callers or saved references, [choose the pack checks](build-and-verify-compendium-packs.md#steps) before exposure. Keep a saved reference from a supported earlier build for affected existing entries.

1. In the designated world, record the host system ID and version. Check the module's host requirements, identify the installed module build and match its ID to `module.json`. For normal use confirm the module is enabled and all required dependencies are active. A missing required dependency blocks the case.
2. Plan the configurations before acting. For an affected optional integration, test the same action with the integration enabled and in each promised fallback state. Check absence separately when promised. A disabled installation cannot prove absence. Start in either state. Two disabled runs leave the enabled case untested. If deactivating the module itself is in scope, check its documented outcome separately.
3. Before each switch or trigger follow the [configuration checks](run-live-foundry-checks/run-live-foundry-checks.md#compare-configurations). Run each applicable case with the intended role in every required setup.

   | Case | Action and observation |
   |---|---|
   | Runtime behavior | Invoke a control, trigger a registered hook through a user action, or change a documented setting. Record the expected effect and what appeared or changed. For saved state, reopen the affected document or setting and check its value. |
   | Packaged content | For a quick smoke check, open a pack declared in `module.json` from the Compendium Packs directory. Open the affected entry directly, or choose a named example for a general check. Verify the document type and an expected field or piece of content. Record the pack and entry. |

   For each affected existing entry, follow the saved reference through its usual workflow after any required migration. Confirm it still opens the intended entry. If the required reference is unavailable, mark the check Pending.

   When a runtime action opens a pack entry and either one changes, [check the entry and its caller](build-and-verify-compendium-packs.md#check-the-consumer) on the same build and record the results separately. For example, check a renamed item’s new name in the pack, then use the module’s control to open that same item.

## Check it worked

TODO: unverified in this project. Record the checked revision, outcome and remaining gaps.

Use the [live-check result table](run-live-foundry-checks/run-live-foundry-checks.md#check-it-worked) for each role and action in each applicable setup. Identify unrun cases and the next action. [Reconcile cleanup](run-live-foundry-checks/run-live-foundry-checks.md#reconcile-cleanup) and report any remaining changes.

## If it goes wrong

Hold an unsafe trigger. Mark missing prerequisites and untested cases pending with reasons. For failures or interrupted checks follow [live recovery](run-live-foundry-checks/run-live-foundry-checks.md#if-it-goes-wrong) before any retry or cleanup.
