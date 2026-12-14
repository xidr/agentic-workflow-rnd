---
title: "Check a Foundry system in its test world"
created: 2026-12-07
updated: 2026-12-13
tags: [foundry, system, verification]
status: draft
---

# Check a Foundry system in its test world

Before launching the world, check whether the installed build could migrate the world’s saved data. If migration is possible, follow the [migration checks](verify-a-data-migration.md#steps) first. Preserve an untouched baseline and confirm the approved disposable world and installed build with the operator. If the migration risk, baseline, world or build is uncertain, stop and mark the case Pending.

Choose a system-owned workflow from the [system guide](../topics/system/_overview.md). Use [Run live Foundry checks](run-live-foundry-checks/run-live-foundry-checks.md) for session setup, permissions and reporting.

1. Match the world's active system ID to `system.json` and the installed build to the revision under test. Record the test world and Foundry version.
2. Pick a disposable fixture and write down the starting state, user action and expected result. For example, choose an editable field owned by the system on a document sheet and specify what the saved value should be.
3. Exercise the normal entry point with the intended role. Compare the visible result with the expectation. For a write, close and reopen the same document and read the value again. For a read-only action, inspect its displayed result.
4. Exercise any affected rule variant or public extension. After a migration, reopen or reload the affected data in the disposable world and compare stored and displayed values with the expected mapping.

Record the role, fixture, expected result and observation in the feature or bug record using the [live-check result table](run-live-foundry-checks/run-live-foundry-checks.md#check-it-worked). Mark a case pending if the required world, build or fixture is unavailable.
