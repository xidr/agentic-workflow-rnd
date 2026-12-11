# Agent instructions

Start at the [knowledge index](knowledge%20base/INDEX.md). Codex uses [the Codex workflow](CODEX.md). A delegated builder or reviewer follows its assignment in the supplied checkout.

## User-assigned role

The user chooses the role for each planner or architect chat. If the assignment is unclear, ask which role the user wants before starting either workflow.

- [Work as a planner](knowledge%20base/how-to/work-as-a-planner.md) when the user asks you to plan a feature.
- [Work as an architect](knowledge%20base/how-to/architecture/work-as-an-architect.md) when the user assigns architecture design, documentation, review, or a decision.

When a plan needs an architecture decision, the planner gives the user a prompt for a separate architect chat. The user brings the agreed decision back to the original planner chat and asks the planner to continue.

## What this is

During setup, fill in these project facts from the receiving package and its operator. Keep existing project decisions and link them from the relevant section.

- **Package** — Describe its purpose here. Record its ID, version, supported Foundry versions and entry points in the [package map](knowledge%20base/architecture/current-system-map.md) using the package manifest (`system.json` or `module.json`).
- **Delivery** — Record the base branch, the checkout or build artifact Foundry loads, its installed location, the server base URL and how to identify the deployed revision.
- **Test environment** — Record the approved test world, host system and test roles. For a module, identify which module to enable in that world. Keep credentials outside the repository.

## Commands

The included CLI launcher requires Python 3.11 or later and Codex CLI on PATH. Fill the remaining rows from the project's scripts and procedures. Mark a check inapplicable when the project has no corresponding tool or artifact. Run commands from the assigned checkout. Use the project procedures for checks
that depend on a running service, a particular user role, or generated data.

| Task | Command or procedure |
|---|---|
| Set up a task checkout | <setup command and documentation-only exception> |
| Start a separate architect chat | `python3 .codex/run-role.py architect '<architect brief>'` |
| Launch a CLI builder | `python3 .codex/run-role.py builder-standard '<batch brief>'`. Choose the [builder tier](CODEX.md#3-approve-and-record-the-plan) and supply the absolute checkout, branch, steps and checks. |
| Launch a CLI reviewer | `python3 .codex/run-role.py reviewer-standard '<review brief>'`. Substitute the [selected review tier](CODEX.md#choose-the-review-tier) and include the checkout, branch, base, tested commit, risk, affected callers and check results. CLI reviewers run read-only. |
| Run targeted tests | <command> |
| Run the full suite | <command> |
| Lint | <command and applicable paths> |
| Build or verify generated data | <command or relative link> |
| Validate in the application | [Live Foundry checks](knowledge%20base/how-to/run-live-foundry-checks/run-live-foundry-checks.md) |
| Check knowledge notes | [Write notes](knowledge%20base/how-to/write-notes.md) |
| Verify a commit or delivery | [Commit and test](knowledge%20base/how-to/commit-and-test.md) |

## Hard rules

- Be concise when answering the user. Lead with the answer or outcome and include only the details the user needs to understand it, verify it, or decide what to do next.
- Apply the [accepted principles](knowledge%20base/principles/_overview.md) when
  planning, implementing, and reviewing. For runtime changes, start at the
  [architecture implementation index](knowledge%20base/architecture/_overview.md#task-index).
- Before presenting a finished feature plan, complete the
  [architecture checkpoint](knowledge%20base/how-to/architecture/run-the-architect.md#planning-checkpoint).
  Trace the normal entry points, the code that owns the behavior, and affected callers.
- Reuse the worktree assigned to the task at its existing path, including an
  IDE-managed worktree. If none is assigned, create `.worktree/<task-name>/`
  at the root of this project's main checkout. Verify the checkout root and
  branch before editing. Leave other tasks' worktrees alone.
- Keep credentials, private browser artifacts, and `PLAN.md` out of the delivered tree.
- For browser checks, identify the deployed revision and test environment.
  Record the role, action, expected result, observation, and reason for any
  pending step. Use isolated sessions when comparing roles.

## Knowledge base

Start at [the knowledge index](knowledge%20base/INDEX.md). Open the entries relevant
to the task. Search the vault, including fixed bugs, before concluding that a
decision, procedure, or symptom has never been recorded.

| Location | What belongs there | User approval required for changes? |
|---|---|---|
| `knowledge base/principles/` | Current wording, scope, and checks for accepted standing rules | **Yes** |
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
relative Markdown links. Change `verified:` after checking the claim against
the implementation. Preserve earlier decision reasoning and link its successor.
