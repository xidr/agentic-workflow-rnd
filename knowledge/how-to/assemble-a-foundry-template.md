# Assemble a Foundry knowledge-base template

Choose the destination. Each setup page owns the recipe, installed entry point and checks for that destination.

| Destination | Setup |
|---|---|
| A package using the generalized base alone | [Generalized](../../templates/foundry/generalized/SETUP.md) |
| One Foundry system | [System](../../templates/foundry/system/SETUP.md) |
| One Foundry module | [Module](../../templates/foundry/module/SETUP.md) |

## Prepare a fresh stage

Start in the physical maintainer checkout of the intended revision with Bash, Python 3.11+ and Git supporting `--no-lazy-fetch`. Use a stable tree and a physical, trusted, writable scratch directory outside the inputs (`TMPDIR`, default `/tmp`). Use an absolute path starting with one slash. The checks reject empty or redirected paths and missing directories. Check the checkout, policy and [tool](../../tools/stage_foundry.py) against the trusted source **before running it**. Never run an incoming tool merely because it matches a commit.

Run this block, then the chosen setup page's `stage_package` call in the same shell. Compare `revision` with the intended commit. Stop on any failure. The call clears a previous result and sets `stage` only after success.

```bash
revision=$(git --no-lazy-fetch --no-replace-objects rev-parse --verify 'HEAD^{commit}') || unset revision
stage_package() {
  unset stage || return 1
  local result
  result=$(python3 -I -B tools/stage_foundry.py --commit "${revision-}" -- "$@") || return 1
  [[ -n "$result" && -d "$result" && ! -L "$result" ]] || return 1
  stage=$result
}
```

[Assembly](../decisions/2026-12-18-committed-assembly.md) reads raw blobs at that commit, including hidden files. Each layer omits only its root `SETUP.md`. A package adds the guide link to the installed index. The tool rejects redirects, non-regular inputs, conflicting destinations and incomplete results. If a call fails, do not consume its output. Inspect any reported partial stage before discarding it and start fresh.

Follow the [stage path checks](../../templates/foundry/generalized/SETUP.md#verify-the-stage) before opening the staged agent instructions, index or any other guide. Recheck on changes. Follow [committed verification](verify-a-knowledge-base-change.md#verify-the-assembled-commit) for a template or recipe change.

## Adopt the result

Check the installed entry point named on the setup page. For a fresh destination, commit the verified stage, including hidden files, in the receiving package repository. For an existing destination, compare the stage with its current contents and follow the [upgrade procedure](upgrade-a-project-knowledge-base.md) to preserve local notes, decisions and evidence.
