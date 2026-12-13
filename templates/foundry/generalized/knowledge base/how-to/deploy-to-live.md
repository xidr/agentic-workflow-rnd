---
title: "Deploy to live"
updated: 2026-12-13
tags: [foundry, deploy]
status: draft
---

# Deploy to live

Use the deployment method, installed location and server base URL recorded in the receiving package’s `AGENTS.md` under **What this is**. Identify the package from its manifest. In a standard Foundry data layout the corresponding paths are:

| Manifest | Installed directory | URL path under the server base URL |
|---|---|---|
| `system.json` | `Data/systems/<id>/` | `systems/<id>/` |
| `module.json` | `Data/modules/<id>/` | `modules/<id>/` |

1. Confirm the target and approved revision. For a release artifact, follow the project’s build procedure and identify the exact build and its source revision separately. Before installation, confirm that both the artifact identifier and revision match the approved pair and that the revision was tested. Stop if either is unknown or differs. Inspect the changed files and identify any local edits in the destination. If the update changes installed packs, coordinate with the operator to close worlds using those packs before replacing them. Preserve a backup and inspect a copy for local document changes before replacing pack data.
2. If Foundry serves a Git checkout, use the [approved fast-forward procedure](merge-a-task-branch.md). If it loads a release artifact, install the verified artifact using the project’s documented procedure. Record the installed revision. For a build, also record the installed artifact identifier and match both to the approved pair.
3. Coordinate any necessary world relaunch or client reload with the operator, including GM clients for cross-client behavior. Verify the served manifest or changed file under the package URL against the tested build. When Foundry is offline, check the installed files and mark runtime verification pending.
4. Perform the applicable [live Foundry checks](run-live-foundry-checks/run-live-foundry-checks.md) in the designated test world and record the result.
