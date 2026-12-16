---
title: Build and verify compendium packs
created: 2026-12-13
updated: 2026-12-16
tags: [procedure, foundry, packs]
status: draft
source: Foundry generalized template, package manifest, build instructions and content compatibility rules at the installed revision
---

# Build and verify compendium packs

## When to use

Use this for a system or module that ships a changed pack, including translated content. Start with the [project’s build and validation commands](../../AGENTS.md#commands), a clean output location and a disposable test environment. Before opening a world or capturing a live baseline, apply [preflight](verify-a-data-migration.md#before-the-first-trigger) and [live permissions](run-live-foundry-checks/run-live-foundry-checks.md#steps). Verify source and output paths and [write authority](refresh-and-recover.md#before-a-consequential-action) before running commands. Installation requires [separate authorization](deploy-to-live.md).

## Steps

1. **Identify the pack.** Find its declaration in `system.json` or `module.json`. Record the package ID, pack name, path and document type. Locate the source entry and its [stable identity](../architecture/content-and-compatibility.md). Choose a field that will distinguish the new output from the old build.
2. **Capture a baseline.** For an existing entry, keep a previously saved reference from a supported version and note what it opens. For example, a link to a renamed item should open the same item under its new name. For a new entry, select a caller that should find it.
3. **Build in isolation.** Run the project’s documented build in the assigned checkout, away from installed packs. Record the command, source revision, any working changes and output identity. Identify the pack in the actual release layout, including any packaging step.
4. **Inspect a copy.** Keep the original output untouched. Copy the closed pack to a disposable location before opening it with a database reader or running a validator that might write. Run the project’s validation command on the copy. See the [pack inspection warning](../gotchas.md). Compare the emitted entry’s identity, type and expected fields with the source.
5. **Prepare the consumer.** Check the [first trigger](verify-a-data-migration.md#before-the-first-trigger) on the new build too. For identity, meaning or format changes verify the transition on disposable copies before testing migrated links. Preserve the baseline and confirm the installed build and world before the first trigger, including launch. Reuse the migration observations for the same case.
6. **Check the result.** On an authorized test installation of that build, follow [live checks](run-live-foundry-checks/run-live-foundry-checks.md). Open the entry from its pack. For an existing entry, follow the saved reference through its usual consumer after any required migration. For a new entry, exercise the caller from step 2.
7. For translated content, check the promised languages using the project’s approved conventions. Include the [locale checks](../principles/languages.md#checks) when active and applicable.

## Check it worked

TODO: unverified in this project. Record the checked revision, outcome and remaining gaps.

Record the pack, build and entry in the feature or bug record or [surviving report](deploy-to-live.md#record-the-outcome) after freeze. Compare expected and emitted fields and the expected and actual document opened by the consumer. Report build, inspection and live observations separately. Mark a missing test build or older reference pending when required.

## If it goes wrong

- If the build path overlaps installed data or a required command is unknown, stop and confirm the project’s procedure with the operator.
- If the pack is stale, compare the manifest path, build inputs and packaged output. If inspection touched the release copy, preserve the evidence. Rebuild from the recorded inputs when authorized and verify the new artifact before requesting fresh installation approval.
- If an existing link breaks, preserve the old fixture. Trace the identity change against the agreed contract, including [saved data compatibility](../principles/saved-data-compatibility.md) where active and applicable.
- For missing builds follow the [pilot procedure](commit-and-test.md#when-the-required-build-is-unavailable). For interrupted writes or live failures [reconcile before retrying](deploy-to-live.md#if-it-goes-wrong).
