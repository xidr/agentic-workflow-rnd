---
title: Give the Foundry architect a read-only designer
date: 2026-12-15
status: replaced in part
---

# Give the Foundry architect a read-only designer

## Context

The [six native roles](2026-12-14-foundry-native-agents.md) cover agreed work and independent challenge. An architect may also need original proposals for individual subsystems or workflows. Rogue Trader introduced a designer at `83f2edb`. Its architecture plan at `7471975` records how designers explored alternatives before independent review.

## Decision

On 2026-12-15 the user approved adopting [architecture-designer](../../templates/foundry/generalized/.codex/agents/architecture-designer.toml) in the generalized Foundry template. Only the main architect can request a read-only proposal. The architect owns the package vision, integrates proposals and obtains independent review when required. The user settles design choices.

This extends the Foundry role set to seven. It preserves the [manual handoff](2026-12-13-architect-chat.md), the [review triggers](2026-12-12-foundry-architecture.md) and all six tiered roles. The [maintainer workflow](2026-12-13-maintainer-planner.md) stays at six.

For the planned template revision, the [persistent workflow defaults](2026-12-16-persistent-foundry-workflows.md#choices-for-adoption) let both coordinators request original proposals and adopt in-scope technical choices without a user relay. This replaces the Architect-only restriction and mandatory user settlement of those choices. The designer remains read-only. Independent review and project delegation limits still apply.

## Alternatives considered

Designing directly remains useful for small questions. A separate profile per subsystem would repeat the same restrictions and report structure. One shared profile lets the brief define the specialty while the architect compares proposals against common goals.

## Consequences

The designer inherits parent permissions. Apply the same safeguards as for a read-only reviewer and use a fresh reviewer for independent challenge. An existing grant for builders and reviewers alone does not cover the designer. Reconcile local permissions and any same-name role during adoption.

## Related knowledge

[Designer brief and report](../../templates/foundry/generalized/CODEX_ARCHITECT.md#delegate-a-design) · [Upgrade workflows](../../templates/foundry/generalized/SETUP.md#update-workflows-and-roles) · [Verify the roles](../how-to/verify-a-knowledge-base-change.md#check-codex-roles) · [Preserve local decisions](../principles.md#preserve-local-decisions-unless-their-replacement-is-authorized)

[Maintainer decisions](INDEX.md) · [How to record a decision](../how-to/write-knowledge-notes.md#record-a-maintainer-decision)
