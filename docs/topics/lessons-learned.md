# Lessons learned

## Keep workflows easy to change

The previous workflow grew so complex that the maintainer found it easier to start over than to adapt it. The [workflow redesign proposal](../decisions/2026-12-21-build-a-new-workflow.md) describes the problem.

Before adding a mandatory step, ask what failure it prevents and which tasks need it. For example, [General](../workflows/general.md) includes a reviewer pass, while [Fasty](../workflows/fasty.md) leaves it optional.
