---
title: "Check a Foundry system in its test world"
created: 2026-12-07
updated: 2026-12-17
tags: [procedure, foundry, system, verification]
status: draft
source: Foundry system template, package guide and live checks at the installed revision
---

# Check a Foundry system in its test world

## When to use

Choose a system-owned workflow from the [system guide](../topics/system/_overview.md). Include affected rule variants and public extensions.

## Steps

For a bug, [plan the baseline and repeat](commit-and-test.md#verify-a-fix) before any trigger. Before launch, enablement, join, reload or reconnect, follow [Run live Foundry checks](run-live-foundry-checks/run-live-foundry-checks.md) for permissions, setup and execution. Complete [migration preflight](verify-a-data-migration.md#before-the-first-trigger) before the first possible write, even on startup. For changes to a pack or its translations, callers or saved references, [choose the pack checks](build-and-verify-compendium-packs.md#steps) before exposure. Keep a saved reference from a supported earlier build for affected existing entries.

1. Match the world's active system ID to `system.json` and the installed build to the revision under test. Record the test world and Foundry version.
2. Pick a disposable fixture and write down the starting state, user action and expected result. Identify each setup required for affected rule variants or public extensions. For example, choose an editable field on a system sheet and specify what each variant should save.
3. Exercise the normal entry point with the intended role. Compare the visible result with the expectation. For affected pack entries, [check the entry and its caller](build-and-verify-compendium-packs.md#check-the-consumer), including older links. For a write, close and reopen the same document and read the value again. For a read-only action, inspect its displayed result.
4. Repeat the same applicable action for each variant or extension. Follow the [configuration checks](run-live-foundry-checks/run-live-foundry-checks.md#compare-configurations) before each switch and confirm actual settings and loaded builds on every client afterward. After a migration, reopen or reload affected data in the disposable world and compare stored and displayed values with the expected mapping.

## Check it worked

TODO: unverified in this project. Record the checked revision, outcome and remaining gaps.

Use the [live-check result table](run-live-foundry-checks/run-live-foundry-checks.md#check-it-worked) for each role and action in each applicable setup. Identify unrun cases and the next action. [Reconcile cleanup](run-live-foundry-checks/run-live-foundry-checks.md#reconcile-cleanup) and report any remaining changes.

## If it goes wrong

Hold an unsafe trigger. Mark missing prerequisites and untested cases pending with reasons. For failures or interrupted checks follow [live recovery](run-live-foundry-checks/run-live-foundry-checks.md#if-it-goes-wrong) before any retry or cleanup.
