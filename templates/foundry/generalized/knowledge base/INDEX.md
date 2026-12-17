---
title: Knowledge base index
created: 2026-12-07
updated: 2026-12-17
tags: [index]
status: draft
---

# Knowledge base index

Start here when working on a Foundry VTT system or module. Follow the entry that answers your question. When adapting this template to an existing project, keep its useful entries and link to the notes that already own each subject.

## Start by task

| What do you need? | Where to start |
|---|---|
| Find the rules that apply to a change | [Project principles and adoption status](principles/_overview.md) |
| Recover an assignment or check authority before acting | [Refresh and recover](how-to/refresh-and-recover.md) · [Choose the next action](how-to/coordinate-an-assignment.md#choose-the-next-action) |
| Coordinate technical work or resolve a design discovery | [Coordinate an assignment](how-to/coordinate-an-assignment.md) |
| Commission a design, request a revision or reconcile a lost answer | [Consult an Architect](how-to/architecture/consult-an-architect.md) · [Recover a consultation](how-to/refresh-and-recover.md#recover-a-consultation) |
| Find an initiative or plan a phase | [Roadmap register](roadmaps/_overview.md) · [Manage a roadmap](how-to/manage-a-roadmap.md) |
| Check for a recurring Foundry trap | [Shared Foundry gotchas](gotchas.md) |
| Find a component owner, a caller, or a diagram | [Architecture task index](architecture/_overview.md#task-index) |
| Plan and coordinate implementation | [Work as an Orchestrator (Planner)](how-to/work-as-a-planner.md) |
| Check a feature plan against the architecture | [Implementation architecture checkpoint](how-to/architecture/run-the-architect.md#planning-checkpoint) |
| Investigate, design, document or audit architecture | [Work as an architect](how-to/architecture/work-as-an-architect.md) |
| Resolve an implementation discovery without changing coordinators | [Resolve a contract gap](how-to/coordinate-an-assignment.md#resolve-a-contract-gap) |
| Choose a note, diagram level or workflow record | [Author architecture notes](how-to/architecture/author-architecture-notes.md) |
| Investigate a bug or verify its fix | [Investigate a bug](how-to/commit-and-test.md#investigate-a-bug) · [Verify a fix](how-to/commit-and-test.md#verify-a-fix) |
| Check a pack or its translations, saved links or callers | [Choose pack and consumer checks](how-to/build-and-verify-compendium-packs.md#steps) |
| Check existing records across an upgrade | [Verify a data migration](how-to/verify-a-data-migration.md) |
| Verify behavior in a running test world | [Run live Foundry checks](how-to/run-live-foundry-checks/run-live-foundry-checks.md) · [Use Playwright MCP](how-to/run-live-foundry-checks/use-playwright-mcp-for-foundry.md) |
| Compare actions and visibility across roles | [Check multiple clients](how-to/run-live-foundry-checks/run-live-foundry-checks.md#check-multiple-clients) |
| Check and commit a change | [Check and commit a package change](how-to/commit-and-test.md) |
| Deliver a verified change | [Merge a task branch](how-to/merge-a-task-branch.md) · [Deploy to live](how-to/deploy-to-live.md) |
| Add or maintain a knowledge note | [Write notes](how-to/write-notes.md) |

## Project records

Register new records here or in an area overview [reachable from this index](how-to/write-notes.md#rules). When restoring a snapshot, create the top-level directories in the [layout](how-to/write-notes.md#layout) even when empty. Include `bugs/fixed/` for resolved reports and `archive/` for retired material.

### Open bugs

List open and investigating reports here. Search `bugs/fixed/` for earlier occurrences.

## Note templates

Check [edit permissions](../AGENTS.md#knowledge-base) and [how to write and register a note](how-to/write-notes.md#rules). Paths are relative to this index.

| What do you need to record? | Start with | Save in |
|---|---|---|
| A reproducible problem or an issue to investigate | [Bug](templates/bug.md) | `bugs/` |
| A choice between alternatives and its consequences | [Decision](templates/decision.md) | `decisions/YYYY-MM-DD-short-title.md` |
| A feature request, agreed behavior and verification | [Feature](templates/feature.md) | `features/` |
| A repeatable procedure and how to check it | [How-to](templates/how-to.md) | `how-to/` |
| A standing rule, its scope and observable checks | [Principle](templates/principle.md) | `principles/` |
| Facts to look up, such as identifiers or formats | [Reference](templates/reference.md) | `reference/` |
| An initiative spanning phases, assignments or worktrees | [Roadmap](templates/roadmap.md) | `roadmaps/` |
| How an area works today and where to start | [Topic](templates/topic.md) | `topics/` or `topics/<area>/` |
