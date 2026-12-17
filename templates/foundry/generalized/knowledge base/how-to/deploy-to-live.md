---
title: "Deploy to live"
updated: 2026-12-17
tags: [procedure, foundry, deploy]
status: draft
source: Foundry generalized template, AGENTS.md delivery settings and approvals at the installed revision
---

# Deploy to live

## When to use

Use this for any installation, including an isolated test build. Start with [candidate preparation and approval](merge-a-task-branch.md#steps). If a served merge already installed the build, proceed to [verification](#check-it-worked). [Recover uncertain attempts](#if-it-goes-wrong) first. Use [project settings](../../AGENTS.md#what-this-is) for the actual location, deployment method and server base URL. Identify the package from its manifest.

| Manifest | Installed directory | URL path under the server base URL |
|---|---|---|
| `system.json` | `Data/systems/<id>/` | `systems/<id>/` |
| `module.json` | `Data/modules/<id>/` | `modules/<id>/` |

## Steps

### Switch coordination workflows

For a workflow installation or reversal, check [activation](coordinate-an-assignment.md#activation) separately from the package update below.

1. Obtain the project decision and protected approvals. Rehearse on a populated copy under existing trusted instructions. Preserve local names, guards, authority, checkpoint references and suspensions. Agree the exact revision, exposure, recovery and reversal with the operator.
2. Before final inventory have the operator block starts, resumptions, queued actions and launches on affected routes. Reconcile all clients, owners, pending attempts, effects, review pauses and late arrivals. Admit only separately approved isolated validation. Hold the switch if coverage is incomplete.
3. For each authorized change follow the normal [merge and installation approvals](merge-a-task-branch.md#approve-each-operation). Compare the actual policy tip, installed and served instructions, registered procedures, guard and profiles with the reviewed candidate. On partial or uncertain installation contain both versions. Reconcile actual effects before retrying.
4. With the block in force test **fresh and resumed** clients separately, including a stale session. Check actual instructions, role loading, supervision before writes and disclosures, interruption, recovery, independent review and each intended [consultation route](architecture/consult-an-architect.md#check-it-worked). Prove an old Builder grant stays suspended. Record evidence, gaps and the operator's release by installation, client, role and operation. Keep unverified routes closed.
5. [Recover each assignment](refresh-and-recover.md#recover-the-assignment) with one verified owner before allowing it to resume. To reverse, repeat the controls with new approval. Prove an older reader can recover every restriction, withdrawal, unresolved attempt, finding and obligation through a surviving handover first. Preserve newer evidence and work. Block an unsafe reversal. Restoration and service operations stay with the user.

### Prepare the destination

For workflow changes start the [controlled switch](#switch-coordination-workflows) before altering the policy branch or installation. Keep the operator's block through verification.

1. Match the destination and current state to the approval. Compare incoming and installed files. Record local changes, installed revision, approved full commit and any artifact identity and digest. If the artifact changed, even under the same name, repeat affected checks and obtain fresh approval. Recheck [distribution](merge-a-task-branch.md#check-history-before-distribution) for this destination.
2. Agree with the operator on a recoverable backup, restoration procedure and how to contain exposure before any client could load the update. Use the [pack checks](build-and-verify-compendium-packs.md#steps) to identify affected artifacts. For changed packs and any packs being replaced, confirm worlds using them are closed. Back up the closed packs and inspect disposable copies for local document changes. Resolve differences with the operator.
3. Apply the [first trigger check](verify-a-data-migration.md#before-the-first-trigger) and any [pilot restrictions](#keep-the-pilot-restricted). Have the operator restrict access before installation if another client could load the build immediately. Hold the update if protection is unavailable. Keep clients out until the installed build and safe starting conditions are confirmed.

### Keep the pilot restricted

For a [restricted pilot](commit-and-test.md#when-the-required-build-is-unavailable), agree on clients, roles, worlds, actions, operator, test window, handover and conditions for wider access. [Record the limits](#record-the-outcome) and confirm the operator can enforce them through interruption before installing.

After preflight admit only approved participants for those cases. Keep ordinary access closed during checks, pending independent review, after failure and through recovery. Widen access only after the operator confirms the required checks and review passed and [current approval](merge-a-task-branch.md#approve-each-operation) explicitly covers that transition, build, destination and audience. A pilot-only grant ends at the pilot even on success.

### Install once

Immediately before the update [revalidate the exact operation](merge-a-task-branch.md#approve-each-operation), including any access restrictions. Choose one route.

- **Foundry serves the base checkout.** The [approved fast-forward](merge-a-task-branch.md#steps) performs the installation. If preparing for that merge, return to its final step. After the merge go directly to the checks below.
- **Foundry serves a separate clone.** Follow the [clone checks](#update-a-separate-clone) in that installation. A merge in the source repository alone leaves this installation unchanged.
- **Foundry loads an artifact.** Install the approved build using the project’s release procedure. Preserve the tested artifact and its identity.

### Update a separate clone

Follow the project’s approved update procedure, including its preparation, operator and post-update steps. Apply the checks below at the Git update step. If the procedure is missing or conflicts with these safeguards, stop and resolve the discrepancy with the operator before updating.

1. Confirm the installed root, intended branch and local changes with `git rev-parse --show-toplevel` and `git --no-optional-locks status --short --branch --ignored --untracked-files=all`. Stop on a mismatch or if local work would be at risk.
2. Set `verified_commit` to the full approved commit ID. Confirm `git rev-parse --verify "$verified_commit^{commit}"` prints that exact ID. If unavailable, pause until the operator makes it available through the approved project procedure, then repeat the checks.
3. Require `git merge-base --is-ancestor HEAD "$verified_commit"` to succeed. Stop on divergence or if the clone is ahead. Never reconcile histories in the installation.
4. If already at the approved commit, verify the installation below. Otherwise [revalidate](merge-a-task-branch.md#approve-each-operation) and use the approved procedure to fast-forward to that exact commit. For a direct Git update, run `git merge --ff-only --no-overwrite-ignore "$verified_commit"` in the verified clone only when the procedure calls for it. If the update fails, follow [recovery](#if-it-goes-wrong) before retrying.

## Check it worked

TODO: unverified in this project. Record the checked revision, outcome and remaining gaps.

Stop on any mismatch and [coordinate recovery](#if-it-goes-wrong) before continuing.

1. **Installed.** Confirm the actual package location and affected files. For Git compare the branch and `git rev-parse HEAD` with the approved commit. For releases compare the installed content, source revision and immutable artifact identity. [Record the actual installation](#record-the-outcome) **before live checks**.
2. **Served.** Compare a changed public file at the configured package URL with the tested build. An unchanged manifest is insufficient. For disk-only changes verify installed content and explain why a URL check does not apply.
3. **Loaded.** A served file cannot prove a client loaded it. Coordinate any required relaunch, join or reload with the operator after [preflight](verify-a-data-migration.md#before-the-first-trigger). Run authorized [live checks](run-live-foundry-checks/run-live-foundry-checks.md) on the confirmed build, including relevant GM clients. Close a conditional review only through the [independent evidence check](commit-and-test.md#when-the-required-build-is-unavailable).

### Record the outcome

Use an authorized report outside the frozen commit, discoverable through the [trusted assignment source](refresh-and-recover.md#resume-here) after checkout removal. Record each attempt and expected versus actual destination, build, merge, installation, served files and live results separately. Preserve the [live table](run-live-foundry-checks/run-live-foundry-checks.md#check-it-worked) per build, including the setup behind each observation and the reason and next action for each Pending case. Retain the review receipt, restrictions, cleanup, outstanding checks and owners. Use safe references. Keep private details and raw captures in [approved private storage](refresh-and-recover.md#before-a-consequential-action).

A receipt alone needs no further review. Preserve the approved candidate. Later project evidence or status edits need a separately authorized, verified and reviewed change with its own delivery approval. Keep [bugs open and outstanding acceptance visible](write-notes.md#feature-and-bug-evidence) until required evidence exists.

## If it goes wrong

- **Unmet conditions.** Hold installation on mismatched inputs or missing protection, permission or backup. If Foundry is offline, report confirmed disk state and mark required served and runtime checks pending. The user controls the service and pushes.
- **Interrupted operation.** [Recover ownership and attempts](refresh-and-recover.md#recover-the-assignment). Compare target history, files, observations and in-flight work. Confirm the operator still enforces pilot limits. Check for unexpected access or writes. If exposure exceeded limits or is uncertain, halt affected work, notify the operator and agree on recovery.
- **Lost reply.** If the served fast-forward ended and the branch, commit and files match, record merge and installation once. Keep restrictions. Continue authorized verification without reinstalling. If only the source merged and a separate clone still serves the old build, record only the merge. Reconcile any clone attempt before an approved installation. An unchanged target cannot exclude late arrival. Apply [retry safeguards](refresh-and-recover.md#if-it-goes-wrong).
- **Partial or unknown outcome, wrong installed or served files or failed live case.** Stop further updates. Preserve backups and observations. Tell the operator what changed, what remains installed and which checks are open. Agree on recovery. Obtain authorization before any restore and verify the resulting state. Repeat affected checks only when safe and authorized. A [reproduced pre-fix defect](run-live-foundry-checks/run-live-foundry-checks.md#if-it-goes-wrong) keeps these duties. The limited offline continuation never applies to a candidate or pilot.
