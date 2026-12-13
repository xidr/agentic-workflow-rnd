# Set up the generalized package base

Use this base on its own for a Foundry package that needs the common agent instructions, Codex roles and starter knowledge records. Begin with [Prepare a fresh stage](../../../knowledge/how-to/assemble-a-foundry-template.md#prepare-a-fresh-stage).

```bash
stage_package
```

Open the staged `AGENTS.md` and follow the link to `knowledge base/INDEX.md`. The shared task index should lead to the Foundry gotchas and note templates. Run the check in the staged `knowledge base/how-to/write-notes.md` from the staging root.

For CLI sessions, check that Python 3.11 or later and Codex CLI are available. Run `python3 .codex/run-role.py --help` in the stage and compare the architect and three tiers each of builder and reviewer with the installed `CODEX.md`. When adopting the main chat defaults in an existing project, compare `model_auto_compact_token_limit` in both `.codex/config.toml` and `.codex/roles/architect.config.toml` with the staged files. Preserve intentional local overrides.

For a new package, install the staged files, including `.codex/`, beside the package manifest. Fill in the project settings in `AGENTS.md`. For an existing package, add `/.worktree/` to its root `.gitignore` alongside its existing rules and use the [upgrade procedure](../../../knowledge/how-to/upgrade-a-project-knowledge-base.md). When adopting tiered review, migrate existing briefs and launcher commands to the appropriate tier and retire both untiered reviewer files in `.codex/agents/` and `.codex/roles/`. Copying files alone leaves the old role available.
