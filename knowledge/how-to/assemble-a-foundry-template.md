# Assemble a Foundry knowledge-base template

Choose `system` for a project with `system.json`, or `module` for a project with `module.json`, including a module that ships only compendium packs. The generalized base also works on its own.

## Assemble a fresh copy

From the template repository, select a committed revision and the package kind. For example, to assemble the system variant from the current commit:

```bash
revision=$(git rev-parse --verify HEAD)
variant=system
```

For a module, set `variant=module`. To use the base alone, set `variant=generalized`. Run the following in the same Bash session. It creates a fresh staging directory and prints its path on success. Both layers come from the selected commit, including hidden files.

```bash
(
  set -euo pipefail
  case "$variant" in
    generalized|system|module) ;;
    *) echo "Choose generalized, system or module" >&2; exit 1 ;;
  esac

  stage=$(mktemp -d)
  git archive "${revision}:templates/foundry/generalized" | tar -xf - -C "$stage"

  if [[ "$variant" != generalized ]]; then
    git archive "${revision}:templates/foundry/${variant}" |
      tar --keep-old-files -xf - -C "$stage"
    printf '\n## Package guide\n\n[Set up and check this %s](topics/%s/_overview.md)\n' \
      "$variant" "$variant" >> "$stage/knowledge base/INDEX.md"
  fi

  printf 'Assembled %s at %s in %s\n' "$variant" "$revision" "$stage"
)
```

The extraction uses GNU tar. If a variant supplies a file already owned by the base, extraction fails. Resolve the ownership conflict in the source and assemble again in a fresh directory.

## Check and adopt

1. Open the staged `AGENTS.md` and follow its knowledge index. A specialized copy has one **Package guide** entry. Follow it to the matching overview, smoke checklist and shared live-check procedure. The base alone opens the shared task index.
2. Run the staged `knowledge base/how-to/write-notes.md` check from the staging root. For a fresh project, copy the verified contents, including `.codex/`, alongside the package manifest and fill in the project settings.
3. For an existing knowledge base, use the staged result as the source for the [upgrade procedure](upgrade-a-project-knowledge-base.md). Match notes by purpose, register the local guide once, and preserve the project's own instructions, decisions and evidence.
