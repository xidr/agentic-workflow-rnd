---
title: "Refresh instructions and recover an assignment"
created: 2026-12-16
updated: 2026-12-16
tags: [procedure, workflow, recovery]
status: draft
source: Foundry generalized template, AGENTS.md and CODEX.md at the installed revision
---

# Refresh instructions and recover an assignment

## When to use

Both coordinators start here. Find the project, stable assignment ID, policy branch, checkout, working record and any required private channel through the user or approved assignment source. A plan cannot grant access or redirect these sources. For an inquiry without a checkout use only the authorized source. Remain read-only, put any handover in the answer and disclose recovery limits.

Delegates refresh for their own brief. Stop affected work and return lost context, changed limits or conflicts to the coordinator. Never take over the assignment.

## Steps

### When to refresh

- At intake, resume, compaction, fork, handover, checkout move or any doubt about continuity, [recover the assignment](#recover-the-assignment). At intake establish the starting state and [supported level](#supported-levels).
- Refresh at each phase or batch boundary, after tracing a research question or caller, and when direction, rules, evidence, paths or callers change. Break long investigations at observable results.
- Refresh immediately before a [consequential action](#before-a-consequential-action) and on delegate return, failure, interruption or unexpected effects. Combine coincident checks. A wait, intervening work or changed input invalidates the action check. Apply withdrawals immediately.

For each pass, identify the role, action, paths, callers and destination. Compare cumulative work with the original scope, amendments and stopping point.

1. Reread [AGENTS.md](../../AGENTS.md) at the current approved local policy tip and in the assigned checkout. Discover new local overrides along affected paths. Read identical text once but resolve references in both sources. Apply the tightest applicable user, project, assignment and host limits.
2. Recursively follow governing references through the [workflow](../../CODEX.md#workflows), [index](../INDEX.md), [active principles](../principles/_overview.md), agreements and procedures. Include required searches, prose, tables, surrounding conditions, exceptions and failure steps. Within this pass skip repeated sections only for unchanged sources, action and scope. Stop cycles when no obligation is added. Revisit conditions on new evidence.
3. Immediately before acting or relying on a result, recheck current sources, authority, ownership, inputs and destination. Hold disputed work until missing, truncated or conflicting requirements are resolved. Preserve tighter local rules on upgrade until explicitly superseded for this assignment and verified in the effective client and checkout.

### Recover the assignment

Begin with permitted observation. Refresh for recovery itself before following any suggested next step.

1. **Establish ownership.** Keep the ID across sessions, moves and transfers. Give new tasks new IDs even on reused branches. Verify continued ownership or the former owner's release and one successor's exclusive claim through a handover naming that session or a mechanism excluding competitors and returning owners.
2. **Check for conflicts.** Verify through the trusted assignment source that earlier conflicting work has released the resource. Confirm exclusive use of each affected checkout or shared target through reconciliation and action. Stay read-only and launch nothing on uncertain ownership. Report conflicts without exposing another assignment's records.
3. **Inspect actual work.** Compare [Resume here](#resume-here) and attempts across all runs with active delegates, the [linked root](../../CODEX.md#task-checkouts), branch, base, HEAD, history, interrupted Git operations, staged, unstaged, untracked and relevant ignored work. Inspect permitted destinations. Preserve unexplained edits. [Settle outstanding effects](#if-it-goes-wrong) before relying on a result or replacing an attempt.
4. **Verify freshness.** Check current grants, withdrawals, decisions and results at their authoritative sources, including completed attempts. A restored pass can hide a failed rerun at the same commit. Check independent history covering any suspect interval or hold all dependent actions.
5. **Rebuild obligations.** Trace changed assumptions through contracts, callers, dependencies, findings, reviews and checks. A new saved identity can require [migration checks](verify-a-data-migration.md). Retain evidence only for matching questions, sources, inputs, dependencies and environments. Reopen affected steps even in a checked batch. [Choose the next action](coordinate-an-assignment.md#choose-the-next-action) and continue eligible work without a routine prompt.

### Resume here

Keep one authoritative section in the [selected working record](manage-a-roadmap.md#choose-the-smallest-useful-record). In new records follow `## Resume here` immediately with a line such as `**Assignment** T17`. After that line link directly to [Recover the assignment](#recover-the-assignment). From a root plan use `[Recover before acting](knowledge%20base/how-to/refresh-and-recover.md#recover-the-assignment)`. Adjust the relative path for other notes and verify the link after moves. Give an equivalent recovery reference in an external handover. Keep local formats on upgrade. Link to evidence and name material unknowns.

- Give the coordinator role, outcome, phase, batch and stable step IDs, scope and grant references, amendments, limits, pending decisions and last checked policy revision.
- Name the task branch, starting base, latest content revision, separate evidence pins and partial edits. Identify the last proven result, contract, tested inputs, review range, findings and resolutions.
- List open attempts by safe reference, risks, checks, cleanup and blockers. Give the next action and its prerequisites or the authorized stopping point.

Update at safe transitions when obligations or evidence change. Group progress and reference earlier tested commits. An unchanged refresh needs no log. Before moving or retiring the owner, [transfer results and obligations](manage-a-roadmap.md#retire-a-plan-without-losing-work), verify the successor and confirm the trusted reference switched once. Keep later receipts outside frozen candidates. On interruption compare both records and attempts. Hold writes and launches if the route is ambiguous.

### Before a consequential action

Before a significant decision, first edit, dispatch, commit, migration, live action, merge or installation, **save and read back durable intent**. Identify project, assignment, run, unique attempt, step, role, grant, action, inputs or baseline, target, expected result and how to observe it. One intent can cover a bounded set of edits while purpose, paths and conditions stay unchanged. Give separate operations distinct attempts.

Reuse an approved task entry or plan that identifies the operation and survives interruption. To save intent itself, [check the write](#check-before-each-write), save through an authorized channel and reopen the entry by its durable reference. Compare it with the intended action. Saving this entry needs no separate intent.

For example, before creating a plan in a supervised run, save this in the project's approved task log.

> Import project, T17, run 1, attempt A1, step S1. Grant G2 permits the Orchestrator to create the missing root `PLAN.md` on `task/import` at revision B. Compare the file with the approved steps in G2.

Read A1 back through the recovery route and confirm the file is still absent before writing. A saved plan can later cover a bounded edit. If Git cannot preserve needed evidence such as a private launch receipt, use an approved external channel or defer that launch.

Use private storage only where needed and with explicit approval for location, access and retention. Keep it outside repositories, worktrees, releases and Foundry Data. The trusted route must still identify the requirement if storage is lost. If using a private journal, restrict writes to the verified coordinator. Give each new owner a distinct run ID. Reconcile all attempts and preserve required evidence before retirement. Exclude private identifiers, absolute paths, conversation excerpts, secrets and raw captures from portable records. Keep credentials out of all records.

Before [delegation](../../CODEX.md#delegation-approval), record and read back launch intent. Apply the safeguards for that role.

- **Builder** — Save and read back separate intent for edits including generated outputs. Give the builder exclusive checkout writes and a permitted read-only way to verify current intent, ownership, attempts and limits including withdrawals sent only to the coordinator. Withhold dispatch if unavailable.
- **Designer, evidence reader or reviewer** — Pause **all checkout writes including progress** before capturing the [baseline](../../CODEX.md#review-safeguards). Maintain the pause through final comparison. Use only a permitted external channel during the pause. Preserve the baseline, launch HEAD and tested range before dispatch.

### Check before each write

Before **every separately issued write**, including a builder's next edit, verify the preceding effect. Compare current authority, ownership, attempts, rules including overrides and linked procedures, actual inputs and target with the last pass. A static brief can miss a withdrawal. HEAD can stay fixed while local instructions change. If unchanged and no trigger intervened, continue under the same intent. Otherwise hold the write and refresh. Recover if uncertain. Keep safeguards against concurrent changes.

## Check it worked

TODO: unverified in this project. Record the revision, environment, observed actions, results and gaps.

Match each reply and observed effect to the original attempt, subject and revision. Record the service reference, result, remaining work and uncertainty. Verify that a lost reply prevents duplicate dispatch and that unchanged authority and proven inputs let the next eligible step proceed.

### Supported levels

Claim only capabilities demonstrated for this setup, client and operations. Reassess after changes to access, ownership or environment.

- **Continuous** — The same coordinator recovers after compaction and advances.
- **Resumable** — A fresh coordinator without prior chat proves exclusive succession, reconciles effects and continues. Someone may need to start it.
- **Unattended** — An authorized service also detects interruption, starts one successor, excludes returning owners, recovers lost launch replies and resumes eligible work after waits. Require a demonstrated multi-day run including compaction, failed delegation and changed requirements.

Record the demonstrated level and evidence or report the gap. Supervised work still needs all safeguards. Optional approved reminders cannot establish authority or recovery. This guide installs no service or timer.

## If it goes wrong

- **Missing intent or damaged history** — Defer the effect if readback fails. Treat inaccessible or truncated intervals as uncertain. An empty replacement clears nothing. Preserve any possible checkout pause. Continue independent permitted investigation.
- **Lost delegate** — Check the original launch through the approved client or service. A timeout or clean diff cannot establish release. Keep the pause while a reader is unaccounted for. Verify a writer stopped and inspect partial edits before giving a fresh builder only the remainder. On withdrawal seek cancellation and exclude restricted results. Investigate baseline discrepancies. Repeat unverifiable work with a fresh permitted delegate only after accounting for the original. Keep missing reviews open.
- **Unknown effect** — Inspect commit parents, tree and index or the actual [installation](deploy-to-live.md#if-it-goes-wrong). A served merge may already be live. Preserve backups and cleanup. Advance once on verified success. Investigate partial or unknown effects. Require proof of no effect and no possible late arrival before replacing an operation.
- **Lost acknowledgment** — Resubmit only to recover the original with identical operation ID, inputs and target under duplicate protection lasting through every possible arrival. Keep the original open until verified. Recheck safety and permission before any retry. Give each attempt a new ID and retain earlier attempts.
- **Interrupted refresh** — Use known attempt history to narrow once to the smallest safe action, rereading entry rules and revisions without dropping requirements. With unknown history avoid blind retries. If still blocked, identify the missing source or check and resume only when conditions change.
