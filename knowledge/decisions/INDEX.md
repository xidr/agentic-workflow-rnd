# Maintainer decisions

Open a record to check its status, reasoning and any accepted successors. Dates reconstructed from Git show when a choice was adopted. The original approval dates for those choices are unknown.

| Question | Decision |
|---|---|
| When must a maintainer plan be committed? | [Save substantial plans before implementation](2026-12-18-maintainer-plans.md) |
| What can a link check establish about a decision? | [Check maintainer navigation and decision history](2026-12-18-maintainer-knowledge-checks.md) |
| How do we check six maintainer roles across worktrees? | [Check maintainer assignments against approved controls](2026-12-18-maintainer-assignments.md) |
| How do we protect existing work during setup, delivery and release? | [Verify worktree identity before each operation](2026-12-18-maintainer-worktrees.md) |
| What proves the published assembly matches the tested package? | [Verify the package assembled from a commit](2026-12-18-committed-assembly.md) |
| Which instructions govern a review of the instructions themselves? | [Review changes with trusted maintainer controls](2026-12-18-trusted-maintainer-reviews.md) |
| Why are there two sets of agent instructions and knowledge indexes? | [Separate maintainer guidance from distributed templates](2026-12-07-separate-maintainer-guidance.md) |
| Why do new worktrees default to the main checkout? | [Keep new task worktrees under the main checkout](2026-12-07-project-local-worktrees.md) |
| When can a new worktree live elsewhere? | [Honor required worktree locations and assignment procedures](2026-12-12-worktree-requirements.md) |
| How can I browse external worktrees in the project IDE? | [Link external worktrees from the main checkout](2026-12-15-worktree-symlinks.md) |
| When must a Foundry coordinator check checkout locations and exclusions? | [Check Foundry worktree locations before setup](2026-12-17-foundry-checkout-safety.md) |
| Why might a routine edit need a difficult review? | [Choose builder and reviewer tiers independently](2026-12-11-independent-builder-and-reviewer-tiers.md) |
| Why does `AGENTS.md` lead to `CODEX.md` and a separate workflow file? | [Separate repository rules, tool instructions and workflows](2026-12-12-agent-and-workflow-instructions.md) |
| Who handles design questions here and why does Foundry still have an architect? | [Keep design decisions with the maintainer planner](2026-12-13-maintainer-planner.md) |
| Which defaults were adopted for persistent Foundry work? | [Four accepted defaults](2026-12-16-persistent-foundry-workflows.md#choices-for-adoption) · [Implementation rationale](2026-12-16-persistent-foundry-workflows.md#consequences) |
| What does a fresh coordinator need to resume a Foundry assignment? | [Six accepted choices](2026-12-16-foundry-execution-state.md#accepted-choices) · [Working record](2026-12-16-foundry-execution-state.md#what-the-coordinator-records) |
| Which interruptions could a Foundry assignment survive? | [Execution levels](2026-12-16-foundry-execution-state.md#establish-the-supported-level) · [Restart and recovery trials](2026-12-16-foundry-workflow-adoption.md#prove-recovery-and-autonomy) |
| When should a Foundry coordinator reread instructions and recover the assignment? | [Six accepted choices](2026-12-16-foundry-context-refresh.md#accepted-choices) · [Refresh design](2026-12-16-foundry-context-refresh.md#proposed-hard-rule) |
| When can a Planner commission an Architect directly? | [Supervised assignments and client capabilities](2026-12-17-planner-architect-coordination.md) |
| How does either Foundry coordinator resolve a design question during a build? | [Coordination and delegation](2026-12-16-foundry-coordination.md) |
| When can a Foundry initiative advance or retire a task plan? | [Roadmap and plan lifecycle](2026-12-16-foundry-roadmaps-and-plans.md) |
| When can a Foundry coordinator install a pilot or confirm delivery? | [Verification and delivery procedure](2026-12-16-foundry-verification-and-delivery.md) |
| How can two checks of one build cover different configurations? | [Tie each live result to the setup that produced it](2026-12-17-foundry-test-configurations.md) |
| When may offline work continue after reproducing a live defect? | [Keep reproduction separate from a passing live check](2026-12-17-foundry-bug-reproduction.md) |
| Does a caller change require building a pack? | [Select pack production and consumer checks independently](2026-12-17-foundry-pack-verification.md) |
| How could a project adopt persistent Foundry workflows and verify recovery? | [Template adoption and deferred trials](2026-12-16-foundry-workflow-adoption.md) |
| How do Foundry planners and architects delegate work? | [Native Codex subagents](2026-12-14-foundry-native-agents.md) replace the [Foundry CLI](2026-12-12-foundry-cli-workflows.md). |
| Who can request an original Foundry design proposal? | [Original designer restriction](2026-12-15-foundry-architecture-designer.md) · [Accepted change for both coordinators](2026-12-16-persistent-foundry-workflows.md#choices-for-adoption) |
| When does a Foundry question require a handoff? | [Original chat procedure](2026-12-13-architect-chat.md) · [Accepted change for in-scope decisions](2026-12-16-persistent-foundry-workflows.md#choices-for-adoption) |
| How can a Foundry architect review a design before a feature plan exists? | [Review Foundry architecture before implementation](2026-12-12-foundry-architecture.md) |
| Which Foundry principles apply after setup or upgrade? | Use [active defaults](2026-12-13-foundry-default-principles.md) on fresh installs and preserve [local adoption](2026-12-13-foundry-principles.md) on upgrades. |
| How should new Foundry notes record adoption and verification? | [Separate starter defaults from project evidence](2026-12-13-foundry-note-templates.md) |
| Why does the installed note check flag symlinks and outside references? | [Keep the installed note check inside its package](2026-12-17-foundry-package-boundary.md) |
| What if a bug report has no recognized state? | [Flag unresolved bug states without changing project history](2026-12-17-foundry-bug-status.md) |
| How does a note become reachable from the index? | [Trace note registration from the live index](2026-12-17-foundry-note-registration.md) |
| How should shared Foundry procedures change without breaking installed guidance? | [Keep procedures stable and distinguish project checks](2026-12-13-foundry-how-tos.md) |
| How do inherited Foundry warnings relate to local evidence? | [Keep gotchas advisory](2026-12-13-foundry-gotchas.md) |
| How do maintainers delegate work? | [Native Codex subagents](2026-12-14-maintainer-native-agents.md) replace the [maintainer CLI](2026-12-13-maintainer-cli-roles.md). |
| What happened to the earlier sharing approvals? | [Native delegation](2026-12-14-foundry-native-agents.md) retired the [standing](2026-12-13-standing-delegation.md) and [task-only](2026-12-12-delegation-approval.md) CLI procedures. |
| Where does the main chat compaction setting come from? | [Keep the main chat threshold](2026-12-13-main-chat-compaction.md) |
| How should we compare native and CLI delegation and test compaction thresholds? | [Proposed investigation for persistent Foundry work](2026-12-16-delegation-investigation.md) |
| Which delegation can we supervise through an interruption? | [Proposed findings and limits](2026-12-16-delegation-findings.md) |
| How far should a Foundry coordinator proceed after an interruption? | [Proposed Persistent mode design and roadmap](2026-12-16-persistent-mode-design.md) |
| How can a Foundry builder learn of a withdrawal before the next write? | [Proposed builder supervision decision](2026-12-16-builder-supervision.md) |

[Knowledge index](../INDEX.md) · [Record a decision](../how-to/write-knowledge-notes.md#record-a-maintainer-decision) · [Decision template](../templates/decision.md)
