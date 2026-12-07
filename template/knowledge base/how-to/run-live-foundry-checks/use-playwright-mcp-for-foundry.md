---
title: Use Playwright MCP for Foundry checks
created: 2026-11-24
updated: 2026-12-07
tags: [how-to, foundry, playwright, validation]
status: draft
source: Adapted from the Dynamic Token Mask browser verification on 2026-11-23
---

# Use Playwright MCP for Foundry checks

## When to use

Use Playwright MCP to drive a browser for a [live Foundry check](run-live-foundry-checks.md). Start with the world, deployed revision, fixture, roles, and expected behavior identified in that procedure.

## Steps

1. **Choose the connection.** Use the Playwright MCP actions exposed in the current client when they provide the session isolation and output location the case needs. For multiple roles, use a separate browser context or profile per role. Two tabs in one context share sign-in state.

2. **Connect through stdio when needed.** On the Foundry host, inspect the Playwright configuration with `codex mcp get playwright`. Use the configured command, Chromium arguments, and environment. For independent roles, start one MCP server process per role with `--isolated --output-dir <private-directory-outside-Data>`. Give each process its own output directory. Connect an MCP client to each process, send `initialize`, wait for the response, send `notifications/initialized`, then call `tools/list`. Use the returned schemas for `tools/call`. Keep the processes alive through the scenario.

3. **Join the world.** Set a repeatable viewport with `browser_resize` and open the join page with `browser_navigate`. Take a `browser_snapshot` and wait for the account selector. Use its current reference with `browser_select_option`, then use `browser_click` to join with the approved account. After `/game` loads, confirm the intended role and scene in each session.

4. **Inspect the relevant surface.** Use `browser_snapshot` for sheet fields, dialogs, warnings, and chat controls. Take a fresh snapshot after navigation or a UI change before acting on a control reference. For rendered canvas content, use `browser_take_screenshot` and inspect the image from the relevant role's session. Use `browser_console_messages` to inspect errors during the check.

5. **Record and close.** Record each role's action and observation using the [live-check reporting format](run-live-foundry-checks.md#check-it-worked). Close each test browser with `browser_close`, stop any fallback processes you started, and keep retained artifacts in the private output location.

## Check it worked

The following Rogue Trader examples are pending browser checks.

### Fate warning in chat

Use two independent player sessions with Owner permission on the same explorer. Give the explorer at least one Fate point and record the starting total.

1. As the first player, make a failed public skill roll.
2. As the second player, choose **Roll again with Fate** on that card and inspect the warning.
3. Reread the explorer's Fate total. Record both the warning shown to the second player and the total after the attempt.

The expected result is a warning that only the roll's author or the GM can change the card, with the Fate total unchanged. [Tests and Fate checklist](../../test/SMOKE.md#after-tests-and-fate)

### Blast on the canvas

Trigger the automatic Blast case as the player with an active GM connected. Inspect a screenshot from each role and record what each sees of the blast circle. Separately, use a snapshot in the player's session to inspect the evasion controls on the chat card. [Combat checklist](../../test/SMOKE.md#combat)

## If it goes wrong

- **The server is configured but browser actions are missing.** Check which actions the current client exposes. For stdio, confirm that initialization completes and `tools/list` returns the browser actions.
- **The join control is missing or a reference is stale.** Wait for the page or dialog to finish loading, take a fresh snapshot, and select the control from that snapshot.
- **A reload reaches the canvas but the intended scene does not return.** Record where navigation stopped and which observations are still pending.

On 2026-11-23, the Dynamic Token Mask module check exercised the configured stdio connection, joined its test world, and captured the browser view. The player rejoined successfully. A separate browser reload reached the canvas and timed out returning to the test scene.