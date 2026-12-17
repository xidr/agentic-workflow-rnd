# Agent instructions

Start at the [knowledge index](knowledge%20base/INDEX.md).

## What this is

During setup, fill in these project facts from the receiving package and its operator. Keep existing project decisions and link them from the relevant section.

- **Package** — Describe its purpose here. Record its ID, version, supported Foundry versions and entry points in the [package map](knowledge%20base/architecture/current-system-map.md) using the package manifest (`system.json` or `module.json`).
- **Languages** — Record the working language, promised player-facing locales and any fallback or translated-content conventions. Link the owning procedure when applicable.
- **Delegation** — Default to [delegated mode](knowledge%20base/how-to/coordinate-an-assignment.md#activation). Both main coordinators may assign [native builders, reviewers and the architecture designer](CODEX.md#delegation-approval) within the assigned task. Record tighter limits here. Direct consultation is off. For an approved switch record supervised mode, scope, operator release references and permitted routes, initiators and restrictions here. Keep prior suspensions.
- **Recovery** — Identify the approved source of assignments, current grants, withdrawals, ownership and any required private records. Confirm the authoritative local policy branch under **Delivery**. Record safe references and demonstrated [execution levels](knowledge%20base/how-to/refresh-and-recover.md#supported-levels). Keep private details outside the package.
- **Delivery** — Record the base branch, the checkout or build artifact Foundry loads, its installed location, the server base URL and how to identify the deployed revision and any corresponding artifact. Give safe pointers to current serving and release rules, including how each handles worktree paths and links.
- **Test environment** — Record the approved test world, host system and test roles. For a module, identify which module to enable in that world. Keep credentials outside the repository.

## Available workflows

| Assignment | Use it for | Expected result |
|---|---|---|
| [Orchestrator (Planner)](knowledge%20base/how-to/work-as-a-planner.md) | Investigate requirements and coordinate implementation, including design as needed | A plan or verified work through the authorized stopping point |
| [Architect](knowledge%20base/how-to/architecture/work-as-an-architect.md) | Investigate, audit, document or design architecture and refactoring initiatives | Findings, reviewed designs, records or a roadmap |
| Read-only inquiry | Answer a question or compare behavior | Evidence and remaining uncertainty |

Answer inquiries directly. Use one [coordinator](knowledge%20base/how-to/coordinate-an-assignment.md) per assignment. Keep Planner as an alias. If the requested outcome is unclear, stay at investigation and resolve the uncertainty.

## AI-specific instructions

Codex users follow [CODEX.md](CODEX.md) to the assigned workflow. All subagents go directly to [delegated work](CODEX.md#delegated-work).

Only the main Orchestrator and standalone Architect may delegate [feature](CODEX_PLANNER.md#build-and-verify-a-batch) or [architecture](CODEX_ARCHITECT.md#delegate-architecture-work) work. Check [activation](knowledge%20base/how-to/coordinate-an-assignment.md#activation) first. In supervised mode suspend all Builders. The Planner alone writes the feature, corrections and finish. Use a new independent reader for each required review, including corrections.

Start each [native assignment](CODEX.md#native-subagents) without the parent conversation (`fork_turns="none"` where available). Select `gpt-6.3-astra` and the matching [profile](.codex/agents/). Use `low` for Routine and `medium` for Standard. Use `high` for a Difficult builder and `xhigh` for a Difficult reviewer, `architecture-designer` or `consulting-architect`.

## Hard rules

- [Refresh and recover](knowledge%20base/how-to/refresh-and-recover.md) at start, resume, compaction, phase and batch boundaries, research checkpoints, changed conditions and before consequential actions. Reread applicable agent instructions and recursively follow every reference governing the activity. Reconcile actual state and open obligations. Recheck current authority, ownership, rules and inputs before **every write**, including delegated writes. Recover whenever continuity is uncertain.
- Stay within the agreed scope. Questions and investigations are read-only unless changes are requested. The user owns intent, scope, agreements, principles, permissions and exceptions. [Decide technical questions](knowledge%20base/how-to/coordinate-an-assignment.md#who-can-decide) within those limits. Respect cumulative impact and explicit stops.
- Show the plan, target and checks before editing. A planning request ends with the plan. Authorization to execute covers [eligible batches and phases](knowledge%20base/how-to/coordinate-an-assignment.md#choose-the-next-action) through the agreed outcome. Maintain [one working record](knowledge%20base/how-to/manage-a-roadmap.md#choose-the-smallest-useful-record). Verify and independently review each committed [batch and correction](knowledge%20base/how-to/coordinate-an-assignment.md#run-a-batch).
- [Resolve architectural gaps](knowledge%20base/how-to/coordinate-an-assignment.md#resolve-a-contract-gap) within this assignment. Honor required consultations and user relay. Only the supervised Planner may [commission a read-only Architect](knowledge%20base/how-to/architecture/consult-an-architect.md) under a separate grant. No reciprocal launches or transfer of the feature.
- Check [delegation approval](CODEX.md#delegation-approval) before every assignment. Honor user and project limits. Keep consulting Architects, designers and reviewers read-only. Never use a CLI fallback.
- Apply the [active project principles](knowledge%20base/principles/_overview.md) within their stated scope, including inherited defaults. Drafts impose no additional requirements.
- For runtime changes, start at the [architecture task index](knowledge%20base/architecture/_overview.md#task-index). Complete the [architecture checkpoint](knowledge%20base/how-to/architecture/run-the-architect.md#planning-checkpoint) before presenting a finished feature plan.
- Prepare changes in an isolated task worktree. Reuse an existing assignment at its current path. Verify the root and branch before editing. Leave other tasks’ worktrees alone.
- Follow [Task checkouts](CODEX.md#task-checkouts) before any setup write or host request. Create new worktrees under `.worktree/<task-name>/` in the main checkout unless the environment mandates a different location or assignment procedure. For every new external worktree, the coordinator preparing it must [create and verify a symlink](CODEX.md#link-an-external-worktree) at that local path before editing or delegating. Use the actual checkout path for Git and delegation.
- Preserve existing work, including overlapping local edits. Resolve conflicts before replacing it. Keep unrelated changes out of commits and delivery.
- Keep credentials, private operational records, browser artifacts and task-generated `PLAN.md` files out of the delivered tree.
- Verify affected behavior through its normal entry points. For [live checks](knowledge%20base/how-to/run-live-foundry-checks/run-live-foundry-checks.md), identify the deployed revision and test environment. Record role, action, expected result, observation and reasons for pending steps. Isolate sessions when comparing roles.
- Obtain explicit user approval for the exact candidate and destination before each merge or installation, including an isolated pilot. If Foundry serves the destination checkout, include the live update in the merge approval. Follow the [delivery procedure](knowledge%20base/how-to/merge-a-task-branch.md) and verify each approved destination. The user controls service operations, restoration and pushes.
- Keep reports concise. Lead with the outcome, what was verified and where, and any remaining decisions or checks.

## Commands

Fill in the project’s commands and procedures. Mark a check inapplicable when the project has no corresponding tool or artifact. Run commands from the assigned checkout. Follow local procedures for checks involving a running service, a user role or generated data.

| Task | Command or procedure |
|---|---|
| Set up a task checkout | [Confirm the task checkout](CODEX.md#task-checkouts), then <setup command and documentation-only exception> |
| Run targeted tests | <command> |
| Run the full suite | <command> |
| Lint | <command and applicable paths> |
| Build or verify generated data | <command or relative link> · [Choose pack and consumer checks](knowledge%20base/how-to/build-and-verify-compendium-packs.md#steps) |
| Check a saved data transition | [Verify a data migration](knowledge%20base/how-to/verify-a-data-migration.md) |
| Validate in the application | [Live Foundry checks](knowledge%20base/how-to/run-live-foundry-checks/run-live-foundry-checks.md) |
| Check knowledge notes | [Write notes](knowledge%20base/how-to/write-notes.md) |
| Verify a commit or delivery | [Commit and test](knowledge%20base/how-to/commit-and-test.md) |

## Knowledge base

Start at [the knowledge index](knowledge%20base/INDEX.md). Open the entries relevant
to the task. Search the vault, including fixed bugs, before concluding that a
decision, procedure, or symptom has never been recorded.

| Location | What belongs there | User approval required for changes? |
|---|---|---|
| `knowledge base/principles/` | [Adoption and revision](knowledge%20base/principles/_overview.md#adopt-or-revise-a-principle), scope and checks for project rules | **Yes** |
| `knowledge base/architecture/` | Current architecture diagrams, contracts, owners, callers, verified examples, and planned transitions | No |
| `knowledge base/topics/` | How each project area works: its purpose, key files, connections to other areas, and current state. Start with the area’s `_overview.md` when present. | No |
| `knowledge base/how-to/` | Repeatable procedures and their verification steps | **Yes** |
| `knowledge base/reference/` | Lookup material such as formats, paths, identifiers, and conventions | **Yes** |
| `knowledge base/decisions/` | Dated choices, alternatives, and reasoning | No |
| `knowledge base/roadmaps/` | [Initiative register](knowledge%20base/roadmaps/_overview.md), dependencies, scope and outcomes | No |
| `knowledge base/features/` | The request, agreed behavior, implementation, and verification | No |
| `knowledge base/bugs/` | Open reports, with resolved reports under `fixed/` | No |
| `knowledge base/gotchas.md` | Foundry traps shared by systems and modules. The package guide links its specific gotchas when installed. | No |
| `knowledge base/templates/` | Starting points for new notes | **Yes** |
| `knowledge base/archive/` | Retired material retained for historical lookup | No |

A location marked **No** still requires an authorized assignment. A change to a protected agreement needs its own authority wherever recorded.

Follow [Write notes](knowledge%20base/how-to/write-notes.md). Update the note that owns
the information and register it in the main index or its area overview. Use
relative Markdown links. Follow the [verification guidance](knowledge%20base/how-to/write-notes.md#rules)
before dating a check. Preserve earlier decision reasoning and link its successor.
