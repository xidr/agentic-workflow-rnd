---
title: "Check Foundry worktree locations before setup"
date: 2026-12-17
status: accepted
---

# Check Foundry worktree locations before setup

## Context

The generalized setup guide covered serving and packaging exclusions. Once installed, the default nested checkout command appeared before any check of the parent or current exclusions. The external link instructions checked some of these conditions later. A redirect or changed release rule could affect the first checkout write. The audit established a gap in the procedure. It did not demonstrate actual exposure.

## Decision

On 17 December 2026 the user requested implementation of the reviewed plan at `4da788c`. Both coordinators follow one [installed procedure](../../templates/foundry/generalized/CODEX.md#task-checkouts) for nested worktrees, external creation requests, detached assignments and IDE links. Check current evidence again before each setup operation. Respect the host’s assignment and the project’s existing paths.

This supplements the [external link decision](2026-12-15-worktree-symlinks.md) for Foundry packages. It authorizes no backfill or change to a receiving project.

## Alternatives considered

Relying on first-use checks would miss a later configuration change. A Git ignore rule cannot establish what Foundry serves or what a release includes. A project-independent test cannot interpret every server and build configuration.

## Consequences

The path example can check the filesystem independently of local serving and release decisions. Coordinators need current evidence for both decisions from the project. An interrupted or partly completed setup may have to remain in place until its actual effects are known.

## Related knowledge

[Checkout verification](../how-to/verify-a-knowledge-base-change.md#check-foundry-task-checkouts) · [Installed environment](../principles.md#design-and-verify-templates-for-their-installed-environment) · [Preserve local decisions](../principles.md#preserve-local-decisions-unless-their-replacement-is-authorized)

[Maintainer decisions](INDEX.md) · [How to record a decision](../how-to/write-knowledge-notes.md#record-a-maintainer-decision)
