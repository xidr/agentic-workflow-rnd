---
title: Active Foundry principles for fresh installations
date: 2026-12-13
status: accepted
---

# Active Foundry principles for fresh installations

## Context

At `bdf0567` all nine supplied principles remained drafts until each project adopted them. This left checks such as preserving saved references inactive by default. The [earlier decision](2026-12-13-foundry-principles.md) raised the risk of imposing API support on a content-only module. The scope of the API principle already limits it to packages offering an API.

## Decision

On 2026-12-13 the user chose all nine active defaults for fresh installations. This replaces the draft starting state and permits unchanged defaults to identify the template as their source. Each rule applies only within its scope. Local additions, changes, retirement and adoption during upgrades remain under project control.

## Alternatives considered

Activating only six rules would leave projects to adopt the API, localization and refactor checks separately even when their scope matches. Recording a dated project approval for a supplied rule would misrepresent its origin.

## Consequences

The [installed check](../../templates/foundry/generalized/knowledge%20base/how-to/write-notes.md#check-it-worked) compares the project catalog origin, path and text to detect drift. Keeping origin in the protected catalog lets a project detect a stock rule copied over a local exception even when both are active. Even editorial changes require updating the comparison for an approved template revision. New project proposals still start as drafts. Upgrading a populated project preserves its existing statuses and exceptions.

## Related knowledge

[Inherited defaults](../../templates/foundry/generalized/knowledge%20base/principles/_overview.md#inherited-defaults) · [Verify the templates](../how-to/verify-a-knowledge-base-change.md#check-foundry-note-templates) · [Preserve local decisions](../principles.md#preserve-local-decisions-unless-their-replacement-is-authorized) · [Maintainer decisions](INDEX.md)
