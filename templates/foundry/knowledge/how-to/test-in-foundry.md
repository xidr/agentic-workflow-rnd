# Test in Foundry

## Preparation

- Confirm live testing is approved.
- Consult the [environment reference](../reference/environment.md).
- Identify acceptance criteria and relevant regression scenarios.
- Confirm the designated disposable world and intended revision.

Before assigning live QA, the Lead confirms browser availability and prepares the approved test environment within existing permissions. Record the initial state and counts before making changes and confirm access to the designated test world before handoff.

## Execution

1. Prefer Playwright MCP. Use another browser testing tool if unavailable.
2. Apply browser-local overrides when testing an unserved worktree.
3. Enter the test world and verify the intended changes are loaded.
4. Perform relevant user interactions.
5. Check expected behavior, permissions, edge cases and console errors.

## Testing a worktree before merging

Foundry may serve a different checkout from the assigned worktree.
Use browser-local overrides for supported client-side changes.

Never merge solely to enable QA.

### Browser-local overrides

1. Start an isolated browser session.
2. Identify changed runtime files, including uncommitted and untracked files.
3. Register request interception before entering the game.
4. Override only the required assets.

| Asset | Method |
|---|---|
| JavaScript, CSS, localization | Playwright request interception |
| Handlebars templates | Client-side template registration |

Use `page.route()` and `route.fulfill()` for HTTP resources.
Preserve content types and allow unrelated requests to proceed normally.

For socket-loaded Handlebars templates, compile and register the
worktree templates under their expected paths or partial IDs before use.

### Revision verification

- Compare SHA-256 hashes of overridden responses with worktree files.
- Confirm changed modules and stylesheets are loaded.
- Verify templates and translations through rendered output.
- Account for every changed dependency relevant to the scenario.
- Apply and verify overrides separately for each participating client.

### Limitations

Browser-local overrides cannot independently verify server-side behavior,
package registration, schema initialization, compendiums or world migrations.

World data remains shared.

Report unsupported checks as blocked.

## Multi-repository testing

- Verify the loaded revision of each participating package.
- Confirm enabled and disabled modules for each scenario.
- Verify standalone behavior when shared functionality changes.
- Test data preservation across disabling, editing, reloading and re-enabling when applicable.
- Report tested revision combinations and remaining coverage gaps.

Give disposable fixtures unique names. Track their IDs, any documents they create (including chat cards) and progress outside the browser.

## Interrupted testing

- After reconnecting, confirm the world, account and existing fixtures.
- Reapply any browser-local overrides and verify the loaded revision.
- Check whether the last action took effect before retrying. Resume from the last confirmed state.

## Cleanup

- Remove only confirmed test data, including secondary documents.
- Restore modified settings. The Lead restores the original environment within existing permissions.
- Compare the final state and counts with the recorded baseline. Report any discrepancies.
- Remove overrides and close isolated browser sessions.

## Reporting

- Record the tested revision and overridden assets.
- Distinguish browser-local testing from normally served testing.
- List passed, failed and blocked checks.
- Include reproduction steps and evidence for failures.
- Identify remaining coverage gaps.

Never perform tests against production data.
