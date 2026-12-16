---
title: "Who can stop a Foundry builder’s next write?"
date: 2026-12-16
status: proposed
---

# Who can stop a Foundry builder’s next write?

**Keep the current hold.** Neither a launch brief nor a coordinator’s promise to relay changes lets a builder verify that permission still stands. No permitted, current route for the actual Foundry writer is established in the evidence below. That blocks first, corrective and finish dispatch. This proposal grants no authority.

## Context

BS-01 examines the shared template at `22295c98a7bfecffeba230545a178a8d734c5d23` on 2026-12-16. Only the task plan changed since `3d5cea6`. The question is what happens when the user tells **only the coordinator** to stop. A check before issuing a request and control of a later effect are different guarantees.

### Who writes today

Follow [project instructions](../../templates/foundry/generalized/AGENTS.md#hard-rules) and the [installed index](../../templates/foundry/generalized/knowledge%20base/INDEX.md#start-by-task) to the applicable workflow and [recovery](../../templates/foundry/generalized/knowledge%20base/how-to/refresh-and-recover.md#recover-the-assignment). [System](../../templates/foundry/system/SETUP.md) and [module](../../templates/foundry/module/SETUP.md) overlays add package guidance to the [same base](../how-to/assemble-a-foundry-template.md#prepare-a-fresh-stage). A pack-only module keeps the same delegation limits.

- The [Architect](../../templates/foundry/generalized/CODEX_ARCHITECT.md#assign-and-verify-work) can draft authorized notes and diagrams directly, with per-write checks and independent review. A documentation grant ends there. For delegated edits the builder rules apply.
- The [Orchestrator](../../templates/foundry/generalized/CODEX_PLANNER.md#build-and-verify-a-batch) assigns implementation under an implementation grant and settled contract. Only the coordinator controls shared registration, plan and Git writes. [Finish work](../../templates/foundry/generalized/CODEX_PLANNER.md#finish-and-deliver) needs a builder only for remaining substantive edits. The [maintainer planner’s](../../CODEX_GENERAL.md#plan-and-implement-a-change) ability to implement here gives neither Foundry coordinator a substitute implementation route.
- Both follow [native execution](../../templates/foundry/generalized/CODEX.md#native-subagents) and [delegated work](../../templates/foundry/generalized/CODEX.md#delegated-work). [Routine](../../templates/foundry/generalized/.codex/agents/builder-routine.toml), [Standard](../../templates/foundry/generalized/.codex/agents/builder-standard.toml) and [Difficult](../../templates/foundry/generalized/.codex/agents/builder-difficult.toml) vary the checks and effort. All require a fresh, exclusive writer with bounded paths, current evidence before every write, a stop on changed or unavailable evidence and unstaged results. None supplies the route.
- [Approval](../../templates/foundry/generalized/CODEX.md#delegation-approval) depends on the initiator, purpose, adopted profile, inputs and effective controls. Reconcile the trusted local base tip, assigned checkout, handoff, user and host. Apply the tightest limits immediately. A review-only grant excludes builders, an unresolved base blocks assignment and [protected edits](../../templates/foundry/generalized/AGENTS.md#knowledge-base) need approval even for a correction. A new task branch cannot relax these limits.

### What the earlier work established

| Source | Supported conclusion | Limit and evidence that would matter |
|---|---|---|
| [Accepted refresh decision](2026-12-16-foundry-context-refresh.md#accepted-choices) and [dispatch rule](../../templates/foundry/generalized/knowledge%20base/how-to/refresh-and-recover.md#before-a-consequential-action) | Recheck every separately issued write. Establish the builder’s permitted read-only route before dispatch. | A requirement. Each receiving project must identify its [actual sources](../../templates/foundry/generalized/AGENTS.md#what-this-is) and show the writer can use them. |
| [DI-01 V2](2026-12-16-delegation-findings.md#v2-who-can-stop-the-next-write) and [observations](2026-12-16-delegation-findings.md#evidence-and-failure-cases) | A static brief fails the withdrawal case on paper. An earlier Desktop observer found two known agents only after paging, with some content visible. [N1](2026-12-16-delegation-findings.md#n1-observed-results) matched 40 reader decisions on supplied cases. | Neither observed a Foundry writer learning a new restriction. Require independent input, writer and destination evidence. |
| [DI-02 P2](2026-12-16-persistent-mode-design.md#the-second-write) | A coordinator applying a patch could see a withdrawal directly. A queued helper could still act after a crash. | Design comparison only. Show additional safe completions at equal quality, and separately prove any required control at the destination. |
| DOC1 at `3bd9f0d` and [current walkthrough](../how-to/verify-a-knowledge-base-change.md#dispatch-and-supervision) | Both entry paths now state the hold. Offline cases distinguish reader return, the next request and queued work. | No runtime delivery or exclusion evidence. An installed control and adverse case must agree with the documented decisions. |

## Decision

Retain one accountable coordinator and the current division of work. First determine whether an already approved source can answer the writer’s question below. Withhold affected work where that answer is unavailable.

### Can the writer know?

Suppose the original grant at position 17 covers edit **E1** and generator request **E2**. E1 is verified. In one history nothing changes. In another the user withdraws E2 at 18 before the next check. The coordinator receives it but the relay is delayed. The builder sees the same grant, owner, checkout, E1, brief and last update 17. Sending in both histories violates the second. Always waiting forfeits the first. Without a way to distinguish them, withhold dispatch up front. If already active, stop before E2.

| Route | Publisher, permitted reader and coverage | Verdict for a supervised check |
|---|---|---|
| Launch brief | Coordinator gives the assigned builder the allowed scope and references as of launch. | **Contradicted** as current evidence. Even the first write can follow a withdrawal. Shorter assignments leave this gap. |
| Forward, heartbeat or shared record | Coordinator may relay permitted changes to that builder or publish to an approved record with scoped read access. Only relayed events are covered. | **Contradicted** alone. A crash before relay loses 18. An old 17 arriving last can reverse apparent order. A signed latest entry, sequence with no visible gaps or fresh timestamp can all omit the tail. A stop received is reason to stop. Silence cannot authorize. |
| Fresh answer to a builder query | A coordinator answering for this attempt could consult the original source for each request. The builder would need approved, verifiable evidence of that read. | **Unverified**. Loss, delay or an unverifiable answer must block. A trustworthy response covering original intake through the check would implement the next route indirectly. Merely acknowledging the query adds no coverage. |
| Scoped read-only view of original decisions | The authority receiving user decisions would expose only authenticated assignment decisions and proof of coverage to this authorized writer, directly or through a faithful projection. | **Unverified**, worth checking first. Needs a current source-confirmed end position, complete ordered changes from the last trusted state through that point, and assurance no relevant intake is pending or filtered out. Reject access needing unrelated private history or new unapproved rights. |

Positions are illustrative. A source could instead attest the complete effective state and all unresolved obligations at a fresh check for this attempt. It must include supersession, expiry, withdrawals and intervening stops even if a later grant looks identical. Bind the answer to the trusted source, assignment, requester and operation. Detect stale replay, reset, truncation, missing pages and conflicting sources. Reject unknown coverage. An absent reply or a wait invalidates the check. Even a valid answer says nothing about decisions **after** its ordering point.

**Published capability, checked 2026-12-16.** OpenAI describes [steering and inherited sandbox controls](https://learn.chatgpt.com/docs/agent-configuration/subagents) and [App Server](https://learn.chatgpt.com/docs/app-server) operations to append input to an active turn (`turn/steer`) and page stored turns or persisted items (`thread/turns/list`, `thread/items/list`). The last stored page need not prove coverage of user input still in transit to storage. These descriptions do not establish builder access, permission to read parent material, a complete decision view through the check or ordering with a generator. No private history was consulted.

### What must agree before the next request

1. From [recovery](../../templates/foundry/generalized/knowledge%20base/how-to/refresh-and-recover.md#recover-the-assignment), match project, assignment, run, role, owner and exclusive resource claims to the approved source. Verify any prior release and sole successor. Check linked root, branch, revision, source pin, local changes, shared outputs and conflicting attempts across runs.
2. Check the original grant and amendments through the decision source above. [Refresh](../../templates/foundry/generalized/knowledge%20base/how-to/refresh-and-recover.md#when-to-refresh) current base and checkout instructions, local overrides and governing procedures, even at unchanged HEAD. Confirm applicable approvals, host controls, access, scope and stop.
3. Before launch, save and reopen **separate** launch and edit intents through the approved recovery route. Match unique attempts, step, actor, grant, inputs, paths including generated outputs, expected effects and how to observe them. The builder must verify the applicable current intents and actual assignment. A bounded edit intent can span unchanged edits. It cannot cover a distinct operation by implication.
4. [Before each write](../../templates/foundry/generalized/knowledge%20base/how-to/refresh-and-recover.md#check-before-each-write), verify the preceding effect independently, compare the actual inputs, paths and destination against intent and check current authority, ownership, rules, dependencies, pauses and attempts again. If sources changed during comparison, refresh the affected set. No reliance on a mixture of incompatible snapshots. Stop on uncertainty. Recheck on return and before use.

## Alternatives considered

The [earlier writer comparison](2026-12-16-persistent-mode-design.md#the-second-write) leaves two distinct questions. Would moving application to the coordinator unlock safe work? Which releases must the destination itself reject?

## Consequences

The [dispatch hold](../../templates/foundry/generalized/CODEX.md#delegated-work) remains in force. Direct permitted analysis and authorized Architect drafting can continue under their own safeguards. No installed [persistence level](../../templates/foundry/generalized/knowledge%20base/how-to/refresh-and-recover.md#supported-levels) follows from this analysis.

## Related knowledge

[Evidence and trust](../principles.md#keep-knowledge-grounded-in-evidence) · [Native Foundry roles](2026-12-14-foundry-native-agents.md#decision) · [Maintainer decisions](INDEX.md) · [Record a decision](../how-to/write-knowledge-notes.md#record-a-maintainer-decision)
