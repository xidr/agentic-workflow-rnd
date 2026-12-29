# Verify changes

Choose the simplest checks that cover each acceptance criterion. Avoid duplicate checks unless they address a distinct risk.

| Change | Verification |
|---|---|
| Documentation | Accuracy, links and consistency |
| Source code | Automated tests, linting and regression checks |
| Isolated calculations and simple rules | Unit tests |
| Interacting mechanics and state transitions | [Gameplay simulations](simulate-gameplay.md) covering complete sequences |
| UI and canvas | Rendering tests and recommended live checks for user interactions |
| Document lifecycle and multiplayer | Simulated events and recommended live checks for persistence and synchronization |
| Compendium | Document structure, IDs and references |
| Migration | Data integrity and repeated execution |
| Configuration | Syntax, loading and compatibility |

## Rules

- Verify changes against acceptance criteria
- Use existing project tools when available
- Recommend [live QA](test-in-foundry.md) for runtime-dependent behavior. Run it only with explicit user approval
- Distinguish existing failures from new regressions
- Report simulated and live results separately. Identify failures, skipped or blocked checks and remaining coverage gaps
- Never claim verification that was not performed
