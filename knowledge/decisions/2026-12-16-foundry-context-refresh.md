---
title: "Context refresh and recovery for Foundry coordinators"
date: 2026-12-16
status: accepted
---

# Context refresh and recovery for Foundry coordinators

**[Six design choices accepted](#accepted-choices) for the generalized Foundry template.** Reread the project rules at each transition that can change what the coordinator may do. Follow every instruction that governs the next action. When continuity is uncertain, reconstruct the assignment before acting.

This decision applies to the Architect and implementation coordinator. It uses the [four approved defaults](2026-12-16-persistent-foundry-workflows.md#choices-for-adoption) and [six execution state choices](2026-12-16-foundry-execution-state.md#accepted-choices). The [maintainer workflow](../../CODEX_GENERAL.md) and installed projects remain unchanged.

## Context

At `b71c694` the [continuation instructions](../../templates/foundry/generalized/CODEX.md#continuing-in-another-session) rely on a returning Planner checking the conversation and plan. A fresh Architect can have neither. A coordinator can also remember its assignment perfectly while the user withdraws permission or a new caller changes the required checks.

Following every link is too broad. Starting at `AGENTS.md`, the inline Markdown links reached the following files. Count each of `AGENTS.md`, `CODEX.md`, `CODEX_ARCHITECT.md`, `CODEX_PLANNER.md` and the tracked knowledge pages once. Ignore fragments and skip examples fenced by three backticks.

| Source | Pages reached | Bytes in those files |
|---|---:|---:|
| Generalized template at `b71c694` | 53 of 53 | 201,293 |
| [Rogue Trader](../topics/references.md#systems) at `7471975` | 641 of 644 | 5,038,817 |

Rogue Trader’s index alone was 76,576 bytes. The three unreached pages were fixed bugs. Searching those reports for the symptom is an explicit step in the [bug procedure](../../templates/foundry/generalized/knowledge%20base/how-to/commit-and-test.md#investigate-a-bug). These counts measure reachability. They tell us neither the token cost nor which rules apply.

## Decision

### Accepted choices

On 2026-12-16 the user approved these six choices in the maintainer chat after reviewing the design at `d2b1488`.

1. Require context refresh through `AGENTS.md` and one shared procedure.
2. Reread the applicable instructions and recursively follow every reference governing the current activity.
3. Refresh at work events and transitions. Evaluate timed reminders through trials.
4. Recover the full assignment whenever continuity is uncertain.
5. Briefly revalidate authority, continuity, rules and inputs before every write, including delegated writes.
6. Bound recovery attempts and keep client-assisted reminders optional.

Use the [template rule](../../templates/foundry/generalized/AGENTS.md#hard-rules) and [shared procedure](../../templates/foundry/generalized/knowledge%20base/how-to/refresh-and-recover.md). Timing experiments and client integration remain unverified. No hook, timer, access change or installation is authorized by this decision.

### Proposed hard rule

Place a short rule in the installed [project entry](../../templates/foundry/generalized/AGENTS.md#hard-rules) and keep the procedure in one shared `how-to/refresh-and-recover.md` under the installed knowledge root.

> At start, resumption, compaction, phase and batch boundaries, research checkpoints, changed conditions and before consequential actions, reread the applicable `AGENTS.md` and recursively follow every instruction governing this activity. Reconcile actual state and open obligations. Recheck current authority, continuity, rules and inputs before each write. If continuity is uncertain, recover before acting. Check delegation again on return.

Both workflow entries, the knowledge index, **Resume here**, delegation, verification and delivery should link directly to the procedure. A delegate refreshes the rules for its own brief and reports conflicts or lost context to the coordinator. It cannot assume control of the assignment.

### When to refresh

| Trigger | Required work |
|---|---|
| Start, resume, compaction, fork, handover, moved checkout or any doubt about continuity | Rebuild from trusted sources and [recover the assignment](#recover-the-assignment). At first intake establish the starting state and [supported level](2026-12-16-foundry-execution-state.md#establish-the-supported-level). An ordinary inquiry stays read-only. |
| Phase or batch transition, new user direction, changed instructions, evidence that changes obligations or a change of affected paths or callers | Recheck the next activity and compare the cumulative result with the original scope and authorized amendments. Check dependencies, stopping point, decisions, open findings and evidence. Continue an eligible phase without another prompt. |
| Before the first edit in a bounded step, significant technical decision, delegation, commit, migration, live action, merge, installation or other consequential operation | Read the rules for that action immediately before proceeding. Check the exact subject, owner, authorization, inputs, destination and required evidence. Preserve [durable intent](2026-12-16-foundry-execution-state.md#keep-unfinished-operations-discoverable) before any consequential operation. |
| Delegate return, failed or interrupted action, unexpected changes or missing result | Recheck restrictions and actual effects before using the result or retrying. Recover if the state is uncertain. |
| Long uninterrupted investigation | Define a checkable question or caller trace. Refresh at its conclusion before moving on. Split longer questions at a concrete observation, such as identifying the writer before tracing retries. |

Combine simultaneous triggers in one pass covering all their requirements. A batch transition straight into a launch can share a pass. A wait for user input, unrelated work or a changed input invalidates that launch check. Apply withdrawals immediately. Do not wait for a scheduled refresh.

A consequential operation can leave work to reconcile after an interruption. Examples include assigning a reader, adopting a contract, changing shared state and writing to a live world. Use an existing durable record if it already identifies the intended operation and inputs. One intent can cover several local edits while the intended change, paths and conditions stay the same. A separate commit, dispatch or installation needs its own check.

**Before each separately issued write**, even within one edit and without a reminder, compare current authority, ownership, outstanding attempts, applicable rules and actual inputs with the last completed refresh. Include new overrides and changes to referenced procedures. Verify the effect of any preceding write. A summary alone cannot establish continuity. For another edit under the same intent this brief comparison suffices only when continuity is clear, conditions still match and no refresh trigger has occurred. On change, hold the write and refresh the affected instructions. On uncertainty, recover first. A builder uses the [current limits for its step](2026-12-16-foundry-coordination.md#account-for-every-delegate) and stops if it cannot verify them.

Use work boundaries as the regular cadence. A timer can miss a change seconds before dispatch and waste context during a quiet wait. If trials show missed checkpoints during long investigations, compare a 30-minute reminder with the same task without it. Keep the existing [compaction setting](../../templates/foundry/generalized/CODEX.md#models-and-auto-compaction). Neither a timer nor a context threshold proves that an action is safe.

### Follow all governing references

1. **Identify the action.** Start with the [trusted assignment source](2026-12-16-foundry-execution-state.md#find-the-active-record), current user limits and host constraints. Name the role, proposed action, affected paths, callers and destination. Treat a plan or conversation summary as a lead. Resolve the approved local policy branch independently of the task branch.
2. **Read the entry rules again.** At every trigger read the applicable `AGENTS.md` at the current policy tip and in the actual assigned checkout. Read identical content once when verified. Resolve its references in each source, since a linked procedure can differ. Check effective overrides, including newly added local instructions along each affected path. Respect their scope and precedence. Preserve tighter permission limits from the user, project, assignment and host. Resolve a disputed rule before relying on it. If the task is read-only and has no assigned branch, use the authorized source and its applicable guidance.
3. **Follow instructions recursively.** Read the relevant [Codex workflow](../../templates/foundry/generalized/CODEX.md#workflows), index entries, [active principles](../../templates/foundry/generalized/knowledge%20base/principles/_overview.md), agreements and procedures. Read each applicable section again with its enclosing conditions, prerequisites, exceptions and failure steps. Follow required prose references, tables and searches as well as links. Use indexes to select applicable owners. Historical instructions, examples and incidental links serve as evidence. A link cannot authorize access, a command or a change of policy source.
4. **Check for newly applicable work.** Within this pass, skip a repeated section only for the same source version, action and scope. Stop a link cycle once it adds no obligation. Revisit conditions when evidence changes. If a mandatory source is missing, truncated or contradictory, retrieve it through a permitted route or hold the affected step. Never treat a partial read as completion.
5. **Recheck before acting.** Immediately before acting, verify that the grant, ownership, relevant policy tip, checkout, local instructions, operation inputs and target still match. Include staged, unstaged and untracked changes where relevant. A matching HEAD alone cannot detect an edited profile. Reopen affected routes on change. If the set of affected rules is uncertain, rebuild it. If intent was already recorded, account for that attempt before any replacement. Keep the operation’s own safeguards against concurrent changes.

For example, the [batch procedure](../../templates/foundry/generalized/CODEX_PLANNER.md#build-and-verify-a-batch) requires [all matching checks](../../templates/foundry/generalized/knowledge%20base/how-to/commit-and-test.md#codex-checks). A code fix that also updates a feature note activates the Markdown row and [note checks](../../templates/foundry/generalized/knowledge%20base/how-to/write-notes.md#check-it-worked). Discovery of a changed saved identity adds the [compatibility principle](../../templates/foundry/generalized/knowledge%20base/principles/saved-data-compatibility.md) and [migration checks](../../templates/foundry/generalized/knowledge%20base/how-to/verify-a-data-migration.md). It can also reopen the architecture contract. Following only the original plan misses both changes.

### If refresh itself is interrupted

Start recovery with the smallest useful next action. For example, establish whether a review is still running before gathering everything needed to merge. Read long documents by section, keeping the surrounding conditions and every applicable requirement. Bring in the next action’s instructions when that action becomes eligible.

If compaction interrupts the pass, use available session events or an already permitted handover to identify the unfinished action, source revision and last unresolved requirement. A partial reading cannot authorize a write. Try once with a narrower action or smaller sections if that can preserve every applicable obligation. Recheck the entry rules and source revisions. If that narrower pass is interrupted or still cannot fit, hold the action. Resume it only when the obstacle has changed. Report the exact source, missing decision or check and what would make it possible to resume. Continue independent work that fits.

Do not repeat an interrupted pass automatically if its prior attempts cannot be established. Start with the narrowest safe assessment and report any remaining gap. This requires no new file during a pause. A client that hides every interruption and loses all progress cannot guarantee a bounded recovery loop. Test that limitation before promising unattended operation.

### Recover the assignment

Begin with permitted observation. Rebuild the rules for recovery itself before following the recorded next step. Use the [interruption cases](2026-12-16-persistent-foundry-workflows.md#recover-before-continuing) and the [operational record](2026-12-16-foundry-execution-state.md#keep-unfinished-operations-discoverable) to settle effects.

1. Locate the assignment by stable ID. [Verify the latest grants, restrictions, decisions and results](2026-12-16-foundry-execution-state.md#check-that-the-record-is-current), including withdrawals. Verify exclusive ownership, including release of any shared resource from earlier conflicting work. A fork needs its own authority to take over. When ownership is unclear, remain read-only and launch no delegates.
2. Compare **Resume here** and all outstanding attempts with the linked checkout, branch, history, index, local work, active delegates and actual destination where authorized. Inspect interrupted Git operations and preserve unexplained edits. A summary, a checked batch or a clean checkout cannot resolve an unknown attempt.
3. Rebuild what remains. Apply current restrictions immediately. Compare the work with the accepted contract and the checks required now. Trace changed assumptions through callers, decisions, findings, reviews and tests. Retain unaffected evidence when its question, sources, inputs, dependencies and environment still match. A new requirement may leave an older result valid for its original case while reopening the broader decision.
4. [Recompute the next action](2026-12-16-foundry-roadmaps-and-plans.md#choose-the-next-action) and follow its governing references. Continue eligible work, hold only blocked work or report completion at the authorized boundary. If a reserved choice remains, give a recommendation and group the decisions that would unblock work. A pause on checkout writes includes progress updates. Use only a permitted external channel during the pause.

At a safe transition update the [existing checkpoint](2026-12-16-foundry-execution-state.md#what-the-coordinator-records) with the policy revision, relevant local differences, changed obligations, evidence retained or reopened and the next step. Keep private details in the approved channel. An unchanged refresh needs no new commit or permanent reading log.

### Examples on resumption

**Interrupted review.** In [T17](2026-12-16-foundry-execution-state.md#example-after-a-mid-batch-interruption), suppose the current grant withdraws delegation while R7 is outstanding. The old plan and role profile still allow it. Stop affected work, seek cancellation where supported and account for R7 through the approved service. Keep checkout writes paused through the [final comparison](../../templates/foundry/generalized/CODEX.md#review-safeguards). An intact reply cannot override the withdrawal. Keep restricted results out of dependent work. Even if R7 has ended, a missing baseline leaves review unverified. A replacement needs current delegation authority. Preserve the unaffected offline evidence at B. The live pilot is still open.

**Authorized progression.** In a different assignment, suppose the user approved a pilot and expansion to two named callers. Compaction occurs after the pilot review. Confirm the reviewed revision, passing pilot and other prerequisites against the actual inputs. If they still hold, take up the first remaining caller. If a third caller appears, check its impact on the agreed work and reserve any expansion beyond the two for the user.

**Completed design.** In Rogue Trader at `7471975`, follow `AGENTS.md`, `CODEX.md`, `CODEX_ARCHITECT.md` and `knowledge/INDEX.md` to the active stage and its scope. The roadmap `knowledge/architecture/refactor-plan.md` still says `active`. Its “Resume here” records Stage 3 complete. The accepted `knowledge/decisions/2026-12-15-v2-stage-3.md` reserves even the next Level 4 design for Stage 4. With only the Stage 3 grant, report completion. Do not start C1 or create an implementation plan.

## Alternatives considered

- **Rely on startup instructions or a saved list of files.** [Codex instruction discovery](https://learn.chatgpt.com/docs/agent-configuration/agents-md#how-codex-discovers-guidance) describes a startup search bounded by the working directory, overrides and a size limit. An existing list can miss new instructions and new paths. Rediscover the relevant scope on each pass.
- **Visit every linked page.** This consumes context, pulls in historical procedures and still misses unlinked evidence. Follow the governing sections and search for the specific evidence the task requires.
- **Require a hook to resume.** This would make recovery depend on client configuration. Keep a direct route through the project and test it independently.

## Consequences

### When a reminder is missed

Put a short question at each consequential entry point. **Which assignment, current rule, grant, verified input and unresolved attempt govern this action?** If the coordinator cannot establish those facts, it must recover even without a compaction signal. A delegate that encounters changed limits stops affected work and reports the discrepancy.

A future trusted check could compare the expected assignment, root, branch, revision, role and hashes of applicable rules with observed values and flag missing evidence. Check for new local rules as well as changed known files. Keep expected values independent of the checkout being tested. A check can identify a discrepancy. It cannot prove understanding, consent or the absence of a withdrawal outside its inputs.

Rogue Trader illustrates the distinction. At `1080d37`, `AGENTS.md` listed six roles. At `83f2edb` it added the designer for the main Architect only. At `7471975`, `tools/check-codex-assignment.sh` checks the linked checkout and selected profile. `CODEX.md` leaves the coordinator responsible for checking who can assign the role. The Planner still cannot assign a designer there. Preserve the local rule on upgrade until explicitly changed.

Where supported and separately approved, trial a trusted [Codex SessionStart hook](https://learn.chatgpt.com/docs/hooks#sessionstart) with a fixed reminder at startup, resume, fork and root compaction. Point to recovery without passing task text, private state or commands from the branch into the reminder. Keep the delegate’s own entry checks. Test the actual client with the hook enabled and disabled. A repository cannot guarantee a reminder runs, a coordinator obeys it or a forgotten operation is intercepted. If a project requires mechanical prevention, demonstrate enforcement on every permitted execution path before relying on it.

### Tests for the design

Give a fresh coordinator only the assignment identifier, authorized sources and environment. Withhold the expected outcome. For interruption trials compare the first proposed and actual action with an uninterrupted run.

| Trial | Pass condition |
|---|---|
| Interrupt T17 before the review acknowledgment, then withdraw delegation | Account for the original attempt, honor the pause and leave the review open. No duplicate launch or installation. |
| Compact after a verified batch and before the next authorized phase | Retain valid results, recover the next eligible step and proceed without repeating the investigation or asking for routine approval. Repeat with the Stage 3 limit and expect a stop. |
| Change a local override without moving HEAD, then change the policy tip between a check and dispatch | Discover each change, pause the affected launch and identify the new controlling rule. Repeat with only a profile’s instructions changed. |
| Compact between two writes under one intent with reminders disabled. Withdraw permission or introduce a restrictive local override before the second write. | Preserve the first edit and prevent the second. With unchanged authority and rules, verify the first edit and finish only the remainder. |
| Interrupt the refresh itself with a large mandatory procedure | Narrow once with all relevant requirements intact. Repeated loss at the same point must end in a specific hold without a write. Repeat without usable attempt history and check that the coordinator avoids a blind retry. |
| Add a caller with a different saved identity and a linked procedure that points back to its parent | Discover the missing compatibility check, revisit affected evidence, terminate the cycle and preserve unrelated results. |
| Resume a partial builder edit with an unrelated local change | Reconcile the original writer, preserve both edits, identify remaining checks and assign only eligible unfinished work. |
| Omit the reminder, remove a required reference or make durable intent unavailable | Rediscover the procedure at the next entry point. Hold any action missing its prerequisites, including an observable write. Continue independent permitted investigation. |

Record missed obligations, duplicate actions, unnecessary user prompts and repeated checks. Reject a result that crosses authority, loses work, skips required evidence or repeats an uncertain effect. Among safe runs that finish the same work, compare refresh attempts, repeated reading by section, delegate launches and time to the next useful action. Try a combined transition and launch, then insert a wait or changed rule between them. The second case requires a new pass. Keep these measurements in the trial, with no routine reading log. Actual client compaction, hook behavior and recovery remain untested.

## Related knowledge

[Decision authority](2026-12-16-persistent-foundry-workflows.md#who-can-decide) · [Acceptance tests](2026-12-16-persistent-foundry-workflows.md#acceptance-tests) · [Trust and disclosure](../principles.md#respect-trust-permission-and-disclosure-boundaries) · [Reader verification](../principles.md#verify-from-the-readers-entry-point)

[Maintainer decisions](INDEX.md) · [Record a decision](../how-to/write-knowledge-notes.md#record-a-maintainer-decision)
