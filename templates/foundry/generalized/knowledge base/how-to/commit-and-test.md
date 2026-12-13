---
title: "Check and commit a package change"
updated: 2026-12-13
tags: [git, testing, workflow]
status: draft
---

# Check and commit a package change

## Codex checks

In the assigned package checkout, use the commands listed in its `AGENTS.md`. Apply each row that matches the change. Record what you ran, the result, the tested revision, and any check still pending.

| Change | Evidence for the batch |
|---|---|
| Package behavior, rules, tests or shared tooling | Exercise each affected entry point. Run the configured full suite before batch review and the applicable lint checks. For a bug, [verify the fix](#verify-a-fix). |
| Pack sources, builders or translations | Run the project's build and validation steps for the affected content. Inspect the emitted pack or translated entries. |
| Markdown | Run the knowledge checks in the receiving project’s authoring guide and follow changed routes from its agent entry point. Include planner-assigned architecture notes in the feature batch checks. When the architect [delegates a documentation build](../../CODEX.md#delegated-work), the architect runs these checks after registering the builder’s pages. |
| Codex role settings | Parse the changed TOML profiles and check the effective model, effort and compaction settings. When a CLI launcher is configured, exercise its argument forwarding. |
| Behavior observable only in Foundry | Use the [live procedure](run-live-foundry-checks/run-live-foundry-checks.md) on the authorized build and record the role, action and result. |

After a rebase or deployment, reuse a result only when its files, dependencies and execution environment are equivalent. Rerun affected checks and identify any behavior that still requires the installed build.

## Verify a fix

These checks apply even when no principles are active.

1. Start with a failing test that reproduces the reported behavior. Preserve the assertions that expose it. Never weaken or remove a test to obtain a pass.
2. When only a running world can reproduce the bug, explain why and use the [live procedure](run-live-foundry-checks/run-live-foundry-checks.md) for both observations in place of an automated test. If the required build, role or fixture is unavailable, record the missing observation as pending. Report the gap and keep the bug open.
3. Run the same case after the change and require the expected result. Cover changed behavior with an applicable regression check. Record the entry point, inputs, tested revisions and both outcomes in the [bug record](../templates/bug.md#fix).
4. If a failure remains and its cause cannot be resolved, stop, record the reason and tell the user. Apply any additional [regression evidence](../principles/regression-evidence.md) obligations when that principle is active.

## Details

Use the project's commit conventions. Inspect the staged diff and record the tested commit. Follow [merge a task branch](merge-a-task-branch.md) for delivery.
