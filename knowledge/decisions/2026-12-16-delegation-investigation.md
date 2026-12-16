---
title: "Investigate delegation and compaction for persistent Foundry work"
date: 2026-12-16
status: proposed
---

# Investigate delegation and compaction for persistent Foundry work

**Proposed investigation only.** Can a coordinator safely account for every delegate and keep working for days without routine intervention? Separately, would a 256,000-token main chat threshold reduce rework after compaction?

The [generalized Foundry template](../../templates/foundry/generalized/CODEX.md#native-subagents) is the primary target. Assess the [maintainer workflow](../../CODEX.md#roles-and-execution) separately. This proposal authorizes no CLI delegation, live trials, changes to settings or rollout. Existing native-only rules and host controls remain in force.

## Context

At `fd7da6f` the Foundry Architect and Orchestrator can each use seven native profiles. The maintainer planner has six, without the designer. Both projects set a [192,000-token main chat threshold](2026-12-13-main-chat-compaction.md). The client manages native delegate context. Reviewers and designers must stay read-only, but [comparing the checkout](../../templates/foundry/generalized/CODEX.md#review-safeguards) can only detect some effects after the fact.

The retired Foundry launcher at `0c017de:templates/foundry/generalized/.codex/run-role.py` checked sandbox settings and compaction limits for six profiles and started `codex exec`. It supplied no way of its own to recover a lost launch reply. At `7bb14b0` a [blocked review](2026-12-13-standing-delegation.md#consequences) lacked evidence of the sharing grant in the host request. [Repeated approvals](2026-12-14-maintainer-native-agents.md#context) persisted even with clearer requests. The old grant has since been retired.

## Decision

Compare each candidate with the current native workflow. Start with a walkthrough of one ordinary review and one correction from authorization through return. For each step identify who can permit it, what the client can enforce and what evidence a fresh coordinator can recover. Record versions, effective limits and unknowns. Distinguish documented capabilities, source inspection and observed behavior.

### Questions to answer

1. **Execution.** Compare [native agents](https://learn.chatgpt.com/docs/agent-configuration/subagents) and [noninteractive CLI sessions](https://learn.chatgpt.com/docs/non-interactive-mode) for fresh context, role selection, Desktop visibility, progress, parallelism, cancellation, latency and usage. Can each provide a fresh independent reviewer for every batch and correction?
2. **Permissions.** Reconstruct the earlier blocks. Separate permission to share with a verified recipient from host approval, [Auto-review](https://learn.chatgpt.com/docs/sandboxing/auto-review) routing, sandbox enforcement and role instructions. Would changing approval routing address the recorded cause? Can authorized routine launches proceed with Auto-review enabled? Check file access, Git, network and connected tools. Can reviewers and designers be confined to read-only work and builders to assigned writes? A denial stops that launch. Never switch clients to evade it.
3. **Recovery.** Can a successor without chat history discover a launch by its [recorded intent](2026-12-16-foundry-execution-state.md#keep-unfinished-operations-discoverable) if the reply never arrived? Establish current authority, exclusive ownership, live or stopped delegates, partial effects and outstanding checks before retrying. Trace what prevents a builder's next write if only the coordinator receives a withdrawal or the limits channel fails.
4. **Results.** Sketch a machine-readable result and a short human summary. Include attempt, role, verified checkout, branch and revision, status, changed paths, checks and evidence, findings by severity, design discoveries, blockers and recommendations. Explain how to verify claims, reject stale results, minimize disclosure and control retention of briefs, logs and private identifiers.
5. **Compaction.** Compare the [thresholds below](#compaction-hypotheses) independently of the delegation mechanism. Determine which settings actually take effect in each client.
6. **Concurrency.** Compare serial work with concurrent evidence checks, reviews, designs and builders in isolated checkouts. Which independent work can the coordinator safely continue? Preserve [write pauses and exclusive writers](2026-12-16-foundry-coordination.md#account-for-every-delegate). Account for shared Git state, outputs and live targets.
7. **Supervision.** What does a launcher need beyond profile validation? Identify who tracks attempts and processes, stores receipts, confirms cancellation and handles restarts. Determine which guarantees require a persistent service and which the client already provides.
8. **Distribution.** Compare project files, a shared server tool, user configuration and a combination. Identify the trusted owner, version compatibility, portability and upgrade burden. Preserve local restrictions and pending assignments through adoption and rollback.

### Compaction hypotheses

| Session | Candidate threshold in tokens |
|---|---:|
| Foundry Architect or Orchestrator, separately the maintainer planner | 256,000 |
| Foundry architecture designer | 192,000 |
| Difficult builder or reviewer | 192,000 |
| Standard builder or reviewer | 128,000 |
| Routine builder or reviewer | 96,000 |

Compare main chats with 192,000 and delegates with their effective baseline where configurable. Verify the [automatic compaction setting](https://learn.chatgpt.com/docs/config-file/config-reference) separately from the available context window. Hold task, inputs, model and reasoning effort fixed for each role. Compare repeated investigation, missed obligations, result quality, latency and token cost across uninterrupted and compacted work. A larger threshold cannot replace recovery.

## Alternatives considered

| Candidate | What would justify it? | Main cost or uncertainty |
|---|---|---|
| A. Improve native delegation | Existing clients can supply the needed control and evidence with clearer briefs and recovery records. | Inherited permissions and visibility after a restart. |
| B. Launch all delegates via a small CLI wrapper | Separate role settings and isolation are effective with little machinery. | Repeated approvals, process tracking and incomplete replies. |
| C. Keep native builders and use CLI reviewers and designers | Enforced read-only work solves the main gap while builders meet the current safeguards. | Two execution paths to maintain and reconcile. |
| D. Supervise CLI delegates across restarts | Durable tracking prevents duplicate launches and permits verified recovery. | Storage, access, recovery and service maintenance. |

Compare D with B to isolate the value of supervision. Check whether A or C could use the same safeguards more simply. No option is selected.

## Consequences

First produce a capability and permission comparison. Eliminate options that cannot meet required restrictions for the proposed use. Favor the simplest viable approach, including keeping current defaults. Report gaps if none qualifies.

Define any future trials using the [existing recovery cases](2026-12-16-foundry-workflow-adoption.md#prove-recovery-and-autonomy). Start with read-only work. Pair an uninterrupted run with compaction, lost dispatch acknowledgment, failed builder, stale result, competing successor and withdrawal cases. Require eligible progress without routine prompts, no duplicated effects, no unauthorized writes and no skipped reviews. Distinguish [resumable from unattended execution](../../templates/foundry/generalized/knowledge%20base/how-to/refresh-and-recover.md#supported-levels). Leave untested capabilities open.

Return separate recommendations for delegation and compaction, with evidence, costs, validation steps, migration and rollback. Have a fresh Difficult reviewer challenge them before seeking approval for any implementation or trials.

## Related knowledge

[Foundry native delegation](2026-12-14-foundry-native-agents.md) · [Maintainer delegation](../../CODEX.md#delegation-approval) · [Foundry delegation limits](../../templates/foundry/generalized/CODEX.md#delegation-approval) · [Permission and disclosure boundaries](../principles.md#respect-trust-permission-and-disclosure-boundaries) · [Maintainer decisions](INDEX.md)
