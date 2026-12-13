---
title: Authorized writes and safe retries
created: 2026-12-13
updated: 2026-12-13
tags: [principles, permissions, persistence]
status: draft
---

# Authorized writes and safe retries

## Rule

Check the requester's permission at the write and let only the designated writer change the intended subject. Retrying the same operation must preserve completed effects while a new authorized action remains possible.

## Rationale

Several clients may receive one hook. After an interrupted action, a different GM may need to finish it without applying a charge twice.

## Scope

Applies to state changes the package controls. For repeatable or multi-step writes, define what identifies one operation across attempts and clients, what survives interruption and how recovery works. Use a persisted receipt or equivalent durable evidence when a retry can outlive the session.

## Checks

- Try a denied request and verify no mutation. For shared actions, trigger one action with two clients connected and verify one intended result. Where repetition is allowed, perform a new action and verify the second result.
- Where recovery is supported, interrupt after a partial success and retry the same operation, including after GM handover when relevant. Only unfinished work should run. Preserve the original subject and recorded facts, recheck authorization and reread any mutable state needed for the next step.
- For a write targeting one of two unlinked tokens sharing a base actor, verify that only the acting token's actor changes, including on resumption.

## References

[State and authority](../architecture/state-and-authority.md) · [Live checks](../how-to/run-live-foundry-checks/run-live-foundry-checks.md)
