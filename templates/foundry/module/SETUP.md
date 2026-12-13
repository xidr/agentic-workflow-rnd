# Set up one Foundry module

Choose this template for a project with `module.json`, including a module that ships only compendium packs. Begin with [Prepare a fresh stage](../../../knowledge/how-to/assemble-a-foundry-template.md#prepare-a-fresh-stage).

```bash
stage_package module
```

Follow the staged `AGENTS.md` to the knowledge index, then the **Package guide** link to the module overview, module gotchas and smoke checklist. Follow the checklist to the shared live-check procedure. For a content-only module, take the packaged-content route using a pack declared in the manifest and a named entry in that pack. Follow the installed `AGENTS.md` to [review project principles](../generalized/SETUP.md#review-project-principles). Run the check in `knowledge base/how-to/write-notes.md` from the staging root.

For a new project, install the verified stage beside `module.json` and commit the knowledge base in the module repository. Record its host system and test world in the project settings. For an existing module, use the [shared upgrade steps](../generalized/SETUP.md#upgrade-an-existing-package) and [project upgrade procedure](../../../knowledge/how-to/upgrade-a-project-knowledge-base.md). Use a pinned generalized and module template revision for each upgrade, and verify the resulting knowledge base from a fresh clone.
