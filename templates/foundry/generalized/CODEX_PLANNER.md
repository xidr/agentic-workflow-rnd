# Planner workflow for Codex

The **Orchestrator** (Planner) owns implementation through the authorized stopping point. Start with the [project rules](AGENTS.md#hard-rules), [refresh and recovery](knowledge%20base/how-to/refresh-and-recover.md) and [assignment mandate](knowledge%20base/how-to/coordinate-an-assignment.md#establish-the-mandate). Confirm the [active writer mode](knowledge%20base/how-to/coordinate-an-assignment.md#activation). Use the [Orchestrator guide](knowledge%20base/how-to/work-as-a-planner.md) to define the outcome. Answer inquiries read-only. A planning request ends with the plan. At intake establish what history recipients already have for any [planned delivery](knowledge%20base/how-to/merge-a-task-branch.md#check-history-before-distribution).

## Architecture checkpoint

Before a finished feature plan, follow the [planning checkpoint](knowledge%20base/how-to/architecture/run-the-architect.md#planning-checkpoint). Trace affected callers, saved effects and checks to the owner. Cite a sufficient contract and proceed. Leave private implementation choices with the authorized writer.

For a gap, including one discovered mid-build, [resolve it within the assignment](knowledge%20base/how-to/coordinate-an-assignment.md#resolve-a-contract-gap). Pause affected work, account for the writer and preserve partial edits. [Choose the permitted route](knowledge%20base/how-to/architecture/consult-an-architect.md#choose-the-route). In supervised mode you can commission Level 4 and [adjust Levels 1–3 with the Architect](knowledge%20base/how-to/architecture/consult-an-architect.md#reconcile-levels-14). Retain overall integration. [Designer proposals](CODEX_ARCHITECT.md#delegate-a-design) remain advisory. Integrate the result and obtain fresh independent Difficult review of consequential contracts before adoption. Verify the [committed decision and reader route](knowledge%20base/how-to/coordinate-an-assignment.md#verify-the-committed-record) before dependent implementation.

Use the [question](knowledge%20base/how-to/architecture/run-the-architect.md#architect-prompt) and [return fields](knowledge%20base/how-to/architecture/resolve-a-planner-architecture-question.md#return-message) here or for an agreed separate consultation. Respect a mandatory local handoff or Architect-only designer grant. Retain responsibility for the feature and [recheck the answer](knowledge%20base/how-to/architecture/run-the-architect.md#resume-planning) before use.

## Approve the plan and first batch

Show the outcome, exclusions, affected paths, ordered steps, batch boundaries, writer, builder tier if applicable and destination before editing. Include acceptance checks through each normal entry point and any compatibility or migration work. Check [delegation limits](CODEX.md#delegation-approval) and obtain [protected edit approval](AGENTS.md#knowledge-base) before assigning or making such edits.

Apply [the user's decision rights](knowledge%20base/how-to/coordinate-an-assignment.md#who-can-decide) to the cumulative change. Honor explicit plan and first-batch checkpoints. An existing execution grant covers the first batch and [later eligible work](knowledge%20base/how-to/coordinate-an-assignment.md#choose-the-next-action) through its stated end without repeated approval.

| Builder tier in delegated mode | Choose for |
|---|---|
| Routine | A local precedent with direct checks |
| Standard | Work across components or investigation within known contracts |
| Difficult | Design, migration, concurrency or compatibility risks |

## Record the plan

Follow [Task checkouts](CODEX.md#task-checkouts) before any setup write or host request. Confirm the assignment and run the applicable [setup](AGENTS.md#commands). Use the [smallest suitable record](knowledge%20base/how-to/manage-a-roadmap.md#choose-the-smallest-useful-record). For implementation, commit one temporary root `PLAN.md` at the authorized start unless the [small fix procedure](knowledge%20base/how-to/manage-a-roadmap.md#handle-a-small-fix) applies. Preserve existing plans and resolve conflicts first.

[Connect the plan to any roadmap](knowledge%20base/how-to/manage-a-roadmap.md#connect-the-roadmap-to-the-plan). Give batches and steps stable checkbox IDs. Maintain one verified [Resume here](knowledge%20base/how-to/refresh-and-recover.md#resume-here). Supply absolute paths only in authorized briefs. Check portable records for private details before each commit.

## Build and verify a batch

1. **Check eligibility.** [Refresh](knowledge%20base/how-to/refresh-and-recover.md#when-to-refresh) and compare the latest scope, owner branch, prerequisites, findings and actual inputs before each dependent transition. For fixes preserve the [failing case](knowledge%20base/how-to/commit-and-test.md#verify-a-fix) before changing behavior.
2. **Use the assigned writer.**
   - **Supervised** — Write the authorized steps yourself, including small fixes, corrections, registration and finish. Check [intent, preceding effects and current limits](knowledge%20base/how-to/refresh-and-recover.md#before-a-consequential-action) before each request. Preserve caller evidence separately. Withhold the next operation if supervision is lost. No Builder fallback.
   - **Delegated** — Follow [native execution](CODEX.md#native-subagents) for the first build, each correction and any finish assignment. [Save and reopen separate launch and edit intents](knowledge%20base/how-to/refresh-and-recover.md#before-a-consequential-action). Withhold dispatch unless the builder can [check current restrictions before each write](knowledge%20base/how-to/refresh-and-recover.md#check-before-each-write), including withdrawals sent only to you. Give a fresh builder exclusive writes for the assigned steps, callers and checks. Include lasting notes where practical. On return, confirm the writer stopped and compare unstaged edits and evidence with the [brief](CODEX.md#delegated-work). Handle shared registration yourself.
3. **Verify.** Run every matching [check category](knowledge%20base/how-to/commit-and-test.md#codex-checks) and [project command](AGENTS.md#commands), including the configured full suite where required before review. Record outcomes by caller and criterion. Check [authority and prerequisites for live tests](knowledge%20base/how-to/run-live-foundry-checks/run-live-foundry-checks.md) before any trigger.
4. **Commit.** If the exact build needs installation, check [conditional review prerequisites](knowledge%20base/how-to/commit-and-test.md#when-the-required-build-is-unavailable) first. Defer only checks requiring that installation. Stage only approved changes in scope. Compare the tested edits, index and committed tree. Check for local inputs hiding omissions. Record the immediate parent, tested commit, commands, results and gaps.
5. **Separate pilot exposure from acceptance.** Before a pilot installation, obtain [independent review](#review-each-batch) of the bounded candidate and apply [delivery controls](#finish-and-deliver). Keep the batch open and block dependent expansion until deferred evidence passes fresh independent review. Apply the [pilot and caller rule](knowledge%20base/principles/refactor-pilot-and-caller-verification.md) separately to expansion and closure. For further authorized work [resume on an isolated descendant](knowledge%20base/how-to/manage-a-roadmap.md#continue-after-a-frozen-pilot).

## Review each batch

Read the committed diff and results. Preserve stricter local rules. In delegated mode keep any approved Markdown-only exception within its recorded scope. In supervised mode require fresh independent review of every commit. Choose a fresh [native reviewer](CODEX.md#native-subagents) independently of builder tier and diff size. Record the tier and reason with the tested commit. Use the most consequential credible failure.

| Reviewer tier | What could break? |
|---|---|
| Routine | Local behavior covered by a direct regression check and a clear precedent |
| Standard | Agreement between callers or components within an established contract |
| Difficult | Shared contracts, event ordering, cancellation, compatibility, migration or recovery from partial failure |

Follow [batch review](knowledge%20base/how-to/coordinate-an-assignment.md#run-a-batch) and [review safeguards](CODEX.md#review-safeguards). Pause all checkout writes including progress before capturing the baseline. Maintain the pause through final comparison. Give the reviewer the exact range, steps, criteria, risks, callers and check results. Reassess the tier and repeat with a fresh reviewer if risk broadens. [Follow a review through interruption](knowledge%20base/how-to/refresh-and-recover.md#follow-a-review-through-interruption) when the launch revision differs from the tested commit or a reply goes missing.

[Resolve findings](knowledge%20base/how-to/coordinate-an-assignment.md#resolve-findings) against the criteria and preserve each disposition. Use the same writer mode for corrections. Verify, commit and review each correction with a new independent reviewer and, only in delegated mode, a fresh builder. Close the batch only after required work, checks, commit, review and resolution. [Recompute what can proceed](knowledge%20base/how-to/coordinate-an-assignment.md#choose-the-next-action) even within a phase.

After the pause, separate progress updates from substantive commits. In supervised mode obtain independent review for each progress commit too. In delegated mode the [coordinator diff check](knowledge%20base/how-to/coordinate-an-assignment.md#run-a-batch) covers eligible progress changes. Keep the final receipt in a permitted surviving report so recording it needs no further review.

## Finish and deliver

1. Verify lasting records, including [calibration](knowledge%20base/how-to/commit-and-test.md#codex-checks) where required. Complete remaining substantive edits yourself in supervised mode. Only in delegated mode assign a finish builder. Apply the same approval, registration, verification and review steps.
2. Reconcile the base. [Transfer evidence and obligations](knowledge%20base/how-to/manage-a-roadmap.md#retire-a-plan-without-losing-work) before removing the task plan. Compare the final diff and inspect newly disclosed history. Recheck changed inputs and obtain fresh review for changed work or risk. In supervised mode [review every rewritten commit](knowledge%20base/how-to/commit-and-test.md#reuse-a-result) against its new parent. Verify the surviving route without the plan. Report the exact candidate, results and open checks at the agreed stop.
3. For authorized delivery follow [merge](knowledge%20base/how-to/merge-a-task-branch.md) and [installation](knowledge%20base/how-to/deploy-to-live.md) procedures. Require explicit approval for each exact operation, including isolated pilots and directly served updates. Record installation outside the frozen commit before live checks. Report merge, installation, served files and runtime observations separately. Leave service operations, restoration and pushes to the user.
4. [Recover uncertain effects](knowledge%20base/how-to/refresh-and-recover.md#if-it-goes-wrong) before retrying. Keep cleanup visible and apply [checkout release](knowledge%20base/how-to/merge-a-task-branch.md#release-a-worktree) separately.
