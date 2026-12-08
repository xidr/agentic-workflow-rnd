# Set up the generalized package base

Use this base on its own for a Foundry package that needs the common agent instructions, Codex roles and starter knowledge records. Begin with [Prepare a fresh stage](../../../knowledge/how-to/assemble-a-foundry-template.md#prepare-a-fresh-stage).

```bash
stage_package
```

Open the staged `AGENTS.md` and follow the link to `knowledge base/INDEX.md`. The shared task index should lead to the Foundry gotchas and note templates. Run the check in the staged `knowledge base/how-to/write-notes.md` from the staging root.

For a new package, install the staged files, including `.codex/`, beside the package manifest. Fill in the project settings in `AGENTS.md`. For an existing package, add `/.worktree/` to its root `.gitignore` alongside its existing rules and use the [upgrade procedure](../../../knowledge/how-to/upgrade-a-project-knowledge-base.md).
