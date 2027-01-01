# Verify a module

Follow [Verify changes](../how-to/verify-changes.md).
Apply the checks relevant to the change.

## Package

- Validate `module.json`, declared files and dependencies
- Check supported Foundry and host system versions
- Verify localization keys across supported languages

## Integration

- Exercise functionality through its normal entry points
- Check relevant GM and player permissions
- Verify saved state after reloading
- Check behavior with optional dependencies disabled
- Verify host behavior and data preservation after module deactivation
- For content modules, inspect installed packs and representative entries

## Live QA

- Follow [Test in Foundry](../how-to/test-in-foundry.md)
- Record the host system, module build and enabled dependencies
- Restore the original test configuration
