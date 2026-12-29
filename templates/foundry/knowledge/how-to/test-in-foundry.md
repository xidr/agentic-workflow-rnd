# Test in Foundry

## Preparation

- Confirm live testing is approved
- Consult the [environment reference](../reference/environment.md)
- Identify acceptance criteria and relevant regression scenarios
- Confirm the designated test world and package version

## Execution

1. Prefer Playwright MCP to open and test Foundry. If unavailable, use another browser testing tool.
2. Enter the test world.
3. Verify that the intended changes are loaded.
4. Perform the relevant user interactions.
5. Check expected behavior and console errors.
6. Test relevant permissions and edge cases.

## Cleanup

- Remove disposable test data
- Restore modified test settings

## Reporting

- List passed, failed and blocked checks
- Include reproduction steps and evidence for failures
- Identify anything that remains unverified

Never perform tests against production data.
