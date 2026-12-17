---
title: Shared Foundry gotchas
created: 2026-12-07
updated: 2026-12-17
tags: [foundry, gotchas]
status: active
---

# Shared Foundry gotchas

These template warnings suggest checks for your version. A [local finding](how-to/write-notes.md#record-a-gotcha) links to project evidence. Run state-changing checks only on authorized disposable fixtures.

- **ApplicationV2 windows can outgrow the viewport.** In Foundry 14.369 an auto-height window can be positioned before asynchronous content finishes loading. Open it at the smallest supported viewport, wait for the content and check that the bottom controls are still reachable.
- **Babele translations keyed by name can collide within a pack.** Two entries from different sources can receive the same translation. For name-based mappings, check for duplicate keys across all inputs to the pack, including in content-only modules. Open both affected entries in the target language and compare each with its intended text. [Locale checks](principles/languages.md#checks)
- **Chat cards can reveal a private roll.** A visible message can have hidden content. On v14, check `message.isContentVisible` before rebuilding the card from flags. Compare the fields and rendered result available to the sender, recipient and excluded viewer. Check the audience of follow-ups, including after access changes. Apply the agreed policies for new disclosures and historical results separately. [Visibility checks](principles/information-visibility.md#checks)
- **Compendium source edits can miss the shipped pack.** [Rebuild and inspect the pack](how-to/build-and-verify-compendium-packs.md#steps) and check the changed entry in the release build. Opening a LevelDB pack with `classic-level` can rewrite its files. Inspect a disposable copy of the closed pack. Keep the untouched build for [authorized installation](how-to/deploy-to-live.md).
- **Document updates can finish without saving.** In v14, a vetoed `Document#update` can resolve to `undefined`. In a test, veto a required write. Check the return value and the stored record. Confirm that no dependent effect starts and the caller does not report success. [Write and retry checks](principles/authorized-writes-and-safe-retries.md#checks)
- **Hooks can perform the same write on several clients.** Identify the designated writer. Trigger the hook once with two clients connected and check for one stored effect. A queue in one tab cannot order writes in another. Where supported, repeat with two sessions of the designated user. If GM handover is supported, retry the same operation as the next GM and check for duplicates. [Multiple clients](how-to/run-live-foundry-checks/run-live-foundry-checks.md#check-multiple-clients)
- **Object updates can retain deleted keys.** On v14, updating a stored object or flag with `{}`, or omitting a key from the update, can merge with the existing value. Use the field deletion or replacement operation supported by the target version. Re-read the document and check that the old key is absent.
- **Stale editors can overwrite a newer save.** Open a record in two sessions. Save in one, submit the untouched editor in the other and reopen the record. Check that the newer value survived. For an ApplicationV2 sheet that replaces a ProseMirror editor on redraw, also type a draft and trigger a redraw before saving. Check for lost text or an unintended write against the project’s draft policy.
- **Unlinked tokens can leave an effect on the wrong actor.** A world actor lookup by ID returns the base actor. Resolve the token’s own actor for a token-specific write. Have one unlinked token target another with the same base actor. For a target-only effect, verify that only the original target’s actor changes. Change the selection before resuming a delayed action and repeat the check. [Subject and retry checks](principles/authorized-writes-and-safe-retries.md#checks)
