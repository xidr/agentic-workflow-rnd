# Writing knowledge notes

Create or update a note when information has lasting value for future work.

## Choosing a note type

| Type | Purpose |
|---|---|
| Architecture | How the system works |
| Feature | What the system does |
| Decision | Why a choice was made |
| Bug | What is broken and how to reproduce it |
| Gotcha | Non-obvious behavior and common mistakes |
| How-to | How to perform a task |
| Reference | Facts, specifications and mappings |
| Roadmap | What is planned and in which order |

## Creating a note

1. Check the [knowledge index](../INDEX.md) and update an existing note if it covers the subject.
2. Choose a note type and use its [template](../templates/) when available.
3. Save the note in the corresponding directory. Add gotchas to [gotchas.md](../gotchas.md).
4. Link new notes from the relevant index or overview.
5. Verify the contents and links.

## Metadata

Set the metadata to match the record when copying a template.

| Template | Allowed statuses |
|---|---|
| [Bug](../templates/bug.md) | `open`, `investigating`, `resolved`, `closed` |
| [Decision](../templates/decision.md) | `proposed`, `accepted`, `rejected`, `superseded` |
| [Feature](../templates/feature.md) | `planned`, `in-progress`, `implemented`, `deprecated` |
| [Roadmap](../templates/roadmap.md) | `planned`, `active`, `paused`, `completed`, `cancelled` |

- **Bug severity** — `critical`, `major`, `minor`
- **Decision author** — `human`, `ai`
- **Decision date** — `YYYY-MM-DD`

## Roadmaps and task plans

Keep long-term project goals, milestones and deliverables in `knowledge/roadmaps/`.
The [General workflow](../workflows/general.md) stores each task's batches and implementation steps in `.plans/<task-slug>.md` at the worktree root.

## Writing rules

- Use lowercase, hyphen-separated filenames for new notes.
- Keep each note focused on one subject.
- Use concise, factual language and distinguish verified facts from assumptions.
- Use relative links within the repository.
- Link to existing knowledge instead of duplicating it.
- Omit optional sections that do not apply.
- Avoid restating details easily discovered in the code.
- Include counts and measurements only when they help explain a decision or verify a change.

## Maintenance

- Update affected notes when implementation changes.
- Remove obsolete information and repair broken links.
- Keep indexes and overviews current.

## Specialized guides

- [Document architecture](document-architecture.md)
