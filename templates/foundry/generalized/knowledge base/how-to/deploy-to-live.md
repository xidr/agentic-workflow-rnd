---
title: "Deploy to live"
updated: 2026-12-13
tags: [procedure, foundry, deploy]
status: draft
source: Foundry generalized template, AGENTS.md delivery settings and approvals at the installed revision
---

# Deploy to live

## When to use

Use this for an authorized installation. If the approved merge has already updated the served checkout, skip to [verification](#check-it-worked). Check the [project settings](../../AGENTS.md#what-this-is) for the actual location, deployment method and server base URL. Identify the package from its manifest. Standard paths are shown below.

| Manifest | Installed directory | URL path under the server base URL |
|---|---|---|
| `system.json` | `Data/systems/<id>/` | `systems/<id>/` |
| `module.json` | `Data/modules/<id>/` | `modules/<id>/` |

## Steps

### Prepare the destination

1. Identify what Foundry loads. Match the destination and tested revision to the user’s approval. For a release, use the project build procedure and match both the artifact identifier and source revision to the approved pair.
2. Compare the incoming files with the installation. Record the current revision or build and check for local edits. Agree with the operator on a recoverable backup and how to restore it before replacing files.
3. For changed packs, have the operator close worlds using those packs. Back up the closed packs and inspect a disposable copy for local document changes. Resolve any differences with the operator before replacement.

### Install once

Choose the applicable route.

- **Foundry serves the base checkout.** The [approved fast-forward](merge-a-task-branch.md#steps) performs the installation. If preparing for that merge, return to its final step. After the merge go directly to the checks below.
- **Foundry serves a separate clone.** Follow the [clone checks](#update-a-separate-clone) in that installation. A merge in the source repository alone leaves this installation unchanged.
- **Foundry loads an artifact.** Install the approved build using the project’s release procedure. Preserve the tested artifact and its identity.

### Update a separate clone

Follow the project’s approved update procedure, including its preparation, operator and post-update steps. Apply the checks below at the Git update step. If the procedure is missing or conflicts with these safeguards, stop and resolve the discrepancy with the operator before updating.

1. Confirm the installed root, intended branch and local changes with `git rev-parse --show-toplevel` and `git status --short --branch`. Stop on a mismatch or if local work would be at risk.
2. Set `verified_commit` to the full approved commit ID. Confirm `git rev-parse --verify "$verified_commit^{commit}"` prints that exact ID. If unavailable, pause until the operator makes it available through the approved project procedure, then repeat the checks.
3. Require `git merge-base --is-ancestor HEAD "$verified_commit"` to succeed. Stop on divergence or if the clone is ahead. Never reconcile histories in the installation.
4. Use the approved procedure to fast-forward to that exact commit. For a direct Git update, run `git merge --ff-only "$verified_commit"` in the verified clone only when the procedure calls for it. If the update fails, follow [recovery](#if-it-goes-wrong) before retrying.

## Check it worked

TODO: unverified in this project. Record the checked revision, outcome and remaining gaps.

1. Verify the destination against the approval. In Git, compare `git rev-parse HEAD` and the affected files with the tested commit. For a release, match the installed artifact identifier and revision to the approved pair. Stop on a mismatch.
2. Record the destination, installed revision and any artifact identifier in the project’s delivery record **before live checks**. Use the [feature](../templates/feature.md#implementation) or [bug](../templates/bug.md#fix) record when applicable. When edits are outside the assignment, provide this evidence in the delivery report.
3. Coordinate any necessary world relaunch or client reload with the operator, including GM clients. Compare a changed file served under the package URL with the tested build. For changes with no public file, verify the installed content and record why a URL check does not apply. An unchanged manifest cannot establish that a changed script is live.
4. Run the applicable [live checks](run-live-foundry-checks/run-live-foundry-checks.md) in the approved world. Append the served-file result, live observations and remaining checks to the delivery evidence.

## If it goes wrong

- If the revision or build differs from the approved one, or approval, backup or local changes are unresolved, stop before installation.
- After a failed update inspect the destination revision and affected files before any retry. If the installation is partial or uncertain, the served files differ or a live check fails, stop further updates. Preserve the backup and observations. Tell the operator what changed, what remains installed and which checks failed. Agree on recovery and obtain authorization before any restore. Verify the resulting files and repeat affected checks.
- If Foundry is offline, check the installed files and mark served-file and runtime checks pending. The operator controls the service.
