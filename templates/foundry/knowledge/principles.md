# Principles

1. **Simplicity** — Prefer the simplest solution that satisfies the requirements.
2. **Clarity** — Make code and documentation easy to understand and modify.
3. **Necessity** — Solve actual problems and avoid speculative abstractions.
4. **Consistency** — Follow established project conventions.
5. **Single source of truth** — Avoid duplicating code, data and knowledge.
6. **Incremental improvement** — Prefer small, focused and verifiable changes.
7. **Critical thinking** — Challenge assumptions, including the user's and your own.
8. **Transparency** — Communicate uncertainty, trade-offs and limitations honestly.
9. **Compatibility** — Respect supported Foundry versions and public APIs.
10. **Data integrity** — Preserve existing user data and document references.
11. **Purposeful documentation** — Document what helps readers locate,
    understand and safely change the implementation. Avoid duplicating
    information easily discovered in code.

## Code organization

- Keep each file focused on a cohesive responsibility
- Keep Foundry document and sheet classes focused on integration
- Separate game rules, state changes and UI where practical
- Prefer composition and focused helpers
- Avoid circular dependencies and general-purpose utility collections
- Keep related code together and avoid unnecessary fragmentation

Use file size as a review signal.

| Lines | Guidance |
|---|---|
| Below 300 | Generally comfortable |
| 300–499 | Check cohesion |
| 500–800 | Review extraction opportunities |
| Above 800 | Require architectural justification |

Never split files solely to satisfy a line count.

## Refactoring

- Assess extraction opportunities in oversized or mixed-responsibility files
- Refactor incrementally within the approved scope
- Separate structural and behavioral changes where practical
- Preserve existing behavior during refactoring and verify it
- Propose broader refactoring separately
- Update architecture documentation when responsibilities or boundaries change

## Defensive complexity

- Require a concrete failure scenario to justify additional safeguards.
- Preserve permissions, technical constraints and data integrity.
- Identify redundant validation when modifying existing functionality.
- Propose removing unnecessary safeguards separately.
