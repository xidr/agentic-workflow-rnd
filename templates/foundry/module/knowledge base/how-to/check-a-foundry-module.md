---
title: "Check an enabled Foundry module"
created: 2026-12-07
updated: 2026-12-14
tags: [foundry, module, verification]
status: draft
---

# Check an enabled Foundry module

Before launching the world or enabling the module, check whether either action could migrate the world’s saved data. If migration is possible, follow the [migration checks](verify-a-data-migration.md#steps) first. Preserve an untouched baseline and confirm the approved disposable world and installed build with the operator. If the migration risk, baseline, world or build is uncertain, stop and mark the case Pending.

Before changing the test configuration, confirm permissions with the operator. Record the initial settings, the role authorized to change them and the role responsible for restoring them. Have the authorized person restore the original settings after the check or any interruption. Mark untested cases Pending with a reason and report any cleanup still needed.

If the change affects a pack or a saved reference to one, start [pack verification](build-and-verify-compendium-packs.md#steps) before launching the world or enabling the module. This procedure also covers system packs. For an affected existing entry, keep a reference saved on a supported earlier build.

Identify each affected contribution in the module’s own package guide. Use [Run live Foundry checks](run-live-foundry-checks/run-live-foundry-checks.md) for session setup, permissions and reporting.

1. In the designated world, record the host system ID and version. Check the module's host requirements, identify the installed module build and match its ID to `module.json`. Confirm that this world has the module enabled and its required dependencies active.
2. Run each applicable case with the intended role for that action.

   | Case | Action and observation |
   |---|---|
   | Runtime behavior | Invoke a control, trigger a registered hook through a user action, or change a documented setting. Record the expected effect and what appeared or changed. For saved state, reopen the affected document or setting and check its value. |
   | Packaged content | For a quick smoke check, open a pack declared in `module.json` from the Compendium Packs directory. Open the affected entry directly, or choose a named example for a general check. Verify the document type and an expected field or piece of content. Record the pack and entry. |

   For each affected existing entry, follow the saved reference through its usual workflow after any required migration. Confirm it still opens the intended entry. If the required reference is unavailable, mark the check Pending.

   When a runtime action uses a changed entry, run both cases on the same build and record the results separately. For example, check a renamed item’s new name in the pack, then use the module’s control to open that same item.

3. If the module promises a fallback for an absent optional package, repeat each affected case with that package disabled in the test world. If the change concerns disabling the module itself, check the documented outcome after deactivation.

Record the host version, module build, role and observation in the feature or bug record using the [live-check result table](run-live-foundry-checks/run-live-foundry-checks.md#check-it-worked). Mark any unavailable host, build or fixture pending.
