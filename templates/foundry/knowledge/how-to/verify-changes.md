# Verify changes

Choose verification methods appropriate to the change.

| Change | Verification |
|---|---|
| Documentation | Accuracy, links and consistency |
| Source code | Automated tests, linting and regression checks |
| UI | Rendering and user interactions |
| Gameplay | Expected behavior, permissions and edge cases |
| Compendium | Document structure, IDs and references |
| Migration | Data integrity and repeated execution |
| Configuration | Syntax, loading and compatibility |

## Rules

- Verify changes against acceptance criteria
- Use existing project tools when available
- Perform [live testing](test-in-foundry.md) only with user approval
- Distinguish existing failures from new regressions
- Report failed, skipped and blocked checks
- Never claim verification that was not performed
