# Simulate gameplay

Exercise a gameplay sequence through real project code without opening a Foundry world.

1. Define the starting state, actions and expected results from the acceptance criteria.
2. Use the project's test tools in the assigned checkout. Control randomness and mock only the Foundry dependencies you need.
3. Invoke the actual handlers in sequence. Check intermediate state, final state and side effects.
4. Try relevant variations such as denied permissions, duplicate events, cancellation or undo. Repeat from a clean fixture.

For example, start with two charges, use an ability and check that one charge remains. Cancel the next use and verify that the remaining charge is preserved.

The implementing Developer or Lead keeps useful scenarios as regression tests. Independent QA removes temporary scripts and reports missing coverage to the Lead.

## Limits

Report expected and observed results, mocked dependencies and any checks you could not run. If the project lacks a usable test harness, flag the gap.

Simulated events cannot confirm actual hook delivery, rendering, persistence or network synchronization. Follow [Verify changes](verify-changes.md) for live QA and reporting.
