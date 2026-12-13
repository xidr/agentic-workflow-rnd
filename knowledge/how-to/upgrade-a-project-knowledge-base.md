# Upgrade a project knowledge base

Use this procedure to apply a template revision or a Markdown snapshot to an existing project on the server.

1. **Identify the source and target.** For a Foundry template, [stage the selected destination](assemble-a-foundry-template.md) at one revision. Record the template revision and kind or the snapshot, the receiving project, its assigned checkout and branch, and the scope the user requested. Confirm the checkout root before editing.
2. **Read the target.** Start at its agent instructions and knowledge index. Locate its accepted principles, local decisions, and the notes that own the subjects being upgraded.
3. **Map the changes.** Match notes by purpose. For each affected source item, name its target path and the proposed action. The snapshot describes source material. The user’s request determines which changes to apply.
   For gotchas, read the existing entries even if their filename matches the template. Identify missing [inherited warnings](../decisions/2026-12-13-foundry-gotchas.md) when merging them into local notes. Preserve the distinction between those warnings and locally confirmed findings. For name-keyed pack translations, keep a route from each applicable package guide to the existing owner. Keep local examples, evidence links and decisions at their established paths. If a lesson is already covered, link to its owner. Register each resulting note once in the local index or package overview.
4. **Resolve conflicts.** Preserve project facts, accepted decisions, and local procedures. If the proposal replaces a standing rule or removes local material, show the conflict and obtain the user’s decision unless the request already settles it.
5. **Apply the agreed changes.** Update the target’s owning notes, adapt paths and terminology, and repair affected indexes and inbound links. Keep local folder names where they already serve the same purpose.
6. **Verify from the target’s entry point.** Follow each affected route from its agent instructions or knowledge index. Inspect the diff for unintended changes and run the target’s applicable documentation checks. For a module upgrade, repeat the checks in a fresh clone of the candidate revision with no sibling handbook. Verify the gotchas, smoke checklist and note templates resolve inside the clone.

Report the source and target, the changes applied, the local differences preserved, and any pending checks or decisions. Follow the receiving project’s delivery procedure.
