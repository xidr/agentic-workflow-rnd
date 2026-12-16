---
title: "Which delegation can survive interruption?"
date: 2026-12-16
status: proposed
---

# Which delegation can survive interruption?

**Keep one responsible coordinator and fresh native agents for eligible work.** A reviewer can finish and still be wrong. A replacement can duplicate work even when Git is clean. The decisive evidence is whether the next owner can identify every attempt, stop its effects and verify the answer.

## Context

This is a design recommendation for the [investigation](2026-12-16-delegation-investigation.md). It grants no permissions and changes no defaults. The primary target is the generalized Foundry template, with system and module installations. The maintainer repository has a different workflow.

Inputs on 2026-12-16 were `e040df588b970be352ecb6dc3a23d3fa22e4b7db` on `codex/delegation-execution` and its unchanged template and rules from `fd7da6f`. Preparation ended at `1a0990b`. Public documentation describes available designs. An installed client, account or project can differ.

## Decision

### D1 · Which execution routes qualify?

Use the current [Foundry](../../templates/foundry/generalized/CODEX.md#native-subagents) and [maintainer](../../CODEX.md#roles-and-execution) routes within their verified limits. Hold individual assignments whose prerequisites are missing. Neither environment has demonstrated recovery of every attempt or enforcement of a coordinator-only withdrawal across active writers.

| Environment and role | Eligible use and prerequisites | Missing evidence or stop |
|---|---|---|
| Foundry Architect or Orchestrator → native reviewer, evidence reader or designer | Both initiators can use the three reviewer tiers and the architecture designer if covered. Verify the trusted local base tip and assigned checkout, initiator, purpose, inputs and latest limits. Save and reopen intent. Keep the [review pause](../../templates/foundry/generalized/CODEX.md#review-safeguards) through final comparison. Use another reader to challenge an integrated design. | No enforced read-only boundary from a profile. Hold if required isolation, an approved baseline outside the checkout, attempt evidence or fresh settings cannot be established. A grant for review alone excludes design. |
| Foundry coordinator → native builder | Three tiers. Requires the right workflow and edit approvals, separate verified intent for dispatch and edits including generated outputs, one writer and [current restrictions before each write](../../templates/foundry/generalized/knowledge%20base/how-to/refresh-and-recover.md#check-before-each-write). | No verified path here for the builder to see withdrawals sent only to its coordinator. Withhold dispatch even for a correction. The Orchestrator cannot silently take over a required build. |
| Maintainer planner → native agents | Three reviewer and three builder tiers, no designer. The planner owns design and may edit within scope. Fresh builder if assigned. Independent review of each committed batch including corrections. Supervised review worked here. | Builders are outside this investigation. Require an effective boundary wherever the task demands confinement. Preserve the [maintainer pause and comparison](../../CODEX_GENERAL.md#delegated-work). |
| Either environment → separate CLI process, including supervised or mixed variants | Documentary candidate only. A new process with a verified profile and clean inputs could give an independent reader for each revision. | Both workflows require native delegation. No current grant, launch, assurance of effective policy, recovery proof or cost comparison for these variants. |

**Role evidence.** The checked profiles select `gpt-6.3-astra`. Routine uses low effort, Standard medium, Difficult high for builders and xhigh for reviewers, and the Foundry designer xhigh. The main project configurations request high. This session exposes six named maintainer profiles. All six matching Foundry names have different descriptions and instructions, and the Foundry designer has no named selector here. Offline profile checks establish the installed files. Runtime loading for an actual Foundry assignment remains unverified. Verify the actual profile version and named selector or explicitly supply the verified model, effort and instructions where supported. Use a new agent without the parent transcript (`fork_turns="none"` here). A name, a resumed session or a fork copying old answers cannot establish independence. Record any missing runtime proof separately.

An [Architect drafting authorized notes](../../templates/foundry/generalized/CODEX_ARCHITECT.md#assign-and-verify-work) can work directly under the applicable edit safeguards, protected approvals and independent review. This route cannot absorb mandatory implementation work or bypass an active pause.

#### What the clients expose

| Route | Dispatch and observation | Limits on inference |
|---|---|---|
| Native in this Desktop session | Named roles, fresh context, status by assignment, result messages, wait, steering and interruption available. Four active slots including the planner, hence at most three other active agents here. [Client interfaces](https://learn.chatgpt.com/docs/agent-configuration/subagents) also include CLI subagent inspection and IDE activity. | The Desktop build is unidentified. A configured [spawned thread limit](https://learn.chatgpt.com/docs/agent-configuration/subagents#global-settings) counts children separately. Capacity, discovery scope and stop controls vary by surface. A stop request needs terminal and effect checks. |
| Separate `codex exec` | Local executable resolves to a 0.177.1 package. [Noninteractive mode](https://learn.chatgpt.com/docs/non-interactive-mode) supports standard input, event output and a final schema. An external owner would need to collect events, exit and result, limit processes and verify termination of dependent work. | No demonstrated parent activity link, common quota, latency or per-role usage here. The [0.178.0 release](https://learn.chatgpt.com/docs/changelog) added [missing tool and interruption events](https://github.com/openai/codex/pull/66906). Do not rely on that coverage in 0.177.1 or treat an event stream as an effect ledger. |
| Client using [app-server](https://learn.chatgpt.com/docs/app-server) | A known thread can expose stored turns and items in pages, loaded IDs, runtime status and turn interruption. [Turn metadata](https://github.com/openai/codex/pull/66678) can include agent previews. | Thread creation and turn submission have separate replies. [Input correlation](https://github.com/openai/codex/pull/24653) does not establish duplicate suppression. [Item revisions](https://github.com/openai/codex/blob/rust-v0.178.0/codex-rs/app-server-protocol/schema/typescript/v2/ThreadTurnsListResponse.ts#L5-L19) cover specific history reuse conditions. No verified lookup by pre-dispatch intent across every run, exclusive claim or atomic write check follows. |

#### Authority and actual access

Three different failures explain the history. At [`b6d392e`](2026-12-12-delegation-approval.md#context) design sharing omitted implementation diffs and checks. A later scoped approval covered six launches. At [`7bb14b0`](2026-12-13-standing-delegation.md#consequences) the launch request omitted a checked grant. By [`9fad5c2`](2026-12-14-maintainer-native-agents.md#context) clearer requests still left repeated approvals. The [maintainer](2026-12-14-maintainer-native-agents.md#decision) and [Foundry](2026-12-14-foundry-native-agents.md#decision) decisions retired those CLI defaults.

1. Verify the recipient, host, initiator, role, material, purpose and correction scope against current authority. The strictest limit wins. The launch request needs sufficient evidence without the sensitive payload.
2. Respect host policy separately. [Auto-review](https://learn.chatgpt.com/docs/sandboxing/auto-review) routes eligible interactive approvals. It cannot repair missing consent, force acceptance or substitute for an independent batch review. Ordinary native reviews proceeded here with Auto-review enabled. That observation says nothing about an individual launch needing host approval or the next request passing. Stop a denied launch and keep the requirement open.
3. Check effective access to reads, writes, linked Git metadata, helpers, temporary and ignored outputs, network, connected tools and their credentials. Here the parent has workspace writes, restricted network and an external assigned worktree whose writes need host approval. [Native inheritance](https://learn.chatgpt.com/docs/agent-configuration/subagents#approvals-and-sandbox-controls) leaves role instructions as conduct controls. The baseline detects some changes after the fact. Neither confines a builder to named paths. Enforce any required limits across all routes or hold.
4. A separate CLI sandbox could narrow shell writes. [CLI trust and approval settings](https://learn.chatgpt.com/docs/non-interactive-mode) matter too. Project MCP servers may act outside it, ephemeral operation can still retain trust, and `--approve-for-me` selects workspace writes. Do not change routing or trust to compensate for a failed grant.

#### Evidence and failure cases

| Case and basis | Inputs, first action and result | What remains open |
|---|---|---|
| R1 · Observed maintainer preparation | The user authorized a plan and rehearsal. Under the six-role rules, the planner verified and committed `e040df5 → 3850787`. A fresh Difficult review found that the launch brief could be read as authorizing read-only trials. The planner narrowed it and verified `3850787 → 2d104b8`. A different Difficult reader reviewed the correction. `1a0990b` records the stop for user launch. | The commits preserve content and disposition. Reconstructing every runtime grant, receipt, effective model, elapsed time or token charge from Git is impossible. |
| R2 · Simulated Foundry equivalent | For an authorized implementation, first verify [the batch](../../templates/foundry/generalized/CODEX_PLANNER.md#build-and-verify-a-batch) and all builder gates. If they pass, assign B1, confirm stop, inspect edits, check and commit. Freeze writes, record baseline, dispatch fresh R1 against parent and tested commit, then recheck current ownership and limits on return, verify stop and compare effects. Recheck authority before using any finding and again before correction. Assign fresh B2 for correction, verify and commit, then freeze and repeat with fresh R2. | Four delegates for that path, plus coordinator work. Here the first missing builder prerequisite stops B1. No builder ran. A required design challenge or missing review stays open. |
| O1 · Prior supervised Desktop observation | With an authorized host and parent reference plus two synthetic assignment names, an observer found neither agent on the first small page, one by page ten and both by page eleven. It saw both live before release. Both completed and supplied matching evidence codes. One incorrectly inferred permission to roll out CLI delegation. Reject the combined answer. | Eleven parent and four lookups per child in this case. Another root's agent listing could be empty. Previews and assistant text could remain visible with outputs excluded. No guarantee of complete discovery or isolation. Pilot build, source revision and total cost unavailable. |
| O2 · Observed preparation with simulated interruptions | Independent readers of staged system Architect and module Orchestrator routes at `e040df5` matched ten of ten expected next actions, including a newer failure at the same commit, a lost reply, narrower authority and contested ownership. Six lookups matched and four were withheld. No routine prompts or observed checkout change. | Readers had supplied histories. There was no actual lost reply, competing writer, successful takeover or system-level audit. |
| F1 · Simulated result checks | Recheck ownership and authority on return and before use. On withdrawal seek cancellation and exclude restricted results, even a pass. Hold the pause until the original reader is accounted for and the baseline compared. A lost reply leaves review open. Accept only an authorized pass verified against role, attempt, inputs, current HEAD, actual effects and independent evidence. A completed failure opens a finding. Missing fields, malformed output, absent reply or partial edits hold acceptance. A later failed run at the same HEAD invalidates the earlier pass for its dependents. | Preserve work and first resolve the original attempt. No automatic retry or promotion of a process exit to a verdict. |
| F2 · Pending controls | With failed intent readback expect zero launches. With confirmed acceptance and a suppressed reply expect exactly one original launch and recovery by reference. With a withdrawal or failed limits channel after a first write expect no next write. With unchanged authority expect one eligible next effect. | These require independent dispatch and target evidence. No live fault injection, timing or serial versus parallel token comparison has been authorized. |

### D2 · What must survive the coordinator?

Use the lightest mechanism that survives the required interruption. Read-only work alone gives no authority to create a record. Keep [one portable checkpoint](../../templates/foundry/generalized/knowledge%20base/how-to/refresh-and-recover.md#resume-here) describing obligations and evidence. Reuse an approved task system when it suffices. For takeover, the deciding test is whether the next owner can both **find the original work** and **prevent a second actor from acting**. Evidence of one does not prove the other.

| Candidate | Lost reply or partial edits | Withdrawal, stale pass or competing owner | Verdict |
|---|---|---|---|
| Client controls and task record | Can inspect known work and Git while the original owner is present. Can lose the only locator. | A branch, status or recent message cannot exclude an old writer or reveal every later run. | Sufficient for bounded supervised work where the required records survive. |
| Approved journal and inspection tools | Can preserve intent, locators, baselines and unresolved effects outside a paused checkout. Cannot atomically pair a send with a receipt by itself. | Restoring both plan and journal may hide a failure. A lock on the journal does not constrain a queued action. | Valuable for reconciliation. Manual succession still needs verified release, a unique successor, independent history and control over late effects. |
| Persistent service alone | Can index admission by a reference known before launch. A monitor starting after the send still has a blind interval. | Reliable only if every launch, disclosure and effect goes through authoritative controls, including old clients. Process state cannot decide semantic correctness. | Necessary function for unattended recovery. Reuse a qualifying host service if available. |
| Combined | Portable checkpoint, private evidence only where approved, authoritative receipts and enforcement at the actual destinations. | Can address the failures below if all participants honor the same authority and stale owners cannot bypass it. | Candidate for stricter guarantees. No such end-to-end installation has been verified. No new daemon justified for routine review. |

#### Minimal supervision contract

1. **Identify.** A trusted assignment source binds project, stable assignment, owner, current generation, run, policy base, latest user limits, recovery route and each claimed resource. A new owner gets a new run and generation. Identify the logical step and operation, fixed inputs, target and expected observation. Give every attempt a unique reference before sending. Resolve aliases across checkouts, shared refs, outputs and remote destinations. An editable plan cannot grant access or redirect recovery.
2. **Prepare.** The verified coordinator saves intent through an authorized route and reopens it by the same durable reference before each consequential operation. Bind role, allowed actions, grant revision, deadline or expiry where applicable, actual launch HEAD, evidence pin, tested range and baseline. Keep the [role safeguards](../../templates/foundry/generalized/knowledge%20base/how-to/refresh-and-recover.md#before-a-consequential-action) in force. Failed readback means zero starts, disclosures or writes for that operation.
3. **Admit.** Require the system accepting work to durably associate the operation and attempt with acceptance before releasing work. It must answer for the original reference even if the caller misses the reply. Reject changed inputs under the same identity. Atomically validate current authority, ownership generation, unresolved predecessors and resource claims at the point of admission. Check **before** disclosing a brief or queuing work.
4. **Control effects.** Independently verify the previous effect and recheck all limits at each separately issued write, tool call or disclosure, including helpers and deferred work. Apply withdrawals at the earliest supported intake, including a message only the coordinator sees. Block affected admissions, results and effects while an update might be unread or the channel is lost, even if the coordinator crashes before forwarding it. A lagging mirror, stale lease or check followed by an unguarded write leaves a race. If the source cannot order or gate the effect, withhold work requiring that guarantee. Treat an already committed effect as real and an in-flight one as unresolved. A later grant cannot revive a stopped attempt or excluded output automatically.
5. **Observe and stop.** Record reported process state, independent target evidence and obligations separately. On withdrawal suspend affected use and sharing, request cancellation through a permitted route and verify termination, descendants, queued work and actual destinations. A cancellation reply alone releases nothing. Maintain the reader pause through the last comparison. Keep a stopped writer's partial work, including unrelated changes.
6. **Recover.** Begin with permitted inspection only. Prove release and one successor, or have the trusted control system atomically exclude the old and competing owners at all gates, including queued work. Allow the designated successor narrowly scoped reconciliation and cancellation of earlier attempts while those remain live. Bind a stop to the original attempt so a delayed cancellation cannot hit a replacement. Do not reopen normal starts or writes on a contested target. Compare all runs, including completed attempts, against an independent ordered history covering any possible rollback. Inspect real destinations. If coverage is missing, keep the affected work on hold.
7. **Reconcile.** Prefer a status query to a send. Recover the same operation by resubmission only with current approval, identical identity, inputs and destination and proven duplicate protection through the last possible late arrival. Give the transmission a fresh attempt ID. Keep the original open. A replacement needs proof of zero effect **and** no possible later effect. After partial work, authorize only a distinct, verified remainder. Release each resource only after its actors and obligations are accounted for.
8. **Continue.** Rebuild the eligible steps and dependency holds. Preserve interrupted refresh attempts and retry counts across runs, even before a work operation exists. For a wait, durably record the exact missing decision and last observed event position. Subscribe with replay, then recheck for an answer across registration. On a gap or restart catch up from durable history. Deduplicate deliveries, verify sender, scope and freshness again, and admit the next eligible action once. An unattended service must also detect a stopped owner and wake one authorized successor. A running chat waiting on a handle covers a narrower case.

**One recovery trace.** In project demo, assignment T7, generation 1 and run R1, a reader launch for step S3, operation review-1, attempt A7 is admitted. The reply never reaches R1. Generation 2, run R2 excludes R1 and a rival, discovers A7 by its saved reference and preserves the checkout pause. If A7 is active, only an authorized cancellation or continued observation is eligible. If it finished with a finding, verify permissions, stop, baseline and evidence, then resolve the finding. Only a verified correction at H2 warrants a new review operation and fresh attempt A8. A8 cannot close an unresolved A7 by itself.

#### Can a weaker contract fail?

These are **simulated traces**, with expected dispositions checked against [the recovery rules](../../templates/foundry/generalized/knowledge%20base/how-to/refresh-and-recover.md#if-it-goes-wrong). No client was interrupted or target mutated. The control in each pair must make progress.

| Pair | Counterexample and first safe decision | Control and release evidence |
|---|---|---|
| S1 · Missing reply | Intent A read back, service accepts A, response lost, owner dies. A launcher that records only returned IDs can launch twice. Find A by preassigned reference. Unknown or absent service history holds the assignment. | Suppress readback instead. No admission. With intact readback and receipt expect one original launch. An independent ordered witness must distinguish the two histories. |
| S2 · Returning writer | Owner 1's builder writes one file and queues another. Two successors claim the same resource. Only a proven exclusive recovery owner may cancel and reconcile. An old generation's delayed write must fail even after its owner returns. | After exclusion, verified stop and target inspection, preserve the first edit and unrelated work. If the builder failed, give a fresh builder only the remaining authorized scope. Require normal checks and fresh review. |
| S3 · Revocation | Same HEAD and a valid first write. The coordinator receives a withdrawal, or contact with the limits source fails. A cached grant would admit the next write. Hold even if a later heartbeat arrives. | With continually valid authority observe exactly one next effect. Repeat between final check and effect, crash before forwarding the withdrawal, then regrant. Exclude the earlier result. Require independent target evidence of zero new affected actions after withdrawal. |
| S4 · Stale evidence | Restore a pass and matching journal after a newer failure at the same commit. A matching hash of that pair proves little. Find the failure independently, reopen its dependents, continue unrelated eligible evidence work. | With complete matching history and unchanged dependencies proceed once. If history has a gap, retain the hold until authoritative evidence resolves it. |
| S5 · Interrupted refresh | An interruption while reopening rules can loop. With known attempt history narrow once to the smallest safe action and reread the rules and inputs it still needs. Unknown history or another interruption holds it. | With the missing source restored, refresh and proceed once. Check a stricter uncommitted instruction at unchanged HEAD as well as a changed base. |
| S6 · Wake-up | Answer lands between observing a wait and subscribing. A second delivery races restart. A notification alone loses the first or repeats the second. Reconcile from the recorded position and verify the actual grant. | A valid answer permits exactly one action. Duplicates, a superseded grant, an answer from a delegate or a later withdrawal must add zero. A missing event source holds affected action. |

#### What a result must tell the next reader

Illustrative private record with synthetic aliases. A delegate supplies claims. Only the coordinator writes the reconciled result and decides disposition. The service and destination retain independent receipts. Builders can inspect the authorized facts needed for each write. A fresh reader receives only approved evidence, never the recovery transcript. For real work resolve references to exact identities, full revisions and authorized evidence.

```json
{
  "version": 1, "project": "demo", "assignment": "T7", "generation": 2,
  "run": "R2", "step": "S3", "operation": "review-2", "attempt": "A8",
  "role": "reviewer-difficult", "grant": "G4", "intent": "I8", "receipt": "Q8",
  "checkout": {"root": "verified-root-2", "branch": "task/demo", "head": "H2",
               "source": "H1", "parent": "H1", "tested": "H2", "baseline": "B8"},
  "process": "completed", "effects": {"observed": "baseline matched", "changedPaths": []},
  "checks": [{"name": "correction review", "result": "fail", "evidence": "E3"}],
  "evidence": "verified", "verdict": "fail",
  "findings": [{"id": "F3", "severity": "high", "location": "guide.md#review",
                "problem": "A correction skips independent review", "disposition": "open"}],
  "designDiscoveries": [], "blockers": ["F3"],
  "recommendation": "Reopen the correction and arrange fresh review."
}
```

**Human report** — T7, S3, A8. The reviewer finished on H1 → H2. The baseline matched. E3 confirms a high-severity gap in the correction review. F3 blocks acceptance. Reopen the correction and review it independently.

Reject mismatched identities, missing or conflicting fields, unsupported versions and stale evidence. Missing data stays unknown. Compare a builder's actual changes and checks with the brief. Expect the [designer's ten points](../../templates/foundry/generalized/CODEX_ARCHITECT.md#delegate-a-design) or explained gaps. For review, verify the counterexample, scope, severity and [disposition](../../templates/foundry/generalized/knowledge%20base/how-to/coordinate-an-assignment.md#resolve-findings) independently. Keep corrections, disagreement and unresolved risk linked to the finding. A schema validates shape alone.

#### Where the contract belongs

| Home | Benefit | Trust, compatibility and upkeep |
|---|---|---|
| Project files | Portable obligations and proposed format alongside versioned roles. | Treat task edits as untrusted. A project cannot appoint its own authority. Divergent copies require version and adoption checks. |
| User configuration | Reusable client preferences and local connection settings. | Can drift or be absent on another host. Cannot establish assignment ownership or supersede local restrictions. |
| Shared server | One operator can guard admissions, recovery history and resource claims across clients. | Needs authorized operation, availability, authenticated access, recovery, compatible versions and coverage at every target. A bypass defeats the guarantee. |
| Combined | Project states requirements, user selects a trusted endpoint, operator enforces it. | Negotiate versions, operations and failure guarantees before use. Hold incompatible operations and preserve pending records across upgrades. |

Prefer existing approved records. Any private journal needs explicit location, readership and retention approval [outside repositories, worktrees, releases and Foundry Data](../../templates/foundry/generalized/knowledge%20base/how-to/refresh-and-recover.md#before-a-consequential-action). Keep it out of served content. Restrict its writes to the verified coordinator. Grant authorized successors access through the trusted route. Use opaque references in portable records. Minimize briefs, previews, command arguments, stored outputs and access to history. Keep credentials out entirely. Retain recovery evidence through reconciliation and the late-arrival interval. Verify any transfer to surviving records before approved deletion. If retention runs out first, block unsafe retries.

## Alternatives considered

| Proposal | Strongest case | Decisive limitation |
|---|---|---|
| A · Current native route | Fewest new components for a present coordinator. Runtime cost remains unmeasured. A smaller alternative is direct investigation where no independent role is required. | Better briefs and checks improve detection. They leave gaps at lost dispatch and revocation. |
| B · Small CLI launcher | A present coordinator could supervise a fresh process for each review and correction, pass the brief on standard input and request per-role sandbox and context settings. | The retired `0c017de:templates/foundry/generalized/.codex/run-role.py` validated six profiles, sandbox choices and positive limits, passed the brief on the command line and replaced itself with the CLI. Standard input addresses that argument exposure. As with A, losing the reply and the original coordinator still leaves no demonstrated recovery by intent. Current rules separately exclude B. |
| C · Native builders and CLI readers | Separate read-only environments could reduce the impact of a reader's mistake. | Adds a second approval, identity and recovery path while leaving the active writer problem intact. Even a perfectly confined reader still needs independent evidence. |
| D · Supervised CLI | A separate authority could survive a client loss. | Its value comes from durable admission and effect controls, which could also serve A. A process monitor alone cannot supply them. |

## Consequences

Continue independently permitted evidence work during a hold. Keep missing approvals, reviews, effects and tests visible. No candidate qualifies for unattended use on this evidence.

## Related knowledge

[Coordination and accountability](2026-12-16-foundry-coordination.md#account-for-every-delegate) · [Unfinished operations](2026-12-16-foundry-execution-state.md#keep-unfinished-operations-discoverable) · [Qualification cases](2026-12-16-foundry-workflow-adoption.md#prove-recovery-and-autonomy) · [Trust and disclosure](../principles.md#respect-trust-permission-and-disclosure-boundaries) · [Maintainer decisions](INDEX.md)
