---
title: "Separate maintainer guidance from distributed templates"
date: 2026-12-07
status: accepted
---

# Separate maintainer guidance from distributed templates

## Context

Maintainers need procedures for publishing templates and upgrading projects. Package authors need instructions that work inside the installed project.

## Decision

Keep maintainer instructions and knowledge at the repository root and supply receiving projects with their own guidance through the templates. Commit `1b702a7` established the two audiences and `89dab66` added maintainer procedures.

## Alternatives considered

The cited commits document no competing proposal. A combined guide would require each reader to distinguish paths in the source repository from paths in an installed project.

## Consequences

Maintainers can revise their own process without changing installed guidance. Changes intended for both audiences need separate checks from each entry point.

## Related knowledge

[Repository layout](../topics/repository-layout.md) · [Modify a template](../how-to/modify-a-template.md) · [Design for the installed environment](../principles.md#design-and-verify-templates-for-their-installed-environment)

[Maintainer decisions](INDEX.md) · [How to record a decision](../how-to/write-knowledge-notes.md#record-a-maintainer-decision)
