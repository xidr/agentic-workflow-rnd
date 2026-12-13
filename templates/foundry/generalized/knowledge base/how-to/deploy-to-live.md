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
- **Foundry serves a separate clone.** Verify its root, branch and local changes in that clone. Follow the project’s approved update procedure there. A merge in the source repository alone leaves this installation unchanged.
- **Foundry loads an artifact.** Install the approved build using the project’s release procedure. Preserve the tested artifact and its identity.

## Check it worked

TODO: unverified in this project. Record the checked revision, outcome and remaining gaps.

1. Confirm the installed revision at the destination. For a release, match the installed artifact identifier and revision to the approved pair.
2. Coordinate any necessary world relaunch or client reload with the operator, including GM clients. Compare a changed file served under the package URL with the tested build. For changes with no public file, verify the installed content and record why a URL check does not apply. An unchanged manifest cannot establish that a changed script is live.
3. Run the applicable [live checks](run-live-foundry-checks/run-live-foundry-checks.md) in the approved world. Record destination, installed revision, artifact identity when applicable, served-file result and remaining checks in the project’s delivery record. Use the [feature](../templates/feature.md#implementation) or [bug](../templates/bug.md#fix) record when applicable.

## If it goes wrong

- If the revision or build differs from the approved one, or approval, backup or local changes are unresolved, stop before installation.
- If the installation is partial, the served files differ or a live check fails, stop further updates. Preserve the backup and observations. Tell the operator what changed, what remains installed and which checks failed. Agree on recovery and obtain authorization before any restore. Verify the resulting files and repeat affected checks.
- If Foundry is offline, check the installed files and mark served-file and runtime checks pending. The operator controls the service.
