# Project principles

These principles guide people and agents maintaining this repository. Follow the [hard rules in AGENTS.md](../AGENTS.md#hard-rules) throughout the task. Each receiving project governs its own knowledge base.

## Accepted

### Identify the source, target and revision

**Rule** — Name the source you are reading, the destination you will change and the scope of the work. Pin the source revision where available. Identify any uncommitted inputs and date an unversioned capture.

**Rationale** — The same project can supply an example, receive an upgrade or serve as the source of a snapshot. A commit alone cannot identify local edits.

**Check** — Use the plan and diff to trace the material from its source version or working copy to the intended destination.

### Give each subject one authoritative home

**Rule** — Within each knowledge base, keep each rule, procedure, decision or fact in one place and link to it. Keep standing principles here, current requirements and steps in the relevant instructions, and the reasoning behind significant choices in [decision records](decisions/INDEX.md). When a decision changes, preserve the earlier reasoning and identify its replacement. If distribution requires copies, identify the owner and how to check for drift.

**Rationale** — Readers need to know where to make a correction and why a decision still applies. Separate projects can make different decisions about the same subject.

**Check** — Follow references to the owner. For required copies, compare the shared content and account for intentional differences, such as project-specific agent instructions.

### Design and verify templates for their installed environment

**Rule** — Use paths relative to the installed note or project root. Declare dependencies and identify where the receiving project supplies values such as its package ID and test world. Use its recorded settings when available.

**Rationale** — A path that works in this repository can break after installation. An existing installation can also retain obsolete files after a default changes.

**Check** — [Stage each affected installation](how-to/modify-a-template.md) in a fresh directory, including hidden files. Follow the installed instructions and confirm where to obtain each required value. When paths or defaults change, also test adoption on a copy of a populated project.

### Make snapshots independently restorable and verify their fidelity

**Rule** — Record the source, scope and exclusions. Preserve relative paths, empty directories and complete file contents, including frontmatter, code fences and line endings.

**Rationale** — A snapshot can restore successfully even if the capture omitted a file. Detecting omissions requires a comparison with the source.

**Check** — During [capture](how-to/render-a-knowledge-base-snapshot.md), restore from the snapshot alone into an empty directory. Compare the restored inventory and contents with the in-scope source and follow an internal link between restored notes.

### Preserve local decisions unless their replacement is authorized

**Rule** — Match notes by purpose. Retain the receiving project’s decisions, reasoning, procedures, examples and evidence. Ask the user about a replacement or removal when the request leaves it unresolved.

**Rationale** — A matching filename can hide a deliberate local choice. A newer template alone does not authorize replacing it.

**Check** — Compare the [upgrade diff](how-to/upgrade-a-project-knowledge-base.md) with the previous guidance. Trace each material change to the request or decision that authorized it.

### Isolate changes and control delivery

**Rule** — Prepare and verify changes in the assigned checkout. Follow the destination’s delivery procedure and identify the tested revision. Report pre-delivery checks separately from observations at the destination.

**Rationale** — The checkout used for testing and the version readers receive can differ.

**Check** — Verify the checkout root and branch before editing. Inspect the [delivery diff](how-to/merge-a-task-branch.md) for unintended files, including `PLAN.md`. After delivery, compare the revision at the destination with the tested one.

### Verify from the reader’s entry point

**Rule** — Exercise the reader’s actual task. For maintainer guidance, start at the [knowledge index](INDEX.md) or agent instructions. For templates, use the staged installation. For upgrades, follow the receiving project’s own navigation.

**Rationale** — A correct answer in a file is of little use if the reader cannot find it or follow the steps.

**Check** — In the [verification report](how-to/verify-a-knowledge-base-change.md), name the starting file, question or action, observed result and any remaining gap.

### Keep knowledge grounded in evidence

**Rule** — Distinguish verified behavior and accepted decisions from assumptions and proposals. Check material claims against the relevant source. Flag uncertainty when evidence is missing, outdated or contradictory.

**Rationale** — Readers can mistake a planned change for a feature they can use today.

**Check** — Trace a changed claim to a decision, source revision or reproducible observation. Confirm that the wording stays within what the evidence establishes.

### Prefer simplicity and avoid unnecessary complexity

**Rule** — Use the simplest structure that meets the need. Document only the workflows and roles each project supports. Before adding a note, role, tool or workflow step, identify the problem it solves and consider extending what exists.

**Rationale** — Each extra place to look or step to perform adds maintenance work and another opportunity for guidance to diverge.

**Check** — Explain what would be missing without the addition. Compare the listed workflows and roles with the project’s instructions and available tools. Before retiring a redundant element, check its callers and incoming links.

### Respect trust, permission and disclosure boundaries

**Rule** — Check what you may execute, change and share. Establish trust in code before running it, verify effective permissions and limit distributed material to the intended audience. Keep secrets and unrelated private or machine-specific details out of shared artifacts.

**Rationale** — A [role check](how-to/verify-a-knowledge-base-change.md#check-codex-roles) runs the maintainer’s checker and reads the candidate’s configuration. A snapshot can carry private details beyond the project that needs them.

**Check** — Before running a tool, identify whose code will run and what it can change. Before sharing, inspect the files and contents against the agreed scope and record any snapshot exclusions.
