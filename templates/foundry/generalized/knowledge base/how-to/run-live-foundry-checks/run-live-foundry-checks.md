---
title: Run live Foundry checks
created: 2026-12-07
updated: 2026-12-13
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

1. **Identify the build.** Read the [test world and deployment details](../../../AGENTS.md#what-this-is). Match the installed package ID and version to its manifest and record the deployed revision. For a built package, also match the build identifier to that revision using the project’s delivery record or the operator’s confirmed delivery report. Consult the [installed and served file checks](../deploy-to-live.md#check-it-worked) to confirm the build. A live check alone grants no permission to update it. If the intended build is unavailable or its origin cannot be confirmed, record the available build and mark the check pending. Stop before exercising that case.

2. **Check the world.** For a system, confirm the world runs that system. For a module, confirm the host system is supported and the module is enabled in that world.

3. **Prepare the case.** Identify the action, the expected result, and the starting state needed to tell whether it worked. Use a disposable scene, document or other fixture when the action changes game state. Record relevant starting values such as a setting, a document field or the user's permissions.

4. **Join with the required roles.** Use an approved account for each role the case needs. For a [cross-client check](#check-multiple-clients), use independent sessions and confirm the scene and permissions in each. If the action depends on active-GM automation, confirm that the active GM is connected and has loaded the tested build. [Client reloads](../deploy-to-live.md#check-it-worked)

5. **Exercise the normal entry point.** Perform the action through the sheet, chat card, macro, or canvas control named in the case. Observe what the initiating client sees and what each affected client sees. For a state change, read the resulting value from the affected document, setting or control. Watch the browser console throughout the check. During a manual run, open it with F12. Record any red error as a failure.

6. **Check persistence when required.** If the acceptance criterion includes a browser reload, player rejoin, or return to a scene, perform each required transition separately. Confirm the intended scene and inspect the same fixture or visible result after each transition.

### Check multiple clients

Use these cases as applicable during steps 4–6. Use independent sessions with the same disposable fixture. Preserve the visibility limits for each role. Record which role requests the action, which client may write and who may read the result. Watch each console.

1. For a shared write, note the starting value from an authorized client. Trigger the action once. Check the intended subject and count the effects. For example, spending one charge with a GM and player connected should reduce the total by one. Try a denied request and verify no mutation. If a request waits for confirmation, identify the permission needed to request that action. A player may be allowed to request a GM write without direct edit access. With test authorization, revoke the required permission while the dialog is open. Verify that the requester is now ineligible under project policy, then try to confirm and check that the action makes no change.
2. For a retry, use the project’s supported test path to replay the same operation. Compare its result with a fresh authorized action. Where applicable, repeat after a GM handover and check that only unfinished effects run. Include the [safe retry cases](../../principles/authorized-writes-and-safe-retries.md#checks) when the rule is active and applicable.
3. For restricted results, compare what the sender, recipient and excluded viewer can see, including fields available to each client. With approved test permissions, exercise a follow-up after revocation and again after reload. Compare each result with the project’s visibility policy. Include the [visibility checks](../../principles/information-visibility.md#checks) when active and applicable. Record the outcome without copying restricted values.
4. Restore the agreed test configuration after the comparison, including after an interruption. If a necessary role, isolated session or fixture is missing, keep the affected observations pending and report any cleanup still needed.

## Check it worked

TODO: unverified in this project. Record the checked revision, outcome and remaining gaps.

Record the tested revision, build identifier when applicable, Foundry version, world and fixture once per build in the relevant feature or bug record. For a read-only inquiry, report the observations directly. Give each role and action its own result.

| Role and action | Expected | Observed | Result |
|---|---|---|---|
| <role and action> | <visible behavior or state change> | <what appeared, value before and after, or last step reached> | Pass / Fail / Pending — <reason> |

## If it goes wrong

- If the required build, world, role, or fixture is unavailable, mark the affected step **Pending** and give the reason.
- If the action produces a result that contradicts the expectation, mark it **Fail** and record what happened.
- If a later step is blocked, preserve earlier observations. A player rejoin and a browser reload can have different outcomes.
- Keep credentials and private account identifiers out of reports. Store raw screenshots, traces, and browser profiles outside the repository and Foundry `Data/`.
