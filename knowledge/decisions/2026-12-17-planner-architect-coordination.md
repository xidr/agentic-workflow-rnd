---
title: "Commission an Architect during a supervised Foundry assignment"
date: 2026-12-17
status: accepted
---

# Commission an Architect during a supervised Foundry assignment

## Context

At `a071177` both Foundry coordinators can resolve an in-scope gap and request design advice. An Architect consultation still goes through the user. Builders do feature work. The maintainer [General workflow](../../CODEX_GENERAL.md) has its own six profiles.

The 17 December 2026 assignment supplied an untracked handoff alongside [Rogue Trader X](../topics/references.md#systems) at `01d9a2aaff26f22ba5eb50e8e6424af39a136974`. At that pin, `AGENTS.md`, the Persistent decision E4 and the Codex-only decision keep separate chats, user relay, a supervised Planner writer, suspended Builders and Architect-only Designer advice. The local guard checks seven profiles. The Level 4 handoff in `knowledge/architecture/refactor-plan.md` assigns publication to the Architect. These are local constraints. The snapshot establishes no release of a changed client.

## Decision

On 17 December 2026 the user approved a separately activated option with the Planner as sole supervised feature writer and all Builders suspended. Preserve existing behavior elsewhere. The request covers workflow development and read-only maintainer review. It grants no receiving-project upgrade, Architect trial, chat contact, Stage 4 start or delivery.

The [supervised mode](../../templates/foundry/generalized/knowledge%20base/how-to/coordinate-an-assignment.md#activation) changes [coordination](2026-12-16-foundry-coordination.md#decision) only for the adopted scope. It allows one-way commissioning by the Planner, keeps the user relay when required and replaces Builder writing there. The eighth Foundry profile extends the [seven-profile installation](2026-12-16-foundry-workflow-adoption.md#decision). Keep the [Persistent defaults](2026-12-16-persistent-foundry-workflows.md#choices-for-adoption), single checkpoint, independent review, protection of local decisions and explicit delivery approvals. The new profile does not expand old grants.

| Artifact | Author and decision | Recording and verification |
|---|---|---|
| Mandate, consultation brief and checkpoint | User reserves intent, scope, exposure, rights, exceptions, breaking changes, material unresolved risks and delivery. Planner bounds the question and permitted technical clauses. | Planner maintains one checkpoint and approved private attempt evidence. Operator verifies controls and releases each route. |
| Specialist advice | An authorized main coordinator can request a Designer proposal. Existing Architect-only grants stay narrow. | The assigning coordinator checks the evidence. Advice carries no adoption or review rights. |
| Feature contract and diagrams | Consulting Architect authors the proposed text and settles only assigned technical clauses subject to verification. Planner owns overall integration and adoption within the mandate. | A fresh Difficult reviewer challenges each consequential version. Planner records authorship, exact terms, decisions and [linked levels](../../templates/foundry/generalized/knowledge%20base/how-to/architecture/consult-an-architect.md#reconcile-levels-14). A fresh reader checks substantial documentation at the commit. |
| Implementation, fixes, progress and finish | Planner alone writes. Standalone documentation stays with its separately authorized Architect. | Each owner verifies their work. A fresh independent reader reviews each supervised commit and correction. Project authorities separately approve protected changes and each delivery. |

### Client capabilities

Observed on Codex Desktop in this maintainer session on 17 December 2026. The evidence below is the exposed interface and restrictions. Configuration checks and maintainer reviews cannot demonstrate operation of either proposed Architect route.

| Operation | Observed interface and host limits | What is still needed |
|---|---|---|
| Native commission and reply | `spawn_agent` offers fresh context with `fork_turns="none"`. The model list includes GPT-6.3 Astra at `xhigh`. Four concurrent slots include the root. The named profiles here are the six maintainer roles. | Test actual Foundry profile load, isolation, inherited rights and direct final result in fresh and resumed sessions. Reserve capacity or serialize. Check if a generic launch can actually carry all required controls. |
| Native follow-up and supervision | `send_message` does not wake an idle agent. `followup_task` can start another turn. `list_agents`, `wait_agent` and `interrupt_agent` expose status, wake and interruption. | Measure delivery timing, actual slot reclamation, nesting and stop effects. Use a fresh native attempt after a completed round. Keep advice and independent review with the authorized main coordinator even if nesting works. |
| Independent workspace | `create_thread` requires an explicit user request and directs subtasks to native tools. Project target, prompt, model and reasoning are exposed. There is no explicit Persistent selector or caller-supplied idempotency key in this schema. | User establishes a dedicated chat if creation is ineligible or unclear. Verify actual mode, isolation, assignment and authorization. Automatic creation for subtasks would need a host policy or interface change. |
| Selection and readback | `list_threads` can page through history. `read_thread` can request metadata, limited turns and items, cursors and optional tool outputs. `wait_threads` can target a thread and cursor and return on completion or attention. | Verify an exact, complete final answer can be read within the allowed scope, without a reverse send. If unrelated turns cannot be excluded, require a dedicated authorized context or a scoped result interface. |
| Questions, revisions and replies | `send_message_to_thread` needs explicit user permission. A request from another chat is insufficient. Support for a standing grant in either direction is unproved. | Verify each direction and operation separately. Retain any required per-request permission. Repeated autonomous sends beyond supported consent need host support. |
| Context and interruption | `fork_thread` can carry prior context. `create_side_chat` requires an explicit request and inherits the conversation. No dedicated independent-thread cancellation tool was exposed here. A handoff moves state and interrupts work. | No fork, handoff, archive or side-chat workaround. Require operator reconciliation or host support for scoped cancellation, durable discovery of an unacknowledged operation and proof of no late effects if the available evidence is insufficient. |

## Alternatives considered

Keep direct technical decisions for covered or local questions. Giving the Designer decision rights would weaken the distinction between advice and delegated judgment. A native Architect works best for a bounded question. A continuing chat keeps substantial design context but adds disclosure and recovery obligations. Reading its own final answer removes a second send when the host and grant permit the read. A universal switch to supervised writing would change unrelated installations.

## Consequences

The [consultation procedure](../../templates/foundry/generalized/knowledge%20base/how-to/architecture/consult-an-architect.md) supplies the direct routes, limits and return. The [recovery procedure](../../templates/foundry/generalized/knowledge%20base/how-to/refresh-and-recover.md#recover-a-consultation) carries a question over interruptions. GPT-6.3 Astra at `xhigh` matches the existing Designer and consequential challenge tier. Its effectiveness, cost and runtime availability for this role still need calibration. The [guard](../../templates/foundry/generalized/.codex/check-assignment.py) checks supplied inputs. It cannot grant permissions or supervise an operation.

Use [controlled migration](../how-to/upgrade-a-project-knowledge-base.md#switch-coordinator-workflows) and [verify each route](../how-to/verify-a-knowledge-base-change.md#check-persistent-coordination). Existing projects must decide which routes to permit, where private evidence lives and whether Planner recording satisfies local publication rules. Host-side enforcement, reliable event history and unattended restart cannot be installed by a Markdown template. Claim only the [demonstrated level](../../templates/foundry/generalized/knowledge%20base/how-to/refresh-and-recover.md#supported-levels).

## Related knowledge

[Trust and disclosure](../principles.md#respect-trust-permission-and-disclosure-boundaries) · [Local decisions](../principles.md#preserve-local-decisions-unless-their-replacement-is-authorized) · [Role checks](../how-to/verify-a-knowledge-base-change.md#check-codex-roles) · [Maintainer decisions](INDEX.md)
