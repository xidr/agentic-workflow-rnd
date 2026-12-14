# Foundry template audit

Can a maintainer start with a system or module manifest, find the right guidance, and produce evidence another person can check? Follow that task through six phases, beginning with the two package variants.

**Planning baseline** — Local `main` at `b6dff0bd5b0e8f0911cc9991066b92de5847602c`. The task branch is `codex/foundry-template-audit`. The sources are the committed [generalized base](templates/foundry/generalized/SETUP.md), [system](templates/foundry/system/SETUP.md) and [module](templates/foundry/module/SETUP.md) templates.

**Current scope** — Commit this plan only. The six phases below are future investigations. Their outputs are findings and recommendations for the user. Changes to guidance, tests or receiving projects, live Foundry checks and delivery require separate agreement. Keep this task plan out of any delivered tree.

## Evidence and reporting

The [maintainer workflow](CODEX_GENERAL.md) and [accepted principles](knowledge/principles.md) govern the audit. The installed instructions are what the reader will encounter. Use the [decision index](knowledge/decisions/INDEX.md) to check why a difference exists before proposing a correction.

- [ ] **A1** Confirm the assigned root, branch, revision and local inputs when the audit starts. Record any changes since the baseline. Use the same committed inputs for the three layouts. Repeat affected checks if the inputs change between phases.
- [ ] **A2** [Assemble fresh stages](knowledge/how-to/assemble-a-foundry-template.md#prepare-a-fresh-stage) with `stage_package`, `stage_package system` and `stage_package module` in separate temporary directories. Use Bash, Git and GNU tar as described in the recipe. Compare each inventory with the source, including hidden files, empty directory markers, absence of `SETUP.md` and the expected Package guide links. Flag collisions or leakage between variants.
- [ ] **A3** Inspect the trusted checks, then run `python3 tools/check-note-templates.py` from the matching repository checkout and the [embedded check](templates/foundry/generalized/knowledge%20base/how-to/write-notes.md#check-it-worked) from each stage root. Record results separately. The maintainer test copies files differently from the assembly recipe.
- [ ] **A4** Keep pristine stages for comparison. Prepare separate disposable copies with synthetic project settings, a local exception, a renamed topic, an older procedure and dated evidence. Save the starting inventories and contents for comparison. Use the [upgrade procedure](knowledge/how-to/upgrade-a-project-knowledge-base.md) to assess preservation by purpose. Confine all examples and deliberate failures to scratch copies.

**Completion for each phase** — Report the findings before moving on. Account for each case as checked, blocked with a reason or inapplicable with a reason. Keep unresolved choices visible in the next phase. Include the revision, layout, reader question, starting file, route, expected result and observation. Cite the owning path and heading or line. Distinguish observed defects, unclear wording, possible additions, intentional differences and missing evidence. For wording issues, quote the ambiguous phrase and show how two readers could act differently. Label walkthroughs and synthetic results explicitly. A documentation check cannot verify a running world.

Rank findings by consequence. Lead with risks to data, permissions or evidence, then blocked tasks and misleading instructions, then editorial changes. For each proposal show the smallest useful change, example wording where helpful, affected callers, adoption risk and a check that would demonstrate improvement. Record the case for leaving the text alone. A phase can conclude with no change.

## 1. System and module templates

- [ ] **Phase 1** — Produce a side-by-side assessment of setup, first use and smoke checks, including where each result would be recorded.
  - [ ] **1.1** Compare both setup pages with the generalized steps. Identify which facts come from the manifest, operator or build. Check where to record the package ID, supported versions, host, dependencies, approved test world, roles, commands and delegation limits. Trace a missing value to a safe stopping point.
  - [ ] **1.2** From installed `AGENTS.md` follow `knowledge base/INDEX.md` → Package guide → package overview. Visit the package map, relevant architecture note, package and shared warnings, smoke checklist, live results table and feature or bug record. Check that the base alone remains usable without either overlay.
  - [ ] **1.3** Compare [system](templates/foundry/system/knowledge%20base/how-to/check-a-foundry-system.md) and [module](templates/foundry/module/knowledge%20base/how-to/check-a-foundry-module.md) checklists with the [procedure guide](templates/foundry/generalized/knowledge%20base/how-to/write-notes.md#write-a-procedure). Compare the four headings and their order. Check title, tags, source, draft status, verification wording, prerequisites, steps, observable outcomes and recovery. The [earlier layout decision](knowledge/decisions/2026-12-13-foundry-how-tos.md) covered generalized guides. Assess whether aligning each checklist would help readers.
  - [ ] **1.4** Walk through every case below on paper. Check when the reader reaches the detailed procedure and whether a short link would resolve a gap. Record what the reader could miss by following only the documented route.
  - [ ] **1.5** Repeat the routes with local names, examples and evidence on the populated copies. Commit the synthetic module candidate in a temporary local repository and check a fresh local clone without a sibling handbook. Report shared findings once and explain intentional differences.

| Case | What the instructions should let a reader determine |
|---|---|
| System sheet and rule variant | Which role acts, which field or rule is expected to change, and what to inspect after reopening the same document. |
| System migration on world launch | Where to find [migration checks](templates/foundry/generalized/knowledge%20base/how-to/verify-a-data-migration.md) before the trigger, preserve an untouched baseline and compare stored and displayed meaning. |
| Runtime module | How to confirm the enabled build and host, exercise a control, check a promised optional dependency fallback and restore settings after interruption. |
| Pack-only module | How to identify a declared pack and named entry, distinguish new content from an existing saved reference and reach [pack checks](templates/foundry/generalized/knowledge%20base/how-to/build-and-verify-compendium-packs.md) without assuming a script. |
| Module with scripts and packs | Which checks apply when one contribution changes, and how to cover both when a control consumes a changed entry. |
| Missing fixture or conflicting result | Where to record a pending check and reason, a failed expectation or console error, and any earlier successful observations for that build. |

## 2. Topics

- [ ] **Phase 2** — Map reader questions to the notes that own the answers and identify missing topics.
  - [ ] **2.1** Inventory `topics/` in each layout. The base starts with a placeholder, and the variants supply overviews and warnings. Compare the overviews with the [topic template](templates/foundry/generalized/knowledge%20base/templates/topic.md) while allowing for their role as indexes.
  - [ ] **2.2** Ask where a sheet action begins, who owns a hook, which setting persists, how a pack entry is identified and which translation fallback applies. Trace each question to its first useful answer, evidence or explicit project prompt.
  - [ ] **2.3** Separate orientation from contracts, procedures, reference facts and warnings. For each gap compare better link text, an example, an amended owner and a new topic. Recommend a new page only for a recurring unanswered question. Name its audience, scope, source and incoming link.

## 3. Principles

- [ ] **Phase 3** — Account for each of the [nine inherited defaults](templates/foundry/generalized/knowledge%20base/principles/_overview.md#inherited-defaults) and its limits.
  - [ ] **3.1** For each rule map its trigger, excluded case, responsible party, observable check and workflow caller. Compare the catalog, note, project settings and hard rules for ambiguous language or conflicting obligations.
  - [ ] **3.2** Test the wording against a pack-only module with saved references, a published API, a GM-mediated write with permission revoked before confirmation, a retry, a restricted result and a refactor with multiple callers. Identify which checks still apply outside a principle’s scope.
  - [ ] **3.3** Contrast [fresh defaults](knowledge/decisions/2026-12-13-foundry-default-principles.md) with a local draft, an approved exception and a retired rule. Inspect origin, approval, replacement coverage and comparison hashes. Probe a draft successor and an advisory warning. Compare both catalog and text to the prior copy so replacing both cannot hide lost local decisions.

## 4. Agent roles and workflows

- [ ] **Phase 4** — Identify who acts, who decides, where work pauses and how it resumes for each handoff.
  - [ ] **4.1** Follow [installed assignments](templates/foundry/generalized/AGENTS.md#available-workflows) through Codex instructions, planner and architect guides, launcher and six profiles. Trace an inquiry, a fix under an existing contract, a disputed design and a standalone architecture review.
  - [ ] **4.2** Walk through the user-carried handoff in both directions. Compare pre-implementation design review with review of a committed batch. Check checkout ownership, protected notes, independent tier selection, corrections, Git writes and separate delivery permissions.
  - [ ] **4.3** Simulate no delegation grant, a matching standing grant, a narrower task grant and withdrawal during a paused task. Trace the base setting and stricter local limits. Flag missing safeguards and repeated approvals for the same unchanged scope.
  - [ ] **4.4** Run the [offline role checks](knowledge/how-to/verify-a-knowledge-base-change.md#check-codex-roles) against trusted fresh stages and a populated candidate with `--upgrade`. Compare actual arguments and sandbox settings to the instructions. Keep these simulations offline and record what the checker cannot establish.

## 5. Note templates

- [ ] **Phase 5** — Show what a reader can reconstruct from each of the [seven note types](templates/foundry/generalized/knowledge%20base/INDEX.md#note-templates) after the task ends.
  - [ ] **5.1** Create synthetic examples in disposable copies. Check destination, edit permission, prompts, status, source, dates, evidence and registration against the [authoring rules](templates/foundry/generalized/knowledge%20base/how-to/write-notes.md#rules). Flag fields that invite invented facts or repeat another record.
  - [ ] **5.2** Carry a feature with mixed role outcomes through acceptance and implementation. Take a bug from first report through a failed attempt and verified fix. Try an unavailable check before closure. Move the resolved report to `bugs/fixed/` and verify links both ways. Confirm evidence remains accessible without a task plan.
  - [ ] **5.3** Try a partially replaced decision, a proposed principle, a procedure awaiting its first check, a versioned reference and a topic at each supported depth. Check which claims the examples support and which remain uncertain.
  - [ ] **5.4** Repeat the structural checks alongside populated records. Compare [starter defaults and project evidence](knowledge/decisions/2026-12-13-foundry-note-templates.md) for unintended status changes, invented dates, lost exceptions or rejected historical formats.

## 6. Navigation and final recommendations

- [ ] **Phase 6** — Deliver a route inventory for all three layouts and one prioritized set of recommendations.
  - [ ] **6.1** Inventory Markdown links and headings across each stage, excluding illustrative code. From each installed `AGENTS.md` and index, trace the earlier scenarios through overviews, procedures and records. Check relative paths, encoded spaces, case, heading fragments and links that escape the installation. Distinguish unreachable guidance from records intentionally found by search.
  - [ ] **6.2** In a disposable repository copy, run the [maintainer tests](tools/check-note-templates.py) against both overlay sources. For each variant compare a clean control with three separate changes to its smoke checklist. Delete the file, empty it or change only the results link to a nonexistent heading. Repeat each case in an installed copy with the embedded checker and a manual walkthrough. Record which failures each check catches.

    **Earlier observation at `b6dff0b`** — In disposable system and module installations assembled from that commit, the Python check from `knowledge base/how-to/write-notes.md` exited with status 0 in all six runs. For each variant the three inputs were the original checklist, the same file with `#check-it-worked` changed to `#absent`, and an empty checklist file. File deletion and the maintainer tests remain untested in this comparison.

  - [ ] **6.3** Recheck affected routes in the populated copies. Separate regressions worth automating in template sources from local conventions and judgments that require a reader. Include the cost of false positives for older installations.
  - [ ] **6.4** Consolidate duplicate findings under one owner. Report coverage, remaining gaps, decisions needed and suggested order for any future edits. Separate independent fixes from changes that must land together. For each proposed batch name the target files, verification cases and upgrade implications.

## After the audit

The user decides which proposals to pursue. Any agreed changes follow [Modify a template](knowledge/how-to/modify-a-template.md) and the [General workflow](CODEX_GENERAL.md#plan-and-implement-a-change). Each implementation batch needs its own steps, verification, commit, independent review and resolution of findings. The phase checkboxes above track investigations only. [Delivery](knowledge/how-to/merge-a-task-branch.md) remains separate.
