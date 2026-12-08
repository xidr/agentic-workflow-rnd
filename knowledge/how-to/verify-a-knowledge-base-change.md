# Verify a knowledge-base change

Start with the intended result, the checkout or source revision under test, and the files that changed. Choose each applicable row below. A change to a template’s Codex roles, for example, needs both the installation and role checks.

| Change | Check | Passing result |
|---|---|---|
| Maintainer note or index | Start at the maintainer’s entry point and follow the affected links, including heading fragments. For a move, search for the old path. | The reader can reach the answer or complete the procedure. |
| Distributed template | [Stage the selected template](assemble-a-foundry-template.md) in a fresh directory, including hidden files. Follow the changed route from the package’s `AGENTS.md` or the shared handbook’s `INDEX.md`. | Links and commands resolve from the receiving project’s layout. [Modify a template](modify-a-template.md) |
| Codex configuration or role | Parse the changed TOML with a TOML parser, such as Python’s `tomllib`. Inspect the effective role instructions, settings, and paths in the checkout that uses them. | Each changed role resolves its instructions and points to files present in that checkout. |
| Snapshot | Restore the recorded files and empty directories into a fresh scratch directory. Compare the restored inventory and file contents with the named source. | Paths and contents match the stated scope, and a link between two captured notes still works. [Render a snapshot](render-a-knowledge-base-snapshot.md) |
| Upgrade to an existing project | Inspect the target diff, follow the changed route from its own entry point, and check affected local rules and decisions against the pre-upgrade revision. | The requested change is reachable and every material change to local guidance is accounted for. [Upgrade a project](upgrade-a-project-knowledge-base.md) |

Report the revision or working copy, the check performed, the result, and any gap. If the branch changes before delivery, repeat checks whose inputs changed. When reusing a result, identify the revision it covered.
