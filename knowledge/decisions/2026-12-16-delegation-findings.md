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
