# Set up one Foundry module

Choose this template for a project with `module.json`, including a module that ships only compendium packs. Begin with [Prepare a fresh stage](../../../knowledge/how-to/assemble-a-foundry-template.md#prepare-a-fresh-stage).

```bash
stage_package module
```

Follow the staged `AGENTS.md` to the knowledge index, then the **Package guide** link to the module overview, module gotchas and smoke checklist. Follow the checklist to the shared live-check procedure. For a content-only module, take the packaged-content route using a pack declared in the manifest and a named entry in that pack. Run the check in `knowledge base/how-to/write-notes.md` from the staging root.

Install the verified stage beside `module.json` for a new project. Record its host system and test world in the project settings. For an existing module, use the [upgrade procedure](../../../knowledge/how-to/upgrade-a-project-knowledge-base.md). The module works standalone. On a server with a common handbook, follow [Link a module to the handbook](../shared-module/SETUP.md#link-a-module-to-the-handbook).
