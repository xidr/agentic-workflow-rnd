# Set up the shared module handbook

Install one handbook at `Data/modules/knowledge-base/INDEX.md` for the modules on a server. It is a directory of documentation. Its entry point is `INDEX.md`. Each module keeps its own manifest, agent settings, project records and adoption decisions.

## Stage the handbook

Begin with [Prepare a fresh stage](../../../knowledge/how-to/assemble-a-foundry-template.md#prepare-a-fresh-stage). The handbook has its own index and takes its reusable pages from the generalized and module templates at the same revision.

```bash
(
  set -e
  stage_files shared-module . INDEX.md
  stage_files 'generalized/knowledge base' . gotchas.md templates \
    principles/languages.md principles/approved-deployment.md principles/regression-evidence.md \
    how-to/commit-and-test.md how-to/merge-a-task-branch.md \
    how-to/deploy-to-live.md how-to/run-live-foundry-checks
  stage_files 'module/knowledge base' . how-to/check-a-foundry-module.md
  stage_files 'module/knowledge base/topics/module' reference/module gotchas.md
)
```

Open the staged `INDEX.md`. Follow both gotchas links, the module smoke checklist through its live-check link, and a blank record template. The handbook root should contain the index, shared gotchas, procedures, references, reusable principles and blanks. Each module owns its bugs, decisions, features, topics, architecture and archive. Its authoring guide verifies its own vault, and its architecture procedures, project references and principle adoption records stay with that vault.

For a first installation, copy the verified stage to the new `knowledge-base/` directory directly under the server's Foundry modules directory. Record the published template commit for subsequent updates. For an existing handbook, compare the staged content and merge local additions using the [upgrade procedure](../../../knowledge/how-to/upgrade-a-project-knowledge-base.md).

## Link a module to the handbook

In an installed module with its index at `Data/modules/<module-id>/knowledge base/INDEX.md` or `Data/modules/<module-id>/knowledge/INDEX.md`, add this entry once. For a different index depth, adjust the relative path.

```markdown
[Shared Foundry module handbook](../../knowledge-base/INDEX.md)
```

Open the link from the installed module and from its task worktree. The relative link expects a sibling named `knowledge-base` next to the checkout. For an isolated worktree whose parent lacks that sibling, create a local alias once on that machine. Supply the actual paths:

```bash
handbook=/absolute/path/to/Data/modules/knowledge-base
checkout=/absolute/path/to/module-worktree
sibling="$(dirname "$checkout")/knowledge-base"
test -f "$handbook/INDEX.md" && { test "$sibling" -ef "$handbook" || ln -sT -- "$handbook" "$sibling"; }
```

An existing sibling pointing elsewhere needs a separate worktree parent or a different local layout. Verify that the link from the worktree opens the same handbook index and that the module's own gotchas and decisions are still reachable. When adopting the handbook in an existing module, compare overlapping pages by purpose, preserve local procedures and evidence, and point shared guidance to its handbook owner.
