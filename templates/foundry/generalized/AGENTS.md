# Agent instructions

Start at the [knowledge index](knowledge%20base/INDEX.md).

## What this is

During setup, fill in these project facts from the receiving package and its operator. Keep existing project decisions and link them from the relevant section.

- **Package** — Describe its purpose here. Record its ID, version, supported Foundry versions and entry points in the [package map](knowledge%20base/architecture/current-system-map.md) using the package manifest (`system.json` or `module.json`).
- **Languages** — Record the working language, promised player-facing locales and any fallback or translated-content conventions. Link the owning procedure when applicable.
- **Delegation** — Use [native builders and reviewers](CODEX.md#delegation-approval) within user-assigned tasks. Only the main architect may also assign `architecture-designer` for read-only proposals. Record any tighter project limits here.
- **Delivery** — Record the base branch, the checkout or build artifact Foundry loads, its installed location, the server base URL and how to identify the deployed revision and any corresponding artifact.
- **Test environment** — Record the approved test world, host system and test roles. For a module, identify which module to enable in that world. Keep credentials outside the repository.

## Available workflows

| Assignment | Use it for | Expected result |
|---|---|---|
| [Planner](knowledge%20base/how-to/work-as-a-planner.md) | Plan and deliver a feature or fix | An approved plan, verified batches and a delivery report |
| [Architect](knowledge%20base/how-to/architecture/work-as-an-architect.md) | Design, document or review architecture, or resolve a planner’s question | A design, documentation, findings or a decision for the planner |
| Read-only inquiry | Answer a question or compare existing behavior | An answer with evidence and remaining uncertainty |

Answer inquiries directly. The user assigns the planner or architect role to a chat. If the assignment is unclear, ask before starting either workflow. For a standalone architecture task, start in the architect chat.

## AI-specific instructions

Codex users follow [CODEX.md](CODEX.md) to the assigned workflow. All subagents go directly to [delegated work](CODEX.md#delegated-work).

The planner and architect use fresh native Codex subagents for [feature](CODEX_PLANNER.md#build-and-verify-a-batch) and [architecture](CODEX_ARCHITECT.md#delegate-architecture-work) assignments. Only these two coordinators delegate. Use a new independent reader for each required review, including corrections.

Start each [native assignment](CODEX.md#native-subagents) without the parent conversation (`fork_turns="none"` where available). Select `gpt-6.3-astra` and the matching [profile](.codex/agents/). Use `low` for Routine and `medium` for Standard. Use `high` for a Difficult builder and `xhigh` for a Difficult reviewer or `architecture-designer`.

## Hard rules

- Stay within the agreed scope. Treat investigations as read-only unless the user also requests changes. Obtain agreement before expanding the scope.
- Before editing, identify the target, planned changes and checks. Resolve uncertainties that affect scope, behavior, destination or verification with the user. Delegates follow the assigning planner’s or architect’s brief and return unresolved questions to that coordinator. A read-only assignment never authorizes edits.
- Keep the planner and architect in separate chats. The user manually carries the [planner’s prompt](knowledge%20base/how-to/architecture/run-the-architect.md#architect-prompt) to the architect and brings the [decision](knowledge%20base/how-to/architecture/resolve-a-planner-architecture-question.md#return-message) back. Neither coordinator may launch the other or send the handoff directly.
- Check [delegation approval](CODEX.md#delegation-approval) before every assignment. Honor user and project limits. Keep designers and reviewers read-only. Never use a CLI fallback.
- Apply the [active project principles](knowledge%20base/principles/_overview.md) within their stated scope, including inherited defaults. Drafts impose no additional requirements.
- For runtime changes, start at the [architecture task index](knowledge%20base/architecture/_overview.md#task-index). Complete the [architecture checkpoint](knowledge%20base/how-to/architecture/run-the-architect.md#planning-checkpoint) before presenting a finished feature plan.
- Prepare changes in an isolated task worktree. Reuse an existing assignment at its current path. Verify the root and branch before editing. Leave other tasks’ worktrees alone.
- Create new worktrees under `.worktree/<task-name>/` in the main checkout unless the environment mandates a different location or assignment procedure. For every new external worktree, the planner or architect preparing it must [create and verify a symlink](CODEX.md#link-an-external-worktree) at that local path before editing or delegating. Use the actual checkout path for Git and delegation.
- Preserve existing work, including overlapping local edits. Resolve conflicts before replacing it. Keep unrelated changes out of commits and delivery.
- Keep credentials, private browser artifacts and task-generated `PLAN.md` files out of the delivered tree.
- Verify affected behavior through its normal entry points. For [live checks](knowledge%20base/how-to/run-live-foundry-checks/run-live-foundry-checks.md), identify the deployed revision and test environment. Record role, action, expected result, observation and reasons for pending steps. Isolate sessions when comparing roles.
- Obtain user authorization before merging or updating an installed package. If Foundry serves the destination checkout, include the live update in the merge approval. Follow the [delivery procedure](knowledge%20base/how-to/merge-a-task-branch.md) and verify each approved destination. The user controls the service and pushes changes.
- Keep reports concise. Lead with the outcome, what was verified and where, and any remaining decisions or checks.

## Commands

Fill in the project’s commands and procedures. Mark a check inapplicable when the project has no corresponding tool or artifact. Run commands from the assigned checkout. Follow local procedures for checks involving a running service, a user role or generated data.

| Task | Command or procedure |
|---|---|
| Set up a task checkout | <setup command and documentation-only exception> |
| Run targeted tests | <command> |
| Run the full suite | <command> |
| Lint | <command and applicable paths> |
| Build or verify generated data | <command or relative link> · [Check compendium packs](knowledge%20base/how-to/build-and-verify-compendium-packs.md) |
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
| `knowledge base/features/` | The request, agreed behavior, implementation, and verification | No |
| `knowledge base/bugs/` | Open reports, with resolved reports under `fixed/` | No |
| `knowledge base/gotchas.md` | Foundry traps shared by systems and modules. The package guide links its specific gotchas when installed. | No |
| `knowledge base/templates/` | Starting points for new notes | **Yes** |
| `knowledge base/archive/` | Retired material retained for historical lookup | No |

Follow [Write notes](knowledge%20base/how-to/write-notes.md). Update the note that owns
the information and register it in the main index or its area overview. Use
relative Markdown links. Follow the [verification guidance](knowledge%20base/how-to/write-notes.md#rules)
before dating a check. Preserve earlier decision reasoning and link its successor.
