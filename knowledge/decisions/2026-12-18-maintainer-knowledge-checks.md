---
title: "Check maintainer navigation and decision history"
date: 2026-12-18
status: accepted
---

# Check maintainer navigation and decision history

## Context

The [installed checks](../how-to/verify-a-knowledge-base-change.md#check-foundry-note-templates) cover three package layouts. Maintainer guidance has its own entry points and decision history. A pair of valid links can leave both notes unreachable. An unstaged fix can also hide a broken commit.

## Decision

On 2026-12-18 the user authorized B5 of the maintainer plan at `8fb6d0a`. Share the Markdown parser and [check maintainer routes](../how-to/verify-a-knowledge-base-change.md#check-maintainer-knowledge) against staged and committed Git objects. Check destinations inside templates without using them as navigation back into this repository. Require direct decision registration and structural evidence of a replacement. Leave the meaning of each change and its approval to [human review](../how-to/write-knowledge-notes.md#record-a-maintainer-decision).

## Alternatives considered

Scanning the filesystem would mix the chosen revision with local repairs and other tasks. Requiring a single successor field would misrepresent [partial changes with several successors](2026-12-13-main-chat-compaction.md#decision). Inferring replacement from every link would mistake background sources for new requirements.

## Consequences

The check can run on a prior commit without installing its tools. The shared syntax needs regression checks in both contexts. A fresh reader still has to find the answer and verify the procedure. A successful link check cannot prove the scope of a decision.

## Related knowledge

[Reader entry points](../principles.md#verify-from-the-readers-entry-point) · [Evidence](../principles.md#keep-knowledge-grounded-in-evidence) · [Maintainer and installed guidance](2026-12-07-separate-maintainer-guidance.md)

[Maintainer decisions](INDEX.md) · [How to record a decision](../how-to/write-knowledge-notes.md#record-a-maintainer-decision)
