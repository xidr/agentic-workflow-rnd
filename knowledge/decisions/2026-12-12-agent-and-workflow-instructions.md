---
title: "Separate repository rules, tool instructions and workflows"
date: 2026-12-12
status: accepted
---

# Separate repository rules, tool instructions and workflows

## Context

Maintainers want the same navigation across projects, even when those projects support different workflows.

## Decision

Keep shared rules and available workflows in `AGENTS.md`, Codex roles and routing in `CODEX.md`, and each supported workflow in its own file. Commit `f63b166` introduced the split here. Commit `4a86b5f` clarified that Codex was the only agent tool in use.

## Alternatives considered

The previous single file put Codex execution details beside rules for every agent. It took fewer links to read but made the scope of each instruction harder to see.

## Consequences

Readers can find the owner of a rule by its scope. Changes to workflow names or files require checking the links from both entry points.

## Related knowledge

[Repository rules](../../AGENTS.md) · [Codex routing](../../CODEX.md#workflows) · [General workflow](../../CODEX_GENERAL.md) · [One authoritative home](../principles.md#give-each-subject-one-authoritative-home) · [Maintainer workflow scope](2026-12-13-maintainer-planner.md)

[Maintainer decisions](INDEX.md) · [How to record a decision](../how-to/write-knowledge-notes.md#record-a-maintainer-decision)
