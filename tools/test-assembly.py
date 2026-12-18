"""Exercise the published Bash recipe on disposable inputs or a pinned trusted checkout."""

import argparse
import os
from pathlib import Path
import runpy
import shutil
import subprocess
import sys
from types import SimpleNamespace
from unittest.mock import patch

# Use the inspected source directly. A package or cached import can shadow it.
producer = Path(__file__).with_name("stage_foundry.py")
if producer.parent.is_symlink() or producer.is_symlink() or not producer.is_file():
    raise SystemExit("Expected a local regular assembler.")
stage = SimpleNamespace(**runpy.run_path(str(producer)))

GUIDE = "knowledge/how-to/assemble-a-foundry-template.md"
PRODUCER = "tools/stage_foundry.py"
ROOT = stage.ROOT
BASE = "templates/foundry"
INDEX = "knowledge base/INDEX.md"
ENV = {key: value for key, value in os.environ.items() if not key.startswith(("GIT_", "BASH_"))}
ENV.update(GIT_CONFIG_NOSYSTEM="1", GIT_CONFIG_GLOBAL=os.devnull)


def git(root, *args):
    return subprocess.check_output([*stage.GIT, "-c", "user.name=Fixture",
                                    "-c", "user.email=fixture@example.invalid", *args],
                                   cwd=root, env=ENV)


def recipe(root, scratch, *, kind="generalized", fail=False, override=""):
    define = stage.source_file(root, GUIDE).read_text().split("```bash\n")[1].split("\n```")[0]
    call = stage.source_file(root, f"{BASE}/{kind}/SETUP.md").read_text().split("```bash\n")[1].split("\n```")[0]
    script = f'{define}\n{override}\nstage=stale\n{call}\n' + """
result=$?
if (( result )); then
  [[ ! -v stage ]] || exit 3
  exit 2
fi
[[ -d "$stage" && -f "$stage/AGENTS.md" ]] || exit 4
printf '%s' "$stage"
"""
    proc = subprocess.run(["bash", "--noprofile", "--norc", "-c", script],
                          cwd=root, env=ENV | {"TMPDIR": str(scratch)}, capture_output=True, text=True)
    if proc.returncode != (2 if fail else 0):
        raise AssertionError((kind, proc.returncode, proc.stdout, proc.stderr))
    if not fail:
        result = Path(proc.stdout)
        if result.parent != scratch or result.is_symlink():
            raise AssertionError(result)
        return result


def boundaries(root, scratch):
    """Probe the real suite entry points without touching the maintainer checkout."""
    shadow = root / "tools/stage_foundry"
    shadow.mkdir()
    (shadow / "__init__.py").write_text('raise SystemExit("shadowed assembler")\n')
    suites = ("tools/test-assembly.py", "tools/test-codex-roles.py", "tools/check-note-templates.py")
    shutil.copyfile(stage.source_file(ROOT, "tools/markdown_routes.py"), root / "tools/markdown_routes.py")
    (root / "tools/check-codex-roles.py").touch()
    alias = scratch / "alias"
    alias.symlink_to(scratch)
    monitor = """
import os, runpy, sys
def stop(event, args):
    if event == 'os.mkdir' or (event == 'open' and args[2] & os.O_CREAT):
        raise SystemExit("unexpected write attempt")
sys.addaudithook(stop)
sys.argv = sys.argv[1:]
runpy.run_path(sys.argv[0], run_name="__main__")
"""
    for suite in suites:
        shutil.copyfile(stage.source_file(ROOT, suite), root / suite)
        cmd = [sys.executable, "-I", "-B", "-c", monitor, suite]
        for parent in ("", str(alias), "/" + str(root / BASE), str(scratch / "missing")):
            result = subprocess.run(cmd, cwd=root, env=ENV | {"TMPDIR": parent},
                                    text=True, capture_output=True, timeout=15)
            if result.returncode == 0 or not any(reason in result.stderr for reason in (
                    "absolute directory", "invalid directory", "No such file or directory")):
                raise AssertionError((suite, parent, result.stderr))

    # A working SETUP.md symlink must be rejected before the fixture copies and runs its Bash.
    setup = root / BASE / "generalized/SETUP.md"
    outside = scratch / "outside.md"
    saved = setup.read_bytes()
    setup.unlink()
    outside.write_text("Harmless setup sentinel without a Bash block.\n")
    setup.symlink_to(outside)
    result = subprocess.run([sys.executable, "-I", "-B", suites[0]], cwd=root,
                            env=ENV | {"TMPDIR": str(scratch)}, text=True, capture_output=True, timeout=15)
    if not result.returncode or "expected a regular source file" not in result.stderr:
        raise AssertionError(result)
    setup.unlink()
    setup.write_bytes(saved)
    print("PASS exact source loading, redirected setup refusal and scratch validation before writes")


def fixture(temp):
    root, scratch = temp / "input", temp / "scratch space"
    root.mkdir()
    scratch.mkdir()
    git(root, "init", "-q")
    for name in (PRODUCER, GUIDE, f"{BASE}/generalized/SETUP.md", f"{BASE}/system/SETUP.md"):
        (root / name).parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(stage.source_file(ROOT, name), root / name)
    base, overlay = root / BASE / "generalized", root / BASE / "system"
    for file in ("AGENTS.md", INDEX, ".codex/hidden", "sub/SETUP.md", "sub/text"):
        (base / file).parent.mkdir(parents=True, exist_ok=True)
        (base / file).write_bytes(b"$Format:%H$\r\n")
    (base / ".gitattributes").write_text("sub/text export-subst\n.codex/hidden export-ignore\n")
    overview = overlay / "knowledge base/topics/system/_overview.md"
    overview.parent.mkdir(parents=True)
    overview.touch()

    def commit():
        git(root, "add", "-A")
        git(root, "commit", "-qm", "fixture")
        return git(root, "rev-parse", "HEAD").decode().strip()

    pin = commit()
    original = stage.compare_commit(root, pin, "system", recipe(root, scratch, kind="system"))
    (root / PRODUCER).write_text((root / PRODUCER).read_text() + "\n# fixture edit\n")
    recipe(root, scratch, fail=True)
    changed = commit()
    recipe(root, scratch, fail=True, override=f"revision={pin}")
    if stage.compare_commit(root, changed, "system", recipe(root, scratch, kind="system")) != original:
        raise AssertionError("producer-only change altered output")

    # A consumer must catch even a producer which verified its own wrong output.
    altered = recipe(root, scratch, kind="system")
    for name in (INDEX, ".codex/hidden", "new"):
        target = altered / name
        saved = target.read_bytes() if target.exists() else None
        target.write_bytes(b"corruption")
        try:
            stage.compare_commit(root, changed, "system", altered)
        except ValueError as error:
            if name not in str(error):
                raise
        else:
            raise AssertionError(f"stage corruption accepted at {name}")
        if saved is None:
            target.unlink()
        else:
            target.write_bytes(saved)

    # Simulate a disk error after writing the first file. Never publish that partial path.
    outputs = set(scratch.iterdir())
    original_open = Path.open
    writes = []

    def interrupted(path, mode="r", *args, **kwargs):
        if mode == "xb":
            if writes:
                raise OSError("extraction interrupted")
            writes.append(path)
        return original_open(path, mode, *args, **kwargs)

    with patch.object(Path, "open", interrupted), patch.object(stage.sys, "stderr") as err:
        try:
            stage.assemble("system", changed, root=root, scratch=scratch)
        except OSError as error:
            if str(error) != "extraction interrupted":
                raise
        else:
            raise AssertionError("partial stage published")
        partial, = set(scratch.iterdir()) - outputs
        if not writes[0].is_relative_to(partial) or str(partial) not in str(err.write.call_args_list):
            raise AssertionError("unexpected partial write or missing recovery path")

    before = set(scratch.iterdir())
    recipe(root, scratch, fail=True, override="revision=")
    recipe(root, scratch, fail=True, override="git() { return 1; }\nrevision=$(git rev-parse HEAD) || unset revision")
    alias = temp / "alias"
    alias.symlink_to(scratch, target_is_directory=True)
    recipe(root, alias, fail=True)
    recipe(root, "", fail=True)
    recipe(root, temp / "missing", fail=True)
    recipe(root, base, fail=True)
    recipe(root, "/" + str(base), fail=True)
    with patch.object(stage.tempfile, "mkdtemp", side_effect=OSError("initializer failed")):
        try:
            stage.assemble("system", changed, root=root, scratch=scratch)
        except OSError as error:
            if str(error) != "initializer failed":
                raise
        else:
            raise AssertionError("failed initializer accepted")

    (overlay / "AGENTS.md").touch()
    commit()
    recipe(root, scratch, kind="system", fail=True)
    (overlay / "AGENTS.md").unlink()
    (overlay / "sub").touch()
    commit()
    recipe(root, scratch, kind="system", fail=True)
    (overlay / "sub").unlink()
    link = base / "redirect"
    link.symlink_to(temp / "outside")
    commit()
    recipe(root, scratch, fail=True)
    try:
        stage.assemble("generalized", None, root=root, scratch=scratch)
    except ValueError as error:
        if "regular entry" not in str(error):
            raise
    else:
        raise AssertionError("working symlink accepted")
    link.unlink()
    (base / "AGENTS.md").unlink()
    commit()
    (base / "AGENTS.md").write_text("untracked repair")
    recipe(root, scratch, fail=True)
    if set(scratch.iterdir()) != before or (temp / "outside").exists():
        raise AssertionError("refused input wrote a stage or followed a redirect")
    work = stage.assemble("generalized", None, root=root, scratch=scratch)
    if (work / "AGENTS.md").read_text() != "untracked repair":
        raise AssertionError("working inputs skipped")
    # Exercise an edited maintainer reference and an extra profile against a committed inventory.
    (root / ".codex").mkdir()
    profile = root / ".codex/reviewer.toml"
    profile.write_text("original")
    (root / "tools/check-codex-roles.py").touch()
    final = commit()
    stage.require_role_inputs(root, final)
    for path in (profile, profile.with_name("unexpected.toml")):
        path.write_text("changed")
        try:
            stage.require_role_inputs(root, final)
        except ValueError as error:
            if "differs from" not in str(error):
                raise
        else:
            raise AssertionError(f"uncommitted role reference accepted at {path}")
        profile.write_text("original")
    boundaries(root, scratch)
    print("PASS assembly failures, corruption, redirects, stale inputs, collisions, working repair and raw blobs")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--commit", help="also check all layouts at this full HEAD")
    pin = parser.parse_args().commit
    if pin is not None:
        stage.require_pin(ROOT, pin, PRODUCER, GUIDE, "tools/test-assembly.py",
                          *(f"{BASE}/{kind}/SETUP.md" for kind in stage.KINDS))
        stage.require_role_inputs(ROOT, pin)
        stage.require_pin(ROOT, pin, "tools/test-codex-roles.py", "tools/check-note-templates.py",
                          "tools/markdown_routes.py")
    with stage.temporary_directory() as temp:
        fixture(Path(temp))
        if pin is not None:
            for kind in stage.KINDS:
                result = recipe(ROOT, Path(temp), kind=kind)
                actual = stage.compare_commit(ROOT, pin, kind, result)
                subprocess.run([sys.executable, "-I", "-B", "tools/check-codex-roles.py", result],
                               cwd=ROOT, env=ENV, check=True)
                print(f"PASS {kind} published recipe at {pin}: {len(actual)} files")
