---
title: "Check and commit a package change"
updated: 2026-12-15
tags: [procedure, git, testing, workflow]
status: draft
source: Foundry generalized template, AGENTS.md commands and CODEX.md delegated work at the installed revision
---

# Check and commit a package change

## When to use

Check a batch before review or delivery. Builders run assigned checks and [leave edits unstaged](../../CODEX.md#delegated-work). The [planner](../../CODEX_PLANNER.md#build-and-verify-a-batch) owns feature commits. An [architect](../../CODEX_ARCHITECT.md#return-a-planner-decision) commits only on a separate documentation assignment.

## Steps

1. Verify the assigned checkout, branch and starting revision. Compare the changed paths with the assignment.
2. Choose the checks below. For a bug, [investigate the symptom](#investigate-a-bug) and capture the failing case before changing behavior.
3. Run the applicable [project commands](../../AGENTS.md#commands) from the checkout root. Record the inputs and results. Builders return their evidence to the coordinator here.
4. As the coordinator responsible for this commit, compare the edits with the tested changes. Stage only approved files. Inspect `git diff --cached` and follow the project’s commit conventions. Commit the verified batch.

### Codex checks

In the assigned package checkout, use the commands listed in its `AGENTS.md`. Apply each row that matches the change. Record what you ran, the result, the tested revision, and any check still pending.

| Change | Evidence for the batch |
|---|---|
| Package behavior, rules, tests or shared tooling | Exercise each affected entry point. Run the configured full suite before batch review and the applicable lint checks. For a bug, [verify the fix](#verify-a-fix). |
| Pack sources, builders or translations | Run the project's build and validation steps for the affected content. [Check the emitted pack](build-and-verify-compendium-packs.md) or inspect translated entries in the promised locales. |
| Saved formats, meanings or identities | [Verify a data migration](verify-a-data-migration.md) with older inputs and current readers. |
| Markdown | Run the knowledge checks in the [authoring guide](write-notes.md#check-it-worked) and follow changed routes from its agent entry point. Include planner-assigned architecture notes in the feature batch checks. When the architect [delegates a documentation build](../../CODEX.md#delegated-work), the architect runs these checks after registering the builder’s pages. |
| Codex role settings | Parse the changed TOML files. Compare [native profiles](../../CODEX.md#native-subagents) with the intended names, instructions, model settings and local restrictions. Check that the [designer](../../CODEX_ARCHITECT.md#delegate-a-design) accepts only the main architect’s brief, returns read-only advice and leaves independent review to a fresh reader. Check [chat defaults](../../CODEX.md#models-and-auto-compaction) separately. Report actual agent sessions separately from configuration checks. |
| Behavior observable only in Foundry | Use the [live procedure](run-live-foundry-checks/run-live-foundry-checks.md) on the authorized build and record the role, action and result. |

After a rebase or deployment, reuse a result only when its files, dependencies and execution environment are equivalent. Rerun affected checks and identify any behavior that still requires the installed build.

### Investigate a bug

Respect the [read-only boundary](../../AGENTS.md#hard-rules) during investigation. Request permission before any reproduction that needs a write.

1. Search for the symptom in the [index](../INDEX.md) under Open bugs or the local reports section, `bugs/fixed/` and [shared gotchas](../gotchas.md). If the index has a package guide, follow it to the system or module gotchas. Include any local topic that owns the symptom. Identify the entry point, version, role, starting state and expected result.
2. Compare the observed behavior with a known working case. Trace the caller through the first value, decision or write that differs. Distinguish a suspected cause from one supported by evidence.
3. For an investigation, report the evidence and gaps without changing files or game state. Stop here unless a fix is authorized.
4. For an authorized fix, follow the [planner workflow](work-as-a-planner.md). Update or create the [bug record](../templates/bug.md) within scope. Preserve the failing case and unsuccessful attempts. After verification, follow [resolution and registration](write-notes.md#feature-and-bug-evidence).

### Verify a fix

These checks apply even when no principles are active.

1. Start with a failing test that reproduces the reported behavior. Preserve the assertions that expose it. Never weaken or remove a test to obtain a pass.
2. When only a running world can reproduce the bug, explain why and use the [live procedure](run-live-foundry-checks/run-live-foundry-checks.md) for both observations in place of an automated test. If the required build, role or fixture is unavailable, record the missing observation as pending. Report the gap and keep the bug open.
3. Run the same case after the change and require the expected result. Cover changed behavior with an applicable regression check. Record the entry point, inputs, tested revisions and both outcomes in the [bug record](../templates/bug.md#fix).
4. If a failure remains and its cause cannot be resolved, stop, record the reason and tell the user. Apply any additional [regression evidence](../principles/regression-evidence.md) obligations when that principle is active.

## Check it worked

TODO: unverified in this project. Record the checked revision, outcome and remaining gaps.

The coordinator records the tested commit with `git rev-parse HEAD` and its parent, if any, with `git rev-parse HEAD^`. Compare `git show --stat HEAD` and the committed diff with the verified edits. Include commands, results and any gaps in the review brief.

### Details

After the required review and corrections, follow [Merge a task branch](merge-a-task-branch.md) for authorized delivery.

## If it goes wrong

Stop if the checks fail or the staged files differ from the tested edits. Preserve local changes. Resolve the discrepancy with the coordinator and rerun affected checks. Report unavailable checks with the reason and the behavior still unverified.
