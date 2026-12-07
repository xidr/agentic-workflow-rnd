---
title: Reuse existing owners
created: 2026-12-03
updated: 2026-12-03
tags: [principles, architecture]
status: active
source: architecture checkpoint and feature workflow contracts agreed on 2026-12-02
---

# Reuse existing owners

Use the existing owner when its contract fits. Trace the normal entry points and share the rule or prepared fact when callers must agree. Keep caller-specific policy with the workflow that owns it. The launcher preview and attack builder both ask `preparedLauncher` for the effective profile. The attack workflow still validates the live loaded round before spending it. [Architecture checkpoint](../decisions/2026-12-02-architecture-checkpoint.md), [launcher penetration pilot](../architecture/component-boundaries.md#launcher-penetration-pilot)

Compare write families before extracting shared operations. Compare the requester, authority, original subjects, audience, retry key, persisted receipts and recovery. Share write machinery once a second family shows the same semantics. [Feature workflow contracts](../decisions/2026-12-02-feature-workflow-contracts.md), [state and authority](../architecture/state-and-authority.md#authority-and-retries)

## Check

Name the existing owner and relevant callers. If a change extracts shared behavior, show which callers require the same result and how their distinct behavior is preserved.
