# Verify changes

Choose the simplest checks that cover each acceptance criterion.
Avoid duplicate checks unless they address a distinct risk.

## Verification methods

| Change | Verification |
|---|---|
| Documentation | Accuracy, links and consistency |
| Source code | Automated tests, linting and regression checks |
| Isolated calculations and simple rules | Unit tests |
| Interacting mechanics and state transitions | [Gameplay simulations](simulate-gameplay.md) |
| UI and canvas | Rendering tests and recommended live interaction checks |
| Document lifecycle and multiplayer | Simulated events and recommended live persistence and synchronization checks |
| Compendium | Document structure, IDs and references |
| Migration | Data integrity and repeated execution |
| Configuration | Syntax, loading and compatibility |

## Execution

- Use existing project tools when available
- Run the final test suite after all changes are integrated
- Verify each affected repository independently
- Review cross-repository changes together
- Test relevant package combinations and standalone behavior

## Live QA

- Recommend [live QA](test-in-foundry.md) when it adds coverage
- Explain what it would verify and obtain explicit approval
- Ask once per task unless the scope changes significantly
- For server-side changes, agree when the intended revision
  will be available in a disposable test world
- Perform approved checks before merging whenever possible
- Report unsupported checks as blocked

## Reporting

- Verify results against acceptance criteria
- Distinguish existing failures from new regressions
- Report simulated and live results separately
- Identify failed, skipped or blocked checks and remaining coverage gaps
- Never claim verification that was not performed
