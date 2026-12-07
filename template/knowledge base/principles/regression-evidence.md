---
title: Regression evidence
created: 2026-12-03
updated: 2026-12-04
tags: [principles, testing]
status: active
source: shared agent instructions and commit-and-test procedure
---

# Regression evidence

Start a bug fix with a test that reproduces the failure. Run it before and after the fix so the evidence shows the change in behavior. When the bug can only be reached in a running Foundry world, explain why in the bug report's Fix section and record the results of the applicable Foundry checks. Add a test with each rule change.

Preserve the assertions that expose a failure. Never delete or weaken a test to make it pass. Run targeted checks for the behavior each step touched. For CLI and native Codex, follow the [Codex checks](../how-to/commit-and-test.md#codex-checks) for each batch, rebase and deployment. Other workflows run the full suite before committing any change beyond Markdown. Run lint when `script/`, `test/` or `tools/` changes. Markdown-only changes use the documentation checks.

Report the checks run and their outcomes. If a failure remains and you cannot fix its cause, stop, record why in the bug report and tell the user.

[Agent instructions](../../AGENTS.md#hard-rules) · [Checks and commands](../how-to/commit-and-test.md#details)
