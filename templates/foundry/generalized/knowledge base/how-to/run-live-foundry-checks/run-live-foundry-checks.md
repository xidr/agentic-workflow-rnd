---
title: Run live Foundry checks
created: 2026-12-07
updated: 2026-12-16
tags: [procedure, foundry, validation]
status: draft
source: Foundry generalized template, AGENTS.md test environment and live checks at the installed revision
---

# Run live Foundry checks

## When to use

Use a live check when an acceptance criterion depends on a running Foundry world. Examples include which controls a player can use, what another client sees in chat, how a template appears on the canvas, which actor receives an update, and whether a result survives a reload.

For shared actions or restricted results, include applicable checks from the active [write and recovery](../../principles/authorized-writes-and-safe-retries.md) and [visibility](../../principles/information-visibility.md) rules.

Choose a case from the project’s smoke checklist, the feature’s acceptance criteria or the [bug reproduction steps](../../templates/bug.md#how-to-reproduce). For browser automation, also use [Playwright MCP for Foundry checks](use-playwright-mcp-for-foundry.md).

## Steps

1. **Confirm the case.** From [project settings](../../../AGENTS.md#what-this-is) and current grants verify the world, roles, actions, fixtures, permitted writes, operating window and cleanup owner. Respect [pilot limits](../deploy-to-live.md#keep-the-pilot-restricted). Before any possible trigger, including startup, enabling, browser access, joining or reconnecting, follow [migration preflight](../verify-a-data-migration.md#before-the-first-trigger). Check through the operator without triggering the action.

2. **Confirm the target.** Match the manifest, package ID and version to the [installed and served build](../deploy-to-live.md#check-it-worked) using the delivery report, revision and any artifact identity. Confirm the host system, enabled modules and required dependencies. For a system match the active system ID. For a module verify host support and enablement for the intended case. If the intended build is unavailable or unconfirmed, record what is present and mark the case pending. Stop before exercising it. A [pilot installation](../commit-and-test.md#when-the-required-build-is-unavailable) needs separate approval.

3. **Prepare the case.** Identify the expected result and starting state. Use an approved disposable fixture for writes. Capture relevant starting settings, fields and permissions before any change, including implicit writes. [Revalidate and record intent](../refresh-and-recover.md#before-a-consequential-action) immediately before each effect, including setup, reload, rejoin and cleanup. Start console monitoring before startup or connection.

4. **Join with the required roles.** Use approved accounts and [independent sessions](#check-multiple-clients). Confirm role, scene, permissions and loaded build on each client, including the active GM for automation. If startup or joining is itself the trigger, observe it as the action in step 5. On a stale or uncertain client, stop further actions and keep the intended check pending. Preserve observed errors and [reconcile possible startup effects](../refresh-and-recover.md#if-it-goes-wrong) and [cleanup](#reconcile-cleanup) before any reload, rejoin or retry.

5. **Exercise the normal entry point.** Perform the action through the sheet, chat card, macro, or canvas control named in the case. Confirm the actual writer for changes, including active-GM automation. Observe what the initiating client sees and what each affected client sees. For a state change, read the resulting value from the affected document, setting or control. Watch the browser console throughout the check. During a manual run, open it with F12. Record any red error as a failure.

6. **Check persistence when required.** If the acceptance criterion includes a browser reload, player rejoin, or return to a scene, perform each required transition separately. Confirm the intended scene and inspect the same fixture or visible result after each transition.

### Check multiple clients

Use these cases as applicable during steps 4–6. Use independent sessions with the same disposable fixture. Preserve the visibility limits for each role. Record which role requests the action, which client may write and who may read the result. Watch each console.

1. For a shared write, note the starting value from an authorized client. Trigger the action once. Check the intended subject and count the effects. For example, spending one charge with a GM and player connected should reduce the total by one. Try a denied request and verify no mutation. If a request waits for confirmation, identify the permission needed to request that action. A player may be allowed to request a GM write without direct edit access. With test authorization, revoke the required permission while the dialog is open. Verify that the requester is now ineligible under project policy, then try to confirm and check that the action makes no change.
2. For a retry, use the project’s supported test path to replay the same operation. Compare its result with a fresh authorized action. Where applicable, repeat after a GM handover and check that only unfinished effects run. Include the [safe retry cases](../../principles/authorized-writes-and-safe-retries.md#checks) when the rule is active and applicable.
3. For restricted results, compare what the sender, recipient and excluded viewer can see, including fields available to each client. With approved test permissions, exercise a follow-up after revocation and again after reload. Compare each result with the project’s visibility policy. Include the [visibility checks](../../principles/information-visibility.md#checks) when active and applicable. Record the outcome without copying restricted values.

### Reconcile cleanup

After any case, including a single-client test, check actual effects and ownership against the recorded baseline. After interruption [recover first](../refresh-and-recover.md#recover-the-assignment). Have the authorized owner restore only agreed changes while permission still holds. If permission was withdrawn, another actor changed the fixture or an operation remains uncertain, hold affected cleanup. Verify the resulting state and report residual changes and who owns them.

## Check it worked

TODO: unverified in this project. Record the checked revision, outcome and remaining gaps.

Record the tested revision, build identity, Foundry and host versions, modules, world and fixture once per build. Use safe references in the feature or bug record or the [surviving report](../deploy-to-live.md#record-the-outcome) after freeze. For a read-only inquiry report observations directly. Give each role and action its own result.

| Role and action | Expected | Observed | Result |
|---|---|---|---|
| <role and action> | <visible behavior or state change> | <what appeared, value before and after, or last step reached> | Pass / Fail / Pending — <reason> |

## If it goes wrong

- If the required build, world, role, or fixture is unavailable, mark the affected step **Pending** and give the reason.
- If the action produces a result that contradicts the expectation, mark it **Fail** and record what happened. [Stop further updates and coordinate recovery](../deploy-to-live.md#if-it-goes-wrong) on failure.
- If a later step is blocked, preserve earlier observations. A player rejoin and a browser reload can have different outcomes.
- After an interrupted startup or write, inspect the fixture and outstanding attempts by permitted observation. A new join could write again. [Reconcile cleanup](#reconcile-cleanup) and resume only through a proven safe authorized path.
- Keep credentials and private account identifiers out of reports. Use [approved private storage](../refresh-and-recover.md#before-a-consequential-action) for raw screenshots, traces and profiles.
