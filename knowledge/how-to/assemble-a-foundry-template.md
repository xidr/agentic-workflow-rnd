# Assemble a Foundry knowledge-base template

Choose the destination. Each setup page owns the recipe, installed entry point and checks for that destination.

| Destination | Setup |
|---|---|
| A package using the generalized base alone | [Generalized](../../templates/foundry/generalized/SETUP.md) |
| One Foundry system | [System](../../templates/foundry/system/SETUP.md) |
| One Foundry module | [Module](../../templates/foundry/module/SETUP.md) |
| One handbook for the modules on a server | [Shared module handbook](../../templates/foundry/shared-module/SETUP.md) |

## Prepare a fresh stage

From a checkout of the desired template revision, run the following in Bash with Git and GNU tar. Use a fresh stage for each assembly. Run the chosen setup page's recipe in the same shell.

```bash
revision=$(git rev-parse --verify HEAD)
stage=$(mktemp -d)

# Extract a committed template subtree or selected paths into the stage.
stage_files() (
  set -euo pipefail
  tree=$1
  destination=$2
  shift 2
  mkdir -p "$stage/$destination"
  git archive "${revision}:templates/foundry/$tree" "$@" |
    tar --keep-old-files --anchored --exclude=SETUP.md -xf - -C "$stage/$destination"
)

# A package receives the base and, optionally, one guide from an overlay.
stage_package() (
  set -eu
  stage_files generalized .
  if (( $# )); then
    stage_files "$1" .
    printf '\n## Package guide\n\n[Set up and check this %s](topics/%s/_overview.md)\n' \
      "$1" "$1" >> "$stage/knowledge base/INDEX.md"
  fi
)
```

All inputs come from the same commit, including hidden files. Each destination file has one owner. If extraction fails, correct the source or recipe and start with a fresh stage. The setup pages stay in the template repository.

## Adopt the result

Check the installed entry point named on the setup page. For a fresh destination, install the verified stage including hidden files. For an existing destination, compare the stage with its current contents and follow the [upgrade procedure](upgrade-a-project-knowledge-base.md) to preserve local notes, decisions and evidence.
