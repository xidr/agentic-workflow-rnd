---
title: Run live Foundry checks
created: 2026-12-07
updated: 2026-12-17
tags: [procedure, foundry, validation]
status: draft
source: Foundry generalized template, AGENTS.md test environment and live checks at the installed revision
---

# Run live Foundry checks

## When to use

Use a live check when an acceptance criterion depends on a running Foundry world. Examples include which controls a player can use, what another client sees in chat, how a template appears on the canvas, which actor receives an update, and whether a result survives a reload.

For shared actions or restricted results, include applicable checks from the active [write and recovery](../../principles/authorized-writes-and-safe-retries.md) and [visibility](../../principles/information-visibility.md) rules.

Choose a case from the project’s smoke checklist, the feature’s acceptance criteria or the [bug reproduction steps](../../templates/bug.md#how-to-reproduce). For live reproduction, [define the baseline and symptom](../commit-and-test.md#establish-a-live-baseline) before any trigger. For browser automation, also use [Playwright MCP for Foundry checks](use-playwright-mcp-for-foundry.md).

## Steps

1. **Confirm the case.** From [project settings](../../../AGENTS.md#what-this-is) and current grants verify the world, roles, actions, fixtures, permitted writes, operating window and cleanup owner. Respect [pilot limits](../deploy-to-live.md#keep-the-pilot-restricted). Before any possible trigger, including startup, enabling, browser access, joining or reconnecting, follow [migration preflight](../verify-a-data-migration.md#before-the-first-trigger). Check through the operator without triggering the action.

2. **Confirm the target.** Match the manifest, package ID and version to the [installed and served build](../deploy-to-live.md#check-it-worked) using the delivery report, revision and any artifact identity. Confirm the host system, enabled modules and required dependencies. For a system match the active system ID. For a module verify host support and enablement for the intended case. If the intended build is unavailable or unconfirmed, record what is present and mark the case pending. Stop before exercising it. A [pilot installation](../commit-and-test.md#when-the-required-build-is-unavailable) needs separate approval.

3. **Prepare the case.** Identify the expected result and starting state. [Plan all applicable setups](#compare-configurations). Use an approved disposable fixture for writes. Capture relevant starting settings, fields and permissions before any change, including implicit writes. [Revalidate and record intent](../refresh-and-recover.md#before-a-consequential-action) immediately before each effect, including setup, reload, rejoin and cleanup. Start console monitoring before startup or connection.

4. **Join with the required roles.** Use approved accounts and [independent sessions](#check-multiple-clients). Confirm role, scene, permissions, actual settings, module states and loaded build on each client, including the active GM for automation. If startup or joining is itself the trigger, observe it as the action in step 5. On a stale or uncertain client, stop further actions and keep the intended check pending. Preserve observed errors and [reconcile possible startup effects](../refresh-and-recover.md#if-it-goes-wrong) and [cleanup](#reconcile-cleanup) before any reload, rejoin or retry.

5. **Exercise the normal entry point.** Perform the action through the sheet, chat card, macro, or canvas control named in the case. Confirm the actual writer for changes, including active-GM automation. Observe what the initiating client sees and what each affected client sees. For a state change, read the resulting value from the affected document, setting or control. Watch the browser console throughout the check. During a manual run, open it with F12. Record any red error as a failure.

6. **Check persistence when required.** If the acceptance criterion includes a browser reload, player rejoin, or return to a scene, perform each required transition separately. Confirm the intended scene and inspect the same fixture or visible result after each transition.

### Compare configurations

List all required setups before starting. Exercise the same affected role and action in each applicable setup, regardless of the initial state. Explain which variants do not apply and why. A gap in coverage gives no permission to change settings or packages.

Before each switch or possible trigger repeat the permission and migration checks in [steps 1–3](#steps). Reconfirm the current settings, permitted effects and cleanup owner. Verify the actual configuration and loaded build on every affected client after each switch. If the switch itself is the trigger, observe it from the start. A denied switch or stale client leaves the intended case Pending. Preserve any observed failure separately.

[Reconcile cleanup](#reconcile-cleanup) after each case, including on interruption. After a failure stop before another switch, trigger or retry and follow [recovery](#if-it-goes-wrong). Preserve the Fail and mark remaining required cases Pending.

### Check multiple clients

Use these cases as applicable during steps 4–6. Use independent sessions with the same disposable fixture. Preserve the visibility limits for each role. Record which role requests the action, which client may write and who may read the result. Watch each console.

1. For a shared write, note the starting value from an authorized client. Trigger the action once. Check the intended subject and count the effects. For example, spending one charge with a GM and player connected should reduce the total by one. Try a denied request and verify no mutation. If a request waits for confirmation, identify the permission needed to request that action. A player may be allowed to request a GM write without direct edit access. With test authorization, revoke the required permission while the dialog is open. Verify that the requester is now ineligible under project policy, then try to confirm and check that the action makes no change.
2. For a retry, use the project’s supported test path to replay the same operation. Compare its result with a fresh authorized action. Where applicable, repeat after a GM handover and check that only unfinished effects run. Include the [safe retry cases](../../principles/authorized-writes-and-safe-retries.md#checks) when the rule is active and applicable.
3. For restricted results, compare what the sender, recipient and excluded viewer can see, including fields available to each client. With approved test permissions, exercise a follow-up after revocation and again after reload. Compare each result with the project’s visibility policy. Include the [visibility checks](../../principles/information-visibility.md#checks) when active and applicable. Record the outcome without copying restricted values.

### Reconcile cleanup

After any case, including a single-client test, check actual effects and ownership against the recorded baseline. On failure [coordinate recovery](../deploy-to-live.md#if-it-goes-wrong) before making any cleanup changes. After interruption [recover first](../refresh-and-recover.md#recover-the-assignment). Have the authorized owner restore only agreed changes while permission still holds. If permission was withdrawn, another actor changed the fixture or an operation remains uncertain, hold affected cleanup. Verify the resulting state and report residual changes and who owns them.

## Check it worked

TODO: unverified in this project. Record the checked revision, outcome and remaining gaps.

Use one table per tested build. Record the revision, installed and served build, Foundry and host versions, relevant module IDs, versions and activation states, settings, world and fixture. Include each client's role and loaded build. Give each role and action its own row.

Record shared inputs once. When anything varies, give each setup a unique label and put it in the first cell of every row. Each observation must resolve to one verified setup. Preserve earlier observations with unknown settings and leave affected claims Pending. Never infer earlier settings from the current ones.

For example, on revision r7, build b7 is installed, served and loaded by the Player client. Foundry 13, host Atlas 1.4, world Demo, map West and grid on are common to these simulated cases.

- **A** — Overlay 2.1 enabled.
- **B** — Overlay 2.1 disabled.

| Role and action | Expected | Observed | Result |
|---|---|---|---|
| A · Player opens map | Route visible | Route shown | Pass |
| B · Player opens map | Plain map | Plain map shown | Pass |

For every required case left unrun, give the intended setup, missing prerequisite, last step reached and next action with its owner. If the switch to B was denied, the B row would read `B · Player opens map | Plain map | Switch denied, action unrun | Pending — operator to confirm access`. Two B results leave A pending.

Use safe references in the feature or bug record or the [surviving report](../deploy-to-live.md#record-the-outcome) after freeze. For a read-only inquiry report observations directly.

## If it goes wrong

- If the required build, setup, world, role or fixture is unavailable, mark each affected case **Pending** with the reason and next action. Explain inapplicable cases separately.
- If behavior contradicts the expectation or a red console error appears, record **Fail** even when it matches the declared symptom. Preserve each error and the actual effects. [Stop further updates and coordinate recovery](../deploy-to-live.md#if-it-goes-wrong) on every live failure. Follow that same stop and notification procedure for wrong installed or served files or an unknown outcome.
- **Reproduced pre-fix defect.** Only for the [authorized disposable baseline](../commit-and-test.md#establish-a-live-baseline), already-authorized offline work may continue in isolation if the declared symptom is the only failure. Shared data or effects beyond the fixture exclude this case. First notify the operator, agree on recovery, meet its obligations and [verify cleanup](#reconcile-cleanup). Rule out unexpected effects and outstanding attempts. Recheck current authority and respect any stricter local limits. For example, the exact declared console error alone can qualify. A second unexpected error still means Fail and blocks that continuation. An unexpected write, lost reply, revoked permission or uncertain cleanup also prevents it.
- Reproduction grants no retry, restore, live update or bug closure. Candidate and [pilot](../deploy-to-live.md#keep-the-pilot-restricted) failures follow normal recovery even if the symptom matches. Keep ordinary pilot access closed until all recovery, review, operator and wider-access conditions are met. Use the [isolated correction procedure](../manage-a-roadmap.md#continue-after-a-frozen-pilot) for a frozen pilot.
- If a later step is blocked, preserve earlier observations. A player rejoin and a browser reload can have different outcomes.
- After an interrupted startup or write, inspect the fixture and outstanding attempts by permitted observation. A new join could write again. [Reconcile cleanup](#reconcile-cleanup) and resume only through a proven safe authorized path.
- Keep credentials and private account identifiers out of reports. Use [approved private storage](../refresh-and-recover.md#before-a-consequential-action) for raw screenshots, traces and profiles.
