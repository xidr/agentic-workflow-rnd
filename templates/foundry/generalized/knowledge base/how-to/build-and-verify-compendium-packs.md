---
title: Build and verify compendium packs
created: 2026-12-13
updated: 2026-12-17
tags: [procedure, foundry, packs]
status: draft
source: Foundry generalized template, package manifest, build instructions and content compatibility rules at the installed revision
---

# Build and verify compendium packs

## When to use

Use this when a pack or its translations change, or when a change affects how a caller saves or opens a pack reference. [Choose the checks](#steps) before running a build.

## Steps

Identify the exact pack in `system.json` or `module.json`. Record the package ID, pack name, path and document type. Locate the entry and its [stable identity](../architecture/content-and-compatibility.md). Compare the change with a trusted baseline and select every applicable path.

| What changed? | Checks to run |
|---|---|
| Only a caller or saved reference | Establish that the pack is [unchanged](#verify-an-unchanged-pack). Check the old reference through the [consumer](#check-the-consumer). |
| Pack inputs, build process, identity or output | [Build in isolation and inspect](#build-and-inspect) even if identical entries are expected. Check the consumer too. |
| Translations | [Trace where they ship](#check-translations). Include pack production for changes emitted into the pack. |
| Pack and caller together | Build and inspect the shipped pack. Verify the changed caller separately on that same build. |

Keep all locally required builds and checks. Inspect any required pack output. Before any command, verify the [project instructions](../../AGENTS.md#commands), input and output paths and [write authority](refresh-and-recover.md#before-a-consequential-action). When names are translation keys, check for [collisions](../gotchas.md) across all inputs before combining them. Installation requires [separate authorization](deploy-to-live.md).

**Preserve the baseline before exposure.** For an existing entry, retain a reference saved by a supported earlier build and record the exact entry it opened. For a new entry, choose a representative caller. Before any possible live trigger, including capturing a baseline or opening a world, complete [migration preflight](verify-a-data-migration.md#before-the-first-trigger) and [live setup](run-live-foundry-checks/run-live-foundry-checks.md#steps).

### Verify an unchanged pack

Compare the trusted inputs and released content with the candidate. Check the manifest declaration, source entries, translations built into the pack, builder, dependencies, options and packaging. Match the actual shipped pack and entry to that baseline using the release inventory, artifact identity and contents. For a database reader or validator, inspect only a disposable copy of the closed pack. Check separately shipped translations on their own path.

If equivalence is established, skip the rebuild and distinguishing field unless local rules require them. Continue to [consumer checks](#check-the-consumer). If evidence is missing, leave equivalence Pending and investigate the [build path](#build-and-inspect). Hold any claim that depends on the missing comparison.

### Build and inspect

1. **Set expectations.** Compare source and intended changes. For an expected difference, name a distinguishing field or identity and its old and new values. For a new entry, compare prior absence with its expected identity and fields. Record any agreed migration. For identical output, explain why equality is expected.
2. **Build in isolation.** Use clean output in the assigned checkout, away from installed packs. Record the pinned inputs, tool versions, command, source revision, working changes and build log. Follow the actual packaging step to the release inventory. Match the produced and shipped artifacts. These records must establish freshness even when bytes match.
3. **Inspect a copy.** Keep the original release untouched. Copy the closed release pack to a disposable location before opening it with a database reader or validator. Run the project's validation command on the copy. Compare emitted identity, type and expected fields with the source, baseline and agreed changes. Check the distinguishing value whenever a change is expected. See the [pack inspection warning](../gotchas.md).

### Check translations

Verify each affected artifact in all promised locales, including the agreed fallback. When changed translations are emitted into a pack, [build and inspect](#build-and-inspect) the translated entries. For separately shipped translations, run their own production and validation steps and check the released files against the target entries. Establish [pack equivalence](#verify-an-unchanged-pack) before skipping a pack build.

Follow [locale checks](../principles/languages.md#checks) where active and applicable. During [consumer checks](#check-the-consumer), compare each affected entry with its intended text through the normal caller.

### Check the consumer

1. Recheck preflight before the first possible trigger on the new build, including launch. For a change to identity, meaning or format, [test the transition](verify-a-data-migration.md#test-the-transition) on disposable copies before testing migrated references. Preserve the originals. Reuse migration evidence only for the same verified case.
2. On an authorized test installation, follow [live checks](run-live-foundry-checks/run-live-foundry-checks.md). Confirm the build, world, role and [applicable configurations](run-live-foundry-checks/run-live-foundry-checks.md#compare-configurations). Open the exact entry directly from the pack.
3. For an existing entry, follow the previously saved reference through the affected caller after any required migration. Check the intended target by identity, including any approved mapping. For example, an old link to a renamed item must open that same item under its new name. For a new entry, exercise the selected caller. Record each observation separately.

## Check it worked

TODO: unverified in this project. Record the checked revision, outcome and remaining gaps.

Record the pack, builds, entry and evidence in the feature or bug record or [surviving report](deploy-to-live.md#record-the-outcome) after freeze. Report build, inspection and live results separately. Explain why a step is inapplicable. Compare expected and shipped content and the expected and actual target. A missing required input, earlier reference or test build is **Pending** with the reason and next action. An observed mismatch, including stale output or a wrong target, is **Fail**. An offline walkthrough cannot establish a live result.

## If it goes wrong

- If the build path overlaps installed data or a required command is unknown, stop and confirm the project’s procedure with the operator.
- Hold exposure if production or inspection fails or the shipped artifact is uncertain. For a stale pack, compare the manifest path, build inputs and packaged output. If inspection touched the release copy, preserve the evidence. Rebuild from the recorded inputs when authorized and verify the new artifact before requesting fresh installation approval.
- If an existing link breaks, preserve the old fixture. Trace the identity change against the agreed contract, including [saved data compatibility](../principles/saved-data-compatibility.md) where active and applicable.
- For missing builds follow the [pilot procedure](commit-and-test.md#when-the-required-build-is-unavailable). For interrupted writes or live failures [reconcile before retrying](deploy-to-live.md#if-it-goes-wrong).
