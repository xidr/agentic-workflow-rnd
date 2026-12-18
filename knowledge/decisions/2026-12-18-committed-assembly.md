---
title: "Verify the package assembled from a commit"
date: 2026-12-18
status: accepted
---

# Verify the package assembled from a commit

## Context

The earlier Bash recipe could continue after temporary directory creation failed. The note tests used a separate working-copy recipe that could replace files and wrote a different link label. An untracked file could hide a committed omission.

## Decision

On 2026-12-18 the user authorized B2 of the maintainer plan at `8fb6d0a`. Preserve the three [setup calls](../how-to/assemble-a-foundry-template.md) and use one maintainer implementation for working and committed inputs. Keep the early working check. Verify the actual recipe, roles and note checks at the committed revision before review.

## Alternatives considered

Relying only on a working copy leaves the shipped inventory uncertain. Extracting archives can omit or transform entries by attribute. Reading Git blobs directly retains the selected bytes and permits validation before writing.

## Consequences

The recipe requires Python 3.11+ and local Git objects. The caller gets a fresh path only after the complete stage passes. Independent enumeration checks the producer against the specified package contents. A trusted checkout and stable scratch area remain necessary. None of the maintainer tooling ships in the installed package.

## Related knowledge

[Verification](../how-to/verify-a-knowledge-base-change.md#verify-the-assembled-commit) · [Installed environment](../principles.md#design-and-verify-templates-for-their-installed-environment) · [Package boundary](2026-12-17-foundry-package-boundary.md)

[Maintainer decisions](INDEX.md) · [How to record a decision](../how-to/write-knowledge-notes.md#record-a-maintainer-decision)
