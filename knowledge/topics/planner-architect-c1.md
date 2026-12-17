# Who gets credit for Awareness?

A worked case for [Planner and Architect coordination](../how-to/verify-planner-architect-coordination.md#acceptance-cases). **Simulation only.** The exchanges, grant, review roles, subject and IDs below are invented for the exercise. No Architect ran. No decision, publication or V2 milestone in Rogue Trader is implied.

## Start with the same display

Take [Rogue Trader X](references.md#systems) at `01d9a2aaff26f22ba5eb50e8e6424af39a136974`. Resolve source paths below in that snapshot. The separate 17 December 2026 `HANDOFF.md` (untracked, SHA-256 `8e8ffc21515151a062b73a56f22090c50c62883ee1a21d62b670738c0788356e`) reports 25 passing offline cases and an overlapping creator and v1 replay with two Awareness Items left after retry. The committed `knowledge/bugs/basic-skill-import-overlap.md` records overlapping **API** calls. Neither establishes live timing.

- `script/rogue-trader-x.js:102` registers the creator hook. `script/rules/basic-skills.mjs:11` reads the pack and selects before the embedded write. `script/data/skills.mjs:148` compares owned keys. Two clients can both select the missing key.
- `script/api.mjs` checks the Actor in `actorFor`. Line 57 exposes `addBasicSkills({actorUuid})`. The response maps the created Items to keys. The call carries no public retry ID. Compare `script/sheets/character/tests-context.mjs:73` with the target in `knowledge/architecture/diagrams/03-workflows/grants.md`.
- In the [two histories](../decisions/2026-12-16-foundry-coordination.md#who-created-the-skill) start with Awareness as the only missing eligible key. Both end with one untrained Awareness at 18 in Tests for an Explorer with Perception 37. If the creator supplied it, the confirmed v1 result is `added: []`. If this API call created it, its confirmed result is `added: ["awareness"]`. Counting survivors cannot distinguish them.

## Rehearse the exchange

Use an isolated fixture. At this pin the project requires user relay and assigns Level 4 publication to the Architect. It also restricts Designer briefs to the main Architect. A live change needs a project decision on E4 and publication, installation and operator release. Only an explicitly authorized isolated validation can precede release. This exercise grants none of them.

| Round | Simulated exchange under the [consultation procedure](../../templates/foundry/generalized/knowledge%20base/how-to/architecture/consult-an-architect.md) |
|---|---|
| Planner · Q1 | Parent P, question Q1, owner Planner, source as pinned above. Ask for a recommendation on internal ordering and receipt fields only. How can independent clients order skill acquisition and prove the creator of each key after a lost reply? Trace H2 and A1 through Characters to Tests. Cover two owners without a GM and every race in the caller table. Supply Level 4 text and diagrams, affected Levels 1–3, compatibility and checks. No changes to gameplay, rights, public API or old data. |
| Grant G · attempt 1 | In a host that accepts standing permission, allow the assigned Planner to send this question, one evidence answer and up to two revision requests to one named, already established Architect chat. Permit its metadata, waits and complete replies, with no reverse send. Limit evidence to the listed sources, synthetic traces and relevant findings. Expire on closure, withdrawal or exhaustion. Authorize fresh Difficult challenge separately. Before dispatch bind the real root, branch, HEAD, participants, expiry, operation IDs and read positions privately. |
| Architect · attempt 1 | Which identifier can the module pass again? Can native Loot writes occur outside the character sheet? Return this evidence request and stop. |
| Planner · attempt 2 | Recheck G and the attempt record. Return just the signature, the G8 case and the conflicting observations. The API supplies only the Actor argument. A native Loot delivery can fill the key. |
| Architect · draft 1 | Queue imports on each client. Read owned keys just before writing. Add a request marker after creation. On timeout, infer success from the surviving key. |
| Independent challenge · F1 | The Planner reconciles the Architect turn and freezes the candidate and review checkout for a fresh Difficult reader. Interleave two owners without a GM. Each reads absent, both create. Even with one surviving Item a crash between creation and the marker makes the two histories indistinguishable. A removed copy can also let a delayed attempt create again. Reject draft 1. Preserve all three failures. |
| Planner · attempt 3 | After reconciling the readers and comparisons, send F1 against draft 1. Request a revised design for all writers. Keep draft 1 rejected and the build blocked. |
| Architect · draft 2 | Return the conditional proposal below. F1 requires shared ordering, indivisible evidence and rejection of obsolete attempts. No evidence yet identifies a usable implementation for every writer. |
| Fresh challenge · F2 | A different Difficult reader challenges the exact draft 2 and integrated levels. Try a native G8 write between the absence check and creation. Interrupt a batch after one key. Reuse an Actor ID after deletion. If the writer cannot exclude or detect each conflict at commitment, the proposal cannot authorize a switch. Keep feasibility open. |

In this simulation both participants check current limits before every operation. They reconcile each attempt and compare reader baselines before proceeding. The Planner reads each complete final turn under G. Nobody copies the replies. To repeat via native consultation use a **different grant** covering fresh attempts for Q1. Carry only the approved pins, versions, findings and missing inputs between them. Never use a fresh agent to evade a refusal. In either trial report what the client actually did, including any consent prompt.

A returning Planner finds this summary in the simulated feature checkpoint.

> P · Q1 · Planner owns C1. Draft 1 rejected on F1. Draft 2 challenged, F2 open. Nothing adopted or recorded. Three completed Architect rounds and two challenges reconciled in the private record. One revision request remains under G, subject to a fresh permission check. Obtain proof for the native Loot path and partial writes before requesting a material revision. Hold the pilot and all dependent callers.

## Replay the failing proposal

This offline model interleaves select, create and mark for one hook and one API call on different clients. It records the actual writer separately from what a recovering reader could see before the marker. It uses no project code.

```python
from itertools import combinations

duplicates = 0
unmarked = set()
for hook_steps in combinations(range(6), 3):
    steps = {"hook": 0, "api": 0}
    selected, items, markers = {}, [], []
    for tick in range(6):
        caller = "hook" if tick in hook_steps else "api"
        step = steps[caller]
        steps[caller] += 1
        if step == 0:
            selected[caller] = not items
        elif step == 1 and selected[caller]:
            items.append("awareness")
            if len(items) == 1 and not markers:
                unmarked.add((tuple(items), caller))
        elif step == 2 and selected[caller]:
            markers.append(caller)
    duplicates += len(items) == 2

assert duplicates == 12
assert unmarked == {(("awareness",), "hook"), (("awareness",), "api")}
print(duplicates, "duplicate schedules out of 20")
```

Running the model with Python 3 produced 12 duplicate schedules out of 20. Both writers could leave the same single unmarked key. These counts describe the model, with no frequency or timing claim for Foundry.

## Proposed Level 4 return

**Proposed wording for review.** This is draft 2 for Q1. It specifies what a replacement must prove. The source project remains unchanged. No host primitive providing these guarantees has been demonstrated.

### Component contract

Characters owns `grantMissingBasic` in this proposal. H2 admits only the creating client on Explorer or NPC, returns immediately and logs failure. A1 retains the v1 Actor lookup, readiness and owner or GM gate including Loot. Two owners must be able to operate with no active GM. K3 supplies keyed, ungrouped Basic skills in pack order. For a missing pack or no additions return `{actorUuid, added: []}` to v1. A real lookup, permission, read or write failure rejects.

Order conflicting operations at one authoritative writer for the original Actor. At commitment recheck current rights, original subject, expected revision, source and caller-specific eligibility. A different client must see this commitment or lose its stale write. Reject obsolete attempts, including a delayed one after a newer write or removal. Each key already present on **any** owned skill, even a specialization, excludes import. Otherwise create one untrained copy with a new embedded ID and the pack UUID as origin. Keep existing IDs, origins and training intact, including duplicate, grouped and keyless Items. Never repair by deleting a competing Item.

```mermaid
flowchart TD
    H["Creator or v1 key"] --> A["Order at Actor writer"]
    W["Other writers"] -. share order .-> A
    A --> C{"Still authorized?"}
    C -->|No| D["Stop and reconcile"]
    C -->|Yes| P{"Key outcome?"}
    P -->|Uncertain| D
    P -->|Final| R["Use receipt once"]
    P -->|New| S{"Key owned?"}
    S -->|Yes| N["Record no addition"]
    S -->|No| B["Commit Item with receipt"]
    N --> R
    B -->|Confirmed| R
    B -->|Lost reply| D
```

### Data and recovery contract

Before dispatch bind a durable internal request ID to the initiating principal, original Actor incarnation, entry route, immutable inputs and ordered candidate keys. Resolve linked aliases to the same Actor and keep distinct synthetic subjects separate. Reject reuse with a different initiator, subject, route or payload. Retain the binding and final outcomes for the full lifetime of possible delayed attempts. Recheck access before exposing a result.

For each key, commit its outcome with any write under the same conflict check. A unique request and key can have only one final outcome. Record the request, key, order, revision, created or skipped status and, on creation, the original parent, new Item ID and source UUID. Record a terminal rejection separately from an uncertain outcome. Preserve proof through edits, transfers and deletion. An Item flag written afterwards cannot establish this evidence.

```mermaid
flowchart LR
    A["Actor incarnation"] -->|scopes| R["Request<br/>ID, principal, route, inputs"]
    R -->|ordered keys| E["Key outcome<br/>order, status, source"]
    E -->|created only| I["Item at creation<br/>parent and new ID"]
    E -->|completed v1| K["added<br/>own creations only"]
```

Reconcile interrupted keys from the authoritative history even when work moves to another session. Resume only proven unfinished work under the original identity after excluding late effects. Never replay a completed key. Do not report a partial or uncertain result as success. For a successful call return `{actorUuid: actor.uuid, added}`. Include only this completed v1 request's proven creations in pack order. An internal retry recovers its own result. A separate public invocation is a new request. It cannot inherit credit by matching arguments. After a genuine removal it can fill the gap again.

## Challenge the other callers

Test both orders, a pause between selection and commitment, and a delayed response for each relevant writer. Compare saved records immediately, after reopening and after reload. These are expected observations.

| Race or failure | Required distinction |
|---|---|
| H2, A1 and another owner | For overlapping eligible acquisitions expect one new Item. Only a winning API call reports the key. Test NPC separately. Exclude an ineligible creator, deny revoked access and reconcile every missing pack, veto, partial failure and lost reply. |
| Split credit after a lost reply | Start with two missing keys, `awareness` and a synthetic `other`. H2 creates Awareness. A1 creates only `other` and loses the reply. Recover A1 by its internal request ID and verify `added: ["other"]`. A new call against the unchanged Actor reports `added: []`. Repeat with the winners reversed and expect `["awareness"]` for the original request. |
| C3 purchase, C5 rollback | Preserve a prior paid level and cost. If import wins, replan the 100 XP purchase against the imported Item, reconfirm changed terms and charge at most once. Revalidate any clashing rollback preview and the actual XP and rank. |
| U1 edit and C4 deletion | Recheck key, kind and rating. If a twin becomes Advanced during confirmation, refuse to delete the last eligible plain Basic copy. Preserve the separate NPC Tests gate. Check competing removals and a later genuine gap. |
| G7 Give | Order incoming and outgoing effects on the right Actors. Arrival first excludes import. A later intentional Give still transfers its own Item. Never credit the transfer to v1. |
| C7 character drop | An earlier keyed copy excludes import. A later duplicate plain drop warns and creates nothing. A specialization remains distinct for drop. Keep the incoming keyless name fallback separate from import matching. |
| G8 native Loot drop | A native arrival first excludes v1. A deliberate copy after v1 remains eligible. Preserve both when intended. Require evidence of the actual order even during a lost response. |
| C2 preparation, T1 roll and retained readers | Verify one untrained Awareness at 18 for Perception 37 in the creator and API overlap pilot. Compare Tests, rolls, Development, training, scripts and export against saved IDs, keys, levels and origins on new and legacy examples. |

## Publication decision

From `knowledge/architecture/`, trace the external v1 guarantee in `diagrams/01-system/system-map.md`, the Characters owner in `diagrams/02-subsystems/characters.md` and recovery in `diagrams/03-workflows/grants.md`. Keep Level 1 access and Level 2 ownership unchanged if proved. At Level 3 add “If creation is uncertain, reconcile the original request before any retry or credit.” If the design instead needs a new service, writer, disclosure or API promise, reopen the affected levels and decision rights together. A required request parameter or active GM needs the user.

For authorized publication, link the proposed `diagrams/04-component-implementation/basic-skills.md` from its level overview, parent workflow and C1 step in `refactor-plan.md`. Link back to the parent workflow and level index. Connect `component-boundaries.md` and the owning decision. Verify the [integrated publication](../../templates/foundry/generalized/knowledge%20base/how-to/architecture/consult-an-architect.md#publish-the-contract) at its commit, including authorship, approvals, rendered diagrams and the fresh reader's answer to “Which request gets credit?” Preserve the pilot and caller checks separately. See the [disposable recording check](../how-to/verify-planner-architect-coordination.md#check-the-proposed-record).

**Exercise result** — The simulated Planner rejected draft 1 and kept draft 2 as a conditional proposal. No version is adopted or recorded in the project. F2 remains open. Any changed design needs a new attempt and fresh challenge. The next technical observation would be proof that every conflicting writer, including native G8, can participate in the same order and preserve request evidence across sessions. Until then keep the existing path and the defect visible. No implementation, release or live result follows from this rehearsal.

## Map an eventual upgrade

At this pin compare `AGENTS.md`, the Persistent decision E4, the Codex-only decision, the Level 4 handoff and all active and paused plans against the [controlled switch](../how-to/upgrade-a-project-knowledge-base.md#switch-coordinator-workflows). Preserve `knowledge/`, `.worktrees/`, the `task/<slug>` rule and local guard checks. Reconcile `tools/check-codex-assignment.sh`, its callers and rejection tests with the eighth profile and its initiator limits. Retain the local test and calibration requirements. Only the main Architect can commission a Designer at the source pin. A direct consultation cannot borrow that right.

The local `master` is served directly. A merge would also be a live update. Resolve the publication conflict explicitly, keep private attempts out of served content and Git, and require separate fresh and resumed client evidence before releasing each operation. No project edits or operational validation were undertaken.
