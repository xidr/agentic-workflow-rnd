# Agent instructions

Read the workflow for the tool running this session, then read `knowledge base/INDEX.md`.

- Codex uses `CODEX.md`.

Keep only the tools enabled for this project in the list above. A delegated
builder or reviewer follows its assignment in the supplied checkout. Only the
feature planner selects a workflow or requests plan approval.

## What this is

<Project purpose, runtime, supported versions, and where users encounter it.>
<Which checkout or artifact runs in production, and how to identify the test environment.>
<Any important distinction between shipped behavior, legacy behavior, and planned work.>

## Commands

Run commands from the assigned checkout. Use the project procedures for checks
that depend on a running service, a particular user role, or generated data.

| Task | Command or procedure |
|---|---|
| Set up a task checkout | <setup command and documentation-only exception> |
| Run targeted tests | <command> |
| Run the full suite | <command> |
| Lint | <command and applicable paths> |
| Build or verify generated data | <command or relative link> |
| Validate in the application | <relative link to smoke or browser guide> |
| Check knowledge notes and mirrored instructions | [Write notes](knowledge%20base/how-to/write-notes.md) |
| Verify a commit or delivery | [Commit and test](knowledge%20base/how-to/commit-and-test.md) |

## Hard rules

- Apply the [accepted principles](knowledge%20base/principles/_overview.md) when
  planning, implementing, and reviewing. For runtime changes, start at the
  [architecture implementation index](knowledge%20base/architecture/_overview.md#task-index).
- Before presenting a finished feature plan, complete the
  [architecture checkpoint](knowledge%20base/how-to/architecture/run-the-architect.md#planning-checkpoint).
  Trace the normal entry points, the code that owns the behavior, and affected callers.
- Make changes in the isolated checkout assigned to the task. Reuse a linked
  app-managed checkout assigned to this feature and keep its existing path.
  Verify the checkout root and branch before editing. Leave other tasks'
  worktrees alone.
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
| `knowledge base/gotchas.md` | Non-obvious traps that have cost time | No |
| `knowledge base/templates/` | Starting points for new notes | **Yes** |
| `knowledge base/archive/` | Retired material retained for historical lookup | No |

Follow [Write notes](knowledge%20base/how-to/write-notes.md). Update the note that owns
the information and register it in the main index or its area overview. Use
relative Markdown links. Change `verified:` after checking the claim against
the implementation. Preserve earlier decision reasoning and link its successor.


## Shared with other tools

Keep **What this is**, **Commands**, **Hard rules**, and **Knowledge base**
identical in the enabled entry files that carry them. Keep **What to check**
identical in the enabled reviewer files. Run the mirror checks after editing
either set. Tool-specific lifecycle and model settings belong in that tool's
workflow and role configuration.
