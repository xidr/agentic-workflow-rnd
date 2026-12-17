---
title: Use Playwright MCP for Foundry checks
created: 2026-11-24
updated: 2026-12-17
tags: [procedure, foundry, playwright, validation]
status: draft
source: Foundry generalized template, live Foundry checks and configured Playwright MCP tools at the installed revision
---

# Use Playwright MCP for Foundry checks

## When to use

Use Playwright MCP to drive a browser for a [live Foundry check](run-live-foundry-checks.md). Before starting a browser, navigating, joining or reconnecting, complete [live setup](run-live-foundry-checks.md#steps) through step 3 and [migration preflight](../verify-a-data-migration.md#before-the-first-trigger). For live reproduction, [declare the pre-fix case](../commit-and-test.md#establish-a-live-baseline) before even starting the browser. A restored session could join automatically. Hold the trigger on any uncertainty.

## Steps

1. **Choose the connection.** Confirm authorized automation, accounts and [private storage](../refresh-and-recover.md#before-a-consequential-action) for profiles and captures. Recheck intent and grants immediately before each effect. Use the Playwright MCP actions exposed in the current client when they provide the session isolation and output location the case needs. For multiple roles, use a separate browser context or profile per role. Two tabs in one context share sign-in state.

2. **Use stdio only if needed.** If the client already meets the requirements, skip to joining the world. Otherwise follow [Connect through stdio](#connect-through-stdio) on the configured host.

3. **Join the world.** Set a repeatable viewport with `browser_resize` and open the join page with `browser_navigate`. Take a `browser_snapshot` and wait for the account selector. Use its current reference with `browser_select_option`, then use `browser_click` to join with the approved account. After `/game` loads, confirm the role, scene, permissions, actual settings, module states and loaded build in each session. Reconfirm those values on each client after an authorized [configuration switch](run-live-foundry-checks.md#compare-configurations). Follow [live steps 4–6](run-live-foundry-checks.md#steps), including console errors from startup.

4. **Inspect the relevant surface.** Use `browser_snapshot` for sheet fields, dialogs, warnings, and chat controls. Take a fresh snapshot after navigation or a UI change before acting on a control reference. For rendered canvas content, use `browser_take_screenshot` and inspect the image from the relevant role's session. Use `browser_console_messages` to inspect errors during the check.

5. **Record and close.** Record each role's action and observation using the [live-check reporting format](run-live-foundry-checks.md#check-it-worked). [Reconcile cleanup](run-live-foundry-checks.md#reconcile-cleanup). When safe and authorized, close each test browser with `browser_close`, stop any fallback processes you started, and keep retained artifacts in the private output location.

### Connect through stdio

1. With permission to use this fallback on the Foundry host, inspect the configuration with `codex mcp get playwright`. Keep configuration values private. Use the configured command, Chromium arguments and environment.
2. Start a separate MCP server per role with `--isolated --output-dir <private-directory>`. Use a distinct private directory outside repositories, worktrees, releases and Foundry `Data/` for each.
3. Connect an MCP client to each process. Send `initialize` and wait for the response. Send `notifications/initialized`, then call `tools/list`.
4. Use the returned schemas for `tools/call`. Keep the processes running through the scenario and close them in step 5.

## Check it worked

TODO: unverified in this project. Record the checked revision, outcome and remaining gaps.

Use a concrete acceptance criterion from this project. For a permission check, exercise the same control with each relevant role and record what each can see or change. For a visual change, capture the affected surface before and after the action. Record reload and rejoin separately when both are part of the case. Tie each result to the verified setup on that client. Give each unrun case its intended setup, Pending reason and next action.

## If it goes wrong

- **Failed expectation or console error.** Record Fail, preserve the observation and follow [live recovery](run-live-foundry-checks.md#if-it-goes-wrong) even for a declared symptom. Stop before any further trigger.
- **Isolation or private storage is unavailable.** Stop and report the case pending. [Reconcile effects and cleanup](run-live-foundry-checks.md#if-it-goes-wrong) before closing processes or repeating an interrupted action.
- **The server is configured but browser actions are missing.** Check which actions the current client exposes. For stdio, confirm that initialization completes and `tools/list` returns the browser actions.
- **The join control is missing or a reference is stale.** Check whether an earlier attempt took effect or could still arrive. [Apply retry safeguards](../refresh-and-recover.md#if-it-goes-wrong) before acting again. When safe, wait for the page or dialog to finish loading and use a fresh snapshot.
- **A reload reaches the canvas but the intended scene does not return.** Record where navigation stopped and which observations are still pending.
