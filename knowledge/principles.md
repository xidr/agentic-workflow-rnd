# Project principles

These principles apply to the people and agents maintaining this repository. A receiving project keeps its own rules in its own knowledge base.

## Accepted

The [hard rules in AGENTS.md](../AGENTS.md#hard-rules) govern current work. Before editing, state the target, intended change, and verification. Resolve uncertainties with the user when different answers would change the work. Verify the assigned checkout and branch, keep temporary plans out of delivery, and report the result and any remaining checks concisely.

## Proposed

The seven principles below are candidates for adoption. Move a principle into the accepted section when the user adopts it.

### Explicit source and target

A template edit, snapshot, and upgrade can involve the same project in different roles. Name the source being read and the destination being changed. Pin a Git revision where available. If a snapshot includes uncommitted edits, identify that working copy as the source.

**Check.** From the plan and the diff, a reviewer can identify which project supplied the material, which checkout received the edits, and which version was used.

### One owner per subject

Give each rule, procedure, or project fact one authoritative home within its knowledge base. An index helps readers find it. Related notes explain how it applies and link back to its owner. The maintainer knowledge base and a receiving project may each own a different rule on the same subject.

**Check.** Follow the entries that mention a rule. They should lead to one place where changing its wording updates the guidance for all readers of that knowledge base.

### Portable templates

Write distributed files for their installed layout. Use paths relative to the installed note or project root as appropriate, and identify values the receiving project supplies, such as its package ID and test-world name. Look up server-specific values in the receiving project when available.

**Check.** Copy the full template, including hidden directories, into an empty directory. Follow the affected instructions from its installed agent entry point and confirm that every required project-specific value has an identifiable source.

### Faithful snapshots

A snapshot captures a stated source and scope at a point in time. Preserve relative paths, complete note bodies, frontmatter, code fences, and empty directory locations. Record exclusions and the source revision or capture date so a reader can tell what the snapshot covers.

**Check.** Restore the snapshot into a scratch directory. Compare the included paths and note contents with the captured source and follow an internal link between restored notes.

### Local decisions survive upgrades

An existing project may already cover a template subject under another filename or have deliberately chosen a different workflow. Match notes by purpose, retain the project’s decisions and their reasoning, and bring any proposed replacement or removal to the user if the request leaves it unresolved.

**Check.** Review the target diff against its previous rules and decisions. For each material change to local guidance, identify the request or decision that authorized it.

### Isolated changes and controlled delivery

Prepare and verify a change in the checkout assigned to it. When upgrading another project, identify the revision that project will receive and follow its delivery procedure. Distinguish checks run in the task checkout from observations made after delivery.

**Check.** Verify the checkout and branch before editing, inspect the delivery diff for unintended files including `PLAN.md`, and report which revision each result covers.

### Verify from the reader’s entry point

Choose a check that exercises the reader’s actual task. For a maintainer change, start at this repository’s agent instructions or knowledge index. For a template change, use the installed copy. For an upgrade, start at the target project’s entry point and follow its own navigation.

**Check.** Record the starting file, the question or action tested, the result reached, and any step that still needs verification.
