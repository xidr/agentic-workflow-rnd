---
title: "State and authority"
created: 2026-12-07
updated: 2026-12-13
status: draft
tags: [architecture, template]
---

# State and authority

For each stateful workflow, identify the requesting role, the client allowed to act, and the state it can change. Include client-local state when it explains differences between what users see.

| Action and requester | Reader and permitted writer | Subject identity, storage and lifetime | Visibility to other roles | Retry, reload and evidence |
|---|---|---|---|---|

Examples to investigate include a system updating an actor document and a module drawing a per-user overlay. Establish whether the effect persists, whether permissions are checked at the write, and whether a second client can repeat the action. Trace how the writer resolves the original subject, including linked and unlinked tokens when relevant. For a retried operation, identify the receipt or other duplicate check, the result after a partial failure and the next reader. Record any missing protection as an observation. Link a proposed correction separately.

For repeatable writes, distinguish a retry from a new request. For restricted results, identify the enforcing reader and the agreed effect of changed permissions. Mark unsettled choices as open. Compare observed behavior with the applicable active rules on [authorized writes and safe retries](../principles/authorized-writes-and-safe-retries.md), [information visibility](../principles/information-visibility.md) and [saved data compatibility](../principles/saved-data-compatibility.md).

[Foundry integration](foundry-integration.md) · [Workflow diagrams](diagrams/03-workflows/_overview.md)

[Architecture task index](_overview.md#task-index)
