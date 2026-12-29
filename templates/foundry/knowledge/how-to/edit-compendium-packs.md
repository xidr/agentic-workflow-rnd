# Edit compendium packs

## Preparation

- Identify the target pack and document type
- Determine whether source files or compiled packs are authoritative
- Check the project's existing pack tooling
- Ensure the original data can be restored

## Steps

1. Inspect the existing document structure.
2. Modify the authoritative source using the appropriate tools.
3. Preserve document IDs and existing references.
4. Rebuild the pack when required.
5. Review the resulting changes.

## Verification

- Check document structure and references
- Verify that unrelated documents remain unchanged
- Confirm the pack loads correctly when live testing is approved

## Rules

- Avoid direct database manipulation
- Never modify an active pack database outside Foundry
- Preserve compatibility with supported Foundry versions
