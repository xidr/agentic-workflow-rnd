---
title: "Check a Foundry system in its test world"
created: 2026-12-07
updated: 2026-12-07
tags: [foundry, system, verification]
status: draft
---

# Check a Foundry system in its test world

Choose a system-owned workflow from the [system guide](../topics/system/_overview.md). Use [Run live Foundry checks](run-live-foundry-checks/run-live-foundry-checks.md) for session setup, permissions and reporting.

1. Match the world's active system ID to `system.json` and the installed build to the revision under test. Record the test world and Foundry version.
2. Pick a disposable fixture and write down the starting state, user action and expected result. For example, choose an editable field owned by the system on a document sheet and specify what the saved value should be.
3. Exercise the normal entry point with the intended role. Compare the visible result with the expectation. For a write, close and reopen the same document and read the value again. For a read-only action, inspect its displayed result.
4. If the change affects a rule variant, migration or public extension, exercise the affected contract as well. For example, open an older saved document in a disposable test world and check that its fields retain their intended meaning.

Record the role, fixture, expected result and observation in the feature or bug record using the [live-check result table](run-live-foundry-checks/run-live-foundry-checks.md#check-it-worked). Mark a case pending if the required world, build or fixture is unavailable.
