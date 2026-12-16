---
title: "Bug: short statement of what goes wrong"
created: YYYY-MM-DD
updated: YYYY-MM-DD
tags: [bug, area]
status: open          # open | investigating | fixed | wontfix | outdated
source: reporting role and channel or check
---

<!-- After resolution follow the bug move instructions in Write notes. Repair links in both directions. -->

# Bug: short statement of what goes wrong

## Where

- **Entry point:** where the issue appears, such as a setting, sheet, macro or pack
- **Action:** which control or operation triggers the issue
- **Environment:** test world, host system and relevant documents or enabled packages
- **Version:** deployed package version or revision and Foundry version

## How to reproduce

1. Starting state: fixture, permissions and relevant values.
2. What you do, one action per step.
3. …

## Expected

What should have happened, with numbers where possible.

## Actual

Describe the symptom, observed values and frequency. Summarize relevant errors or captures without private data. Keep raw artifacts outside the repository and Foundry `Data/`.

## Notes

Optional workaround, onset or other affected fixtures.

## Tried and failed

Record each attempt and why it failed in one line.

## Fix

Identify the cause and change, including the commit or pull request. Name the regression test or explain why only a live check can reproduce the issue.

- **Before** — Failing revision, inputs, role, action and observed result against the expectation above. Capture this baseline before changing behavior.
- **After** — Changed revision, same case and observed result. Record Pass, Fail or Pending by caller with evidence, reasons for gaps and who will follow up.

For live reproduction use the [live results table](../how-to/run-live-foundry-checks/run-live-foundry-checks.md#check-it-worked) for both builds. Keep the report open until required checks pass. Before moving a report that owns the checkpoint, [transfer the checkpoint](../how-to/manage-a-roadmap.md#handle-a-small-fix). Keep later receipts outside a frozen candidate.

## Resolution

For `wontfix` or `outdated`, explain why the report was closed and omit unused fix prompts. For a verified fix, omit this section. Link any successor or decision when applicable.
