# Verify a data migration

## Preparation

- Identify affected documents and supported source versions
- Define the expected data transformations
- Prepare backups and disposable test data

## Verification

- Test representative old and current data
- Check that expected transformations occur
- Check that unrelated data is preserved
- Verify document IDs and references
- Test missing and unexpected values
- Verify that repeated execution does not corrupt data
- Check migrated documents in Foundry when live testing is approved

## Reporting

- Record tested versions and scenarios
- Report failures and potential data loss
- Identify untested cases and recovery options

Never test migrations against production data.
