# Deploy to live

## Prerequisites

- The user has explicitly approved deployment
- The intended version and destination are confirmed
- Required verification is complete
- A backup and recovery procedure are available

## Steps

1. Verify the source revision and deployment target.
2. Build the package if required.
3. Back up affected files and data.
4. Deploy using the project's established procedure.
5. Verify the deployed version and package availability.

## Recovery

If deployment fails:

- Stop further deployment operations
- Report the failure and its impact
- Propose recovery steps to the user

## Rules

- Preserve user data and local configuration
- Never deploy unrelated changes
- Obtain approval before restoring backups or rolling back
