# Document architecture

Follow the [note-writing guide](write-notes.md) for shared conventions.

## Map the project

1. Inspect source code and existing knowledge.
2. Identify subsystems by responsibility.
3. Document the lifecycle and subsystem map in the [overview](../architecture/overview.md).
4. Link existing knowledge wherever sufficient.

## Document a subsystem

Create a subsystem note when understanding it requires tracing multiple
responsibilities or existing knowledge makes navigation difficult.

- Use the [architecture template](../templates/architecture.md).
- Always include responsibilities and entry points. Other sections are optional.
- Organize entry points by task or symptom.
- Identify state ownership and important dependencies.
- Keep execution flows inline.
- Link relevant regression tests when useful. Describe what they actually verify.
- Link the note from the overview and common tasks from the knowledge index.

## Related repositories

For each related package, maintain `ARCHITECTURE.md` at its repository root and link it from the README.

- Responsibilities and boundaries.
- Entry points and implementation locations.
- Dependencies and public API usage.
- Data ownership and behavior when disabled.
- Known limitations and relevant verification.

Keep installation, build and test commands in the README.
Split architecture notes only when navigation becomes difficult.

## Maintenance

- Verify execution paths and links against the implementation.
- Update affected notes when responsibilities or behavior change.
- Avoid duplicating code, feature descriptions and decisions.
- Split notes only when navigation becomes difficult.

## Success criterion

A fresh reader can locate the relevant implementation, understand
the consequences of a change and identify appropriate verification.
