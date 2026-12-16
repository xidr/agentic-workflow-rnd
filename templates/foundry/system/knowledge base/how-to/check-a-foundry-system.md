---
title: "Check a Foundry system in its test world"
created: 2026-12-07
updated: 2026-12-16
tags: [procedure, foundry, system, verification]
status: draft
source: Foundry system template, package guide and live checks at the installed revision
---

# Check a Foundry system in its test world

## When to use

Choose a system-owned workflow from the [system guide](../topics/system/_overview.md). Include affected rule variants and public extensions.

## Steps

Before launch, enablement, join, reload or reconnect, follow [Run live Foundry checks](run-live-foundry-checks/run-live-foundry-checks.md) for permissions, setup and execution. Complete [migration preflight](verify-a-data-migration.md#before-the-first-trigger) before the first possible write, even on startup. If packs or saved references change, begin [pack verification](build-and-verify-compendium-packs.md#steps) before exposure. Keep a saved reference from a supported earlier build for affected existing entries.

1. Match the world's active system ID to `system.json` and the installed build to the revision under test. Record the test world and Foundry version.
2. Pick a disposable fixture and write down the starting state, user action and expected result. For example, choose an editable field owned by the system on a document sheet and specify what the saved value should be.
3. Exercise the normal entry point with the intended role. Compare the visible result with the expectation. For a write, close and reopen the same document and read the value again. For a read-only action, inspect its displayed result.
4. Exercise any affected rule variant or public extension. After a migration, reopen or reload the affected data in the disposable world and compare stored and displayed values with the expected mapping.

## Check it worked

TODO: unverified in this project. Record the checked revision, outcome and remaining gaps.

Use the [live-check result table](run-live-foundry-checks/run-live-foundry-checks.md#check-it-worked) for each role and action. Include the host, tested build, fixture, expectation and observation. [Reconcile cleanup](run-live-foundry-checks/run-live-foundry-checks.md#reconcile-cleanup) and report any remaining changes.

## If it goes wrong

Hold an unsafe trigger. Mark missing prerequisites and untested cases pending with reasons. For failures or interrupted checks follow [live recovery](run-live-foundry-checks/run-live-foundry-checks.md#if-it-goes-wrong) before any retry or cleanup.
