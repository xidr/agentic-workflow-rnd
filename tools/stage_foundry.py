"""Assemble a Foundry package from a trusted checkout. No candidate code runs here."""

import argparse
import os
from pathlib import Path
import re
import stat
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]
BASE = Path("templates/foundry")
KINDS = ("generalized", "system", "module")
INDEX = Path("knowledge base/INDEX.md")
GIT = ["git", "--no-pager", "--no-replace-objects", "--no-lazy-fetch", "--no-optional-locks",
       "-c", "core.fsmonitor=false"]


def git(root, *args):
    return subprocess.check_output([*GIT, *args], cwd=root)


def require_pin(root, pin, *tools):
    if any(key in os.environ for key in ("GIT_DIR", "GIT_WORK_TREE", "GIT_COMMON_DIR",
                                         "GIT_INDEX_FILE", "GIT_OBJECT_DIRECTORY")):
        raise ValueError("use an unredirected Git checkout")
    if (not re.fullmatch(r"[a-f0-9]{40}|[a-f0-9]{64}", pin)
            or git(root, "rev-parse", "--verify", "HEAD^{commit}").strip() != pin.encode()
            or git(root, "rev-parse", "--show-toplevel") != os.fsencode(root) + b"\n"):
        raise ValueError("expected the physical checkout and its full HEAD commit")
    for tool in tools:
        local = source_file(root, tool)
        record = git(root, "ls-tree", "-z", pin, "--", tool)
        if (not record.startswith((b"100644 blob ", b"100755 blob "))
                or local.read_bytes() != git(root, "cat-file", "blob", f"{pin}:{tool}")):
            raise ValueError(f"{tool} differs from {pin}")


def directory(path):
    if path.anchor != os.sep or ".." in path.parts or any(c in str(path) for c in "\r\n"):
        raise ValueError(f"expected absolute directory {path!r}")
    for parent in (*reversed(path.parents), path):
        if not stat.S_ISDIR(parent.lstat().st_mode):
            raise ValueError(f"redirected or invalid directory {parent}")
    return path


def source_file(root, relative):
    file = root / relative
    directory(file.parent)
    if not stat.S_ISREG(file.lstat().st_mode):
        raise ValueError(f"expected a regular source file at {relative}")
    return file


def scratch_parent(root=ROOT, scratch=None):
    """Check before asking tempfile to create anything, including a writable-directory probe."""
    parent = directory(Path(os.environ.get("TMPDIR", "/tmp")) if scratch is None else scratch)
    if parent.is_relative_to(root / BASE):
        raise ValueError("keep temporary files outside the template inputs")
    return parent


def temporary_directory():
    return tempfile.TemporaryDirectory(dir=scratch_parent())


def regular_files(root):
    """Traverse a stable tree, rejecting redirects and special files before opening them."""
    for child in root.iterdir():
        mode = child.lstat().st_mode
        if stat.S_ISDIR(mode):
            yield from regular_files(child)
        elif stat.S_ISREG(mode):
            yield child
        else:
            raise ValueError(f"expected regular entry at {child}")


def inventory(root, kind, pin):
    src = BASE / kind
    if pin is None:
        source = directory(root / src)
        for path in regular_files(source):
            yield path.relative_to(source), bool(path.stat().st_mode & 0o111), path
        return
    # Select by tree identity. An absent overlay, gitlink or replaced ancestor must fail.
    tree = f"{pin}:{src}"
    if not git(root, "ls-tree", "-z", pin, "--", str(src)).startswith(b"040000 tree "):
        raise ValueError(f"expected a tree at {src}")
    for record in git(root, "ls-tree", "-r", "-z", tree).split(b"\0"):
        if not record:
            continue
        header, name = record.split(b"\t", 1)
        mode, entry, oid = header.split()
        if entry != b"blob" or mode not in (b"100644", b"100755"):
            raise ValueError(f"expected regular entry at {src}/{os.fsdecode(name)}")
        path = Path(os.fsdecode(name))
        if path.is_absolute() or ".." in path.parts or os.fsencode(path) != name:
            raise ValueError(f"unsafe entry {name!r}")
        yield path, mode == b"100755", oid.decode()


def package(root, kind, pin):
    if kind not in KINDS:
        raise ValueError("unknown layout")
    layers = ("generalized",) if kind == "generalized" else ("generalized", kind)
    sources = {}
    for layer in layers:
        for path, executable, source in inventory(root, layer, pin):
            if path == Path("SETUP.md"):
                continue
            if path in sources:
                raise ValueError(f"overlay collision at {path}")
            sources[path] = executable, source
    for path in sources:
        if any(parent in sources for parent in path.parents):
            raise ValueError(f"file/directory collision at {path}")
        if any(part.lower() == ".git" for part in path.parts):
            raise ValueError(f"unsafe Git metadata at {path}")
    required = {Path("AGENTS.md"), INDEX}
    if kind != "generalized":
        required.add(INDEX.parent / "topics" / kind / "_overview.md")
    if not required.issubset(sources):
        raise ValueError(f"missing package inputs {required - sources.keys()}")

    # Read raw blobs so export-ignore, export-subst and checkout filters cannot transform them.
    files = {}
    for path, (executable, source) in sources.items():
        data = source.read_bytes() if pin is None else git(root, "cat-file", "blob", source)
        if path == INDEX and kind != "generalized":
            data += (f"\n## Package guide\n\n[Set up and check this {kind}]"
                     f"(topics/{kind}/_overview.md)\n").encode()
        files[path] = executable, data
    return files


def verify(stage, files):
    paths = {p.relative_to(stage) for p in regular_files(directory(stage))}
    if paths != files.keys():
        raise ValueError(f"stage inventory mismatch {paths ^ files.keys()}")
    for path, (executable, data) in files.items():
        target = stage / path
        if target.read_bytes() != data or bool(target.stat().st_mode & 0o111) != executable:
            raise ValueError(f"stage content mismatch at {path}")


def compare_commit(root, pin, kind, output):
    """Derive expected names and bytes independently from the whole Git tree."""
    expected = {}
    prefixes = [f"{BASE}/generalized/"]
    if kind != "generalized":
        prefixes.append(f"{BASE}/{kind}/")
    for entry in git(root, "ls-tree", "-r", "--name-only", "-z", pin).split(b"\0"):
        path = os.fsdecode(entry)
        for prefix in prefixes:
            if path.startswith(prefix) and path != prefix + "SETUP.md":
                name = path[len(prefix):]
                if name in expected:
                    raise ValueError(f"duplicate {name}")
                expected[name] = git(root, "cat-file", "blob", f"{pin}:{path}")
    if kind != "generalized":
        guide = "\n## Package guide\n\n[Set up and check this %s](topics/%s/_overview.md)\n"
        expected[str(INDEX)] += (guide % (kind, kind)).encode()
    actual = {}
    for entry in regular_files(directory(output)):
        actual[str(entry.relative_to(output))] = entry.read_bytes()
    if actual != expected:
        wrong = sorted(k for k in actual.keys() | expected.keys() if actual.get(k) != expected.get(k))
        raise ValueError(f"{kind}: check inventory and bytes for {wrong}")
    return actual


def require_role_inputs(root, pin):
    """Bind the working references used by the offline checker to the tested commit."""
    require_pin(root, pin, "tools/check-codex-roles.py")
    for config in (Path(".codex"), BASE / "generalized/.codex"):
        names = git(root, "ls-tree", "-r", "--name-only", "-z", pin, "--", str(config)).split(b"\0")
        expected = {os.fsdecode(name) for name in names if name}
        actual = {str(p.relative_to(root)) for p in regular_files(directory(root / config))}
        if actual != expected:
            raise ValueError(f"role inventory differs from {pin} in {config}")
        require_pin(root, pin, *expected)


def assemble(kind, pin, *, root=ROOT, scratch=None):
    """The caller owns the new stage. Publish its path only after full verification."""
    if pin is not None:
        require_pin(root, pin, "tools/stage_foundry.py")
    parent = scratch_parent(root, scratch)
    files = package(root, kind, pin)
    stage = directory(Path(tempfile.mkdtemp(prefix="foundry-", dir=parent)))
    if stage.parent != parent or not stage.name.startswith("foundry-") or any(stage.iterdir()):
        raise ValueError("expected a fresh private stage")
    try:
        for path, (executable, data) in files.items():
            dest = stage / path
            dest.parent.mkdir(parents=True, exist_ok=True)
            directory(dest.parent)
            with dest.open("xb") as stream:
                stream.write(data)
            if executable:
                dest.chmod(0o755)
        verify(stage, files)
        if pin is not None:
            compare_commit(root, pin, kind, stage)
            require_pin(root, pin, "tools/stage_foundry.py")
    except (OSError, ValueError, subprocess.CalledProcessError):
        print(f"Discard incomplete stage after inspection: {stage}", file=sys.stderr)
        raise
    return stage


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--commit", required=True, help="full HEAD of the trusted checkout")
    parser.add_argument("kind", nargs="?", choices=KINDS, default="generalized")
    args = parser.parse_args()
    try:
        print(assemble(args.kind, args.commit))
    except (OSError, ValueError, subprocess.CalledProcessError) as exc:
        sys.exit(f"Assembly stopped: {exc}")
