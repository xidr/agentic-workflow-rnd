# Document architecture

Use this guide during project discovery and when adding or changing a subsystem.
Follow the [note-writing guide](write-notes.md) for shared conventions.

## Map the system

1. Inspect the source code and existing project knowledge.
2. Identify subsystems by responsibility. Trace their entry points, dependencies and data flow.
3. Create or update the [architecture overview](../architecture/overview.md) with the project-wide lifecycle and subsystem map.
4. Use the [architecture template](../templates/architecture.md) for subsystem notes. Always include **Responsibilities** and **Entry points**. Other sections are optional.
5. Link each subsystem from the overview and explain when to read its note.
6. Verify execution paths and source links against the implementation.

## Organize subsystem notes

Start with one file per subsystem. When a note becomes difficult to navigate, split it into related notes under a directory with its own `overview.md`. Link that overview from the parent map.
