---
title: Review architecture documentation
created: 2026-12-07
updated: 2026-12-16
tags: [procedure, architecture, review, documentation]
status: draft
source: Foundry generalized template, architecture task index and architect workflow at the installed revision
---

# Review architecture documentation

## When to use

Use this procedure to assess whether existing architecture notes are accurate, sufficiently complete for their stated scope, and usable by their intended reader. The deliverable is a set of findings with evidence, or a clean result bounded by what was reviewed.

## Steps

1. **Identify the review subject.** Pin the documentation revision and any included working changes. The coordinator applies [review safeguards](../../../CODEX.md#review-safeguards). For substantial changes, use a fresh independent reader on the [committed record](../coordinate-an-assignment.md#verify-the-committed-record). Give the reader the question and [project index](../../INDEX.md) first. Capture the route and answer before showing any diff.

2. **Test navigation from the reader’s starting point.** Find the [architecture overview](../../architecture/_overview.md) from the index. Identify the intended audience, scope, level and status. Follow the links to the relevant workflow or subject trace, owner and evidence. Render any diagrams [at reading width](author-architecture-notes.md#write-a-diagram-page). Compare the same action across levels. Follow the return links. Check that actors, directions, stored values and branch outcomes agree even when a level is skipped. Note where answering the question required knowledge the documentation never supplied.

3. **Verify the substantive claims.** For shipped behavior, trace the named callers at the stated revision. For each shipped Level 4 diagram, follow the named symbols or manifest fields through each material branch. Check that the actual return, write or cleanup matches the guarantee and that the cited evidence exercises it. Check ownership, call direction, state changes, and authority.

   For approved targets, compare the notes with the [decision and its authority](../write-notes.md#decision-records), the exact reviewed guarantee and each caller’s obligations and checks. Identify pending behavior. Check that proposals are labeled. Route questions about their merits to [design review](review-architecture-design.md).

4. **Check the claimed coverage.** Compare the overview, [workflow inventory](../../architecture/diagrams/03-workflows/_overview.md#workflow-inventory), diagrams and subject notes. Check trace coverage, reader navigation and runtime evidence separately. Look for missing entry points, contradictory ownership, intentional differences presented as universal behavior, and planned work presented as shipped. Follow test and live-evidence links far enough to establish what they actually demonstrate.

5. **Classify each finding.** A documentation defect means the reader is misled or cannot find a needed answer. A design concern means the notes accurately describe behavior whose design may need attention. An evidence gap means the available material cannot establish a claim. Report each according to what the evidence supports.

### Finding format

| Field | What to record |
|---|---|
| Location | Note, heading, diagram node, or link |
| Claim or reader question | What the note says or what the reader needs to find |
| Evidence | Source revision, symbol, decision, test, or observed navigation result |
| Consequence | What the reader would misunderstand or be unable to do |
| Correction or next question | The smallest documentation correction, or the design decision or verification still needed |

For example, a module diagram might show that reopening a preview reads a saved value. If the handler reads the current document on each open, identify the incorrect edge and cite the handler. If the diagram matches the handler and users want a historical preview, record that as a design question.

## Check it worked

TODO: unverified in this project. Record the checked revision, outcome and remaining gaps.

Each finding can be reproduced from its location and evidence. The report states which notes, revisions, and reader routes were checked and which remain unverified. Report navigation separately from [batch review](../coordinate-an-assignment.md#run-a-batch), even if the same reader performs both. After a correction, repeat the affected checks and obtain fresh independent review.

## If it goes wrong

If the cited revision is missing, report which claims you could not check. If two views disagree, trace the same caller in both and show where they diverge. Return unresolved design choices and missing evidence to the coordinator. A working-tree link or untracked page cannot establish a committed route.
