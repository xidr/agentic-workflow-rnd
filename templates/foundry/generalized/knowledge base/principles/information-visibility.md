---
title: Respect information visibility
created: 2026-12-13
updated: 2026-12-13
tags: [principles, permissions, privacy]
status: active
source: template
---

# Respect information visibility

## Rule

Keep restricted information within its authorized audience across storage, rendering, reloads and follow-up actions. Apply the agreed access policy before returning restricted fields to a reader.

## Rationale

A private roll can reappear in a custom card built from flags. Hiding the visible result alone can leave those fields available to an excluded viewer.

## Scope

Applies when the package handles information with a restricted audience. Identify which readers enforce the policy and how a later change in access affects saved results. Record the decision separately for historical content and new disclosures when they differ.

## Checks

- Compare the sender, a permitted recipient and an excluded viewer. Check fields available to each client as well as the rendered output and follow-up messages.
- Where access can change, revoke a recipient's access while the result is open in a test fixture. Immediately exercise a follow-up from the open view and check any newly returned fields. Reload the saved result and repeat. Compare both outcomes with the agreed policy and confirm a still-authorized viewer retains access.

## References

[State and authority](../architecture/state-and-authority.md) · [Design review](../how-to/architecture/review-architecture-design.md#check-it-worked) · [Live checks](../how-to/run-live-foundry-checks/run-live-foundry-checks.md)
