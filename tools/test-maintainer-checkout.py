"""Exercise the maintainer checkout checks on disposable repositories only. No merge or host call."""

import os
from pathlib import Path
import shutil
import stat
import subprocess
import sys
import tempfile


TOOL = Path(__file__).with_name("maintainer_checkout.py")
ENV = {key: value for key, value in os.environ.items() if not key.startswith("GIT_")}
ENV.update(GIT_CONFIG_NOSYSTEM="1", GIT_CONFIG_GLOBAL=os.devnull, GIT_ALLOW_PROTOCOL="file")


def git(cwd, *args):
    return subprocess.check_output(["git", "-c", "user.name=Fixture", "-c", "user.email=fixture@example.invalid",
                                    "-c", "core.hooksPath=/dev/null", *args], cwd=cwd, env=ENV, text=True).strip()


def snapshot(folder):
    """Include indexes, refs, ignored entries and links without following them."""
    result = {}
    for item in folder.rglob("*"):
        info = item.lstat()
        content = (os.readlink(item) if stat.S_ISLNK(info.st_mode) else
                   item.read_bytes() if stat.S_ISREG(info.st_mode) else None)
        result[item] = (info.st_ino, info.st_mtime_ns, info.st_mode, content)
    return result


def exercise(temp):
    main, host = temp / "Repo A", temp / "host"
    main.mkdir()
    host.mkdir()
    git(main, "init", "-q", "-b", "main")
    git(main, "config", "status.showUntrackedFiles", "no")
    storage = main / ".worktree"
    storage.mkdir()
    ignore = storage / ".gitignore"
    original = "/*\n!/.gitignore\n"
    ignore.write_text(original)
    (main / ".gitignore").write_text("cache/\n*.bin\n")
    (main / "tracked").write_text("keep")
    page = Path("convert/topic/page.md")
    (main / page).parent.mkdir(parents=True)
    (main / page).write_text("tracked content")
    git(main, "add", "-A")
    git(main, "commit", "-qm", "Base")
    base = git(main, "rev-parse", "HEAD")
    count = 0

    def check(action, rejected=None, env=ENV, **changes):
        nonlocal count
        cmd = [sys.executable, "-I", "-B", str(TOOL), action]
        for field, value in (settings | changes).items():
            cmd.extend(["--" + field.replace("_", "-"), str(value)])
        before = snapshot(temp)
        result = subprocess.run(cmd, cwd=main, env=env, text=True, capture_output=True, timeout=15)
        if snapshot(temp) != before:
            raise AssertionError(f"Check changed files at {action}, {rejected}")
        if (result.returncode != 0) != bool(rejected) or (rejected and rejected not in result.stderr):
            raise AssertionError((action, changes, rejected, result.returncode, result.stdout, result.stderr))
        count += 1
        return result.stdout

    nested = storage / "nested"
    settings = dict(main=main, base=base, name="nested", root=nested, branch="codex/nested", head=base)
    admin = main / ".git/worktrees"
    outside = temp / "outside"
    outside.mkdir()
    admin.symlink_to(outside)
    check("add", "Redirected or invalid directory")
    admin.unlink()
    check("add")
    check("add", "single task name", name="..")
    check("add", "single task name", name="a/b")
    check("add", "Wrong nested", root=storage / "elsewhere")
    check("add", "physical path", root=str(nested) + "/..")
    check("add", "task branch", branch="main")
    check("add", "full local commit", base=base[:10])
    check("add", "unredirected", env=ENV | {"GIT_INDEX_FILE": str(temp / "fake")})
    saved = temp / "saved"
    storage.rename(saved)
    check("add", "No such file")
    storage.symlink_to(saved)
    check("add", "Redirected")
    storage.unlink()
    saved.rename(storage)
    ignore.write_text(original + "!/nested\n")
    check("add", "ignore file")
    git(main, "add", str(ignore))
    check("add", "ignore file")
    git(main, "commit", "-qm", "Unignored slot")
    check("add", "check-ignore", base=git(main, "rev-parse", "HEAD"), head=git(main, "rev-parse", "HEAD"))
    ignore.write_text(original)
    git(main, "commit", "-qam", "Restore ignore")
    base = git(main, "rev-parse", "HEAD")
    settings.update(base=base, head=base)
    nested.write_text("tracked collision")
    git(main, "add", "-f", str(nested))
    nested.unlink()
    check("add", "tracked slot")
    git(main, "restore", "--staged", "--", str(nested))
    nested.symlink_to(temp / "missing")
    check("add", "Occupied")
    nested.unlink()
    check("add")
    git(main, "worktree", "add", "-q", "-b", settings["branch"], str(nested), base)
    check("ready")
    check("add", "Occupied")
    check("release")
    keep = git(nested, "rev-parse", "--absolute-git-dir")

    # Reconcile a host-created parent and a checkout whose attachment is still pending.
    name = "external"
    root, slot = host / name / main.name, storage / name
    settings.update(name=name, branch="codex/task", root=root, external=host)
    def parked(subpath, *actions):
        # A locked checkout can keep a registration while its storage is unavailable.
        parked_root = slot / subpath
        git(main, "worktree", "add", "-q", "--detach", str(parked_root), base)
        git(main, "worktree", "lock", str(parked_root))
        slot.rename(saved)
        for action in actions:
            check(action, "IDE slot overlaps")
        saved.rename(slot)
        git(main, "worktree", "unlock", str(parked_root))
        git(main, "worktree", "remove", str(parked_root))
        if slot.exists():
            slot.rmdir()

    parked("nested", "parent")
    check("parent")
    check("parent", "host worktree", external=temp)
    check("add", "No such file")
    root.parent.symlink_to(temp)
    check("add", "Redirected")
    root.parent.unlink()
    root.parent.mkdir()
    check("parent", "absent external")
    root.mkdir()
    check("add", "Occupied")
    root.rmdir()
    check("add", "Task already registered", branch="codex/nested")
    git(main, "branch", "codex/unused", base)
    check("add", "branch already exists", branch="codex/unused")
    check("add")
    git(main, "worktree", "add", "-q", "-b", settings["branch"], str(root), base)
    check("add", "Occupied")
    parked(".", "attach", "link")
    parked("nested", "attach", "link")
    check("attach")
    check("link")
    check("ready", "Missing IDE")
    slot.symlink_to(temp / "missing")
    check("attach", "Wrong IDE")
    check("link", "Wrong IDE")
    slot.unlink()
    slot.symlink_to(root)
    ignore.write_text(original + "!/external\n")
    check("attach", "ignore file")
    check("link", "ignore file")
    ignore.write_text(original)
    check("link")
    check("ready")
    check("ready", "registered worktree", branch="codex/Task")
    check("ready", "full local commit", base=base[:10])
    check("ready", "Wrong checkout", base=git(main, "rev-parse", "HEAD^"))
    check("release", "host worktree", name="absent")
    check("ready", "registered worktree", head=git(main, "rev-parse", "HEAD^"))
    check("ready", "full local commit", head=base[:8])
    check("ready", "Redirected", root=slot, external="")
    check("ready", "host worktree", name="wrong-name")
    copy = temp / "copy"
    copy.mkdir()
    shutil.copyfile(root / ".git", copy / ".git")
    check("ready", "registered worktree", root=copy, external="")
    private = Path(git(root, "rev-parse", "--absolute-git-dir"))
    backup = temp / "backup"
    shutil.copytree(private, backup)
    pointer = root / ".git"
    original_pointer = pointer.read_bytes()
    pointer.write_text(f"gitdir: {backup}\n")
    check("ready", "private Git directory")
    pointer.write_bytes(original_pointer)
    backup.rename(private.parent / "duplicate")
    check("ready", "registered worktree")
    (private.parent / "duplicate").rename(backup)
    pointer.write_bytes((nested / ".git").read_bytes())
    check("ready", "backlink")
    pointer.write_bytes(original_pointer)
    backlink = private / "gitdir"
    backlink.rename(saved)
    backlink.symlink_to(saved)
    check("ready", "regular file")
    backlink.unlink()
    saved.rename(backlink)
    check("ready")

    # The task commit collides with files that ordinary short status can hide.
    for name in ("tracked", "new", "cache/file", "ignored.bin", "dir/item", "folder"):
        entry = root / name
        entry.parent.mkdir(exist_ok=True)
        entry.write_text("incoming")
    (root / page).unlink()
    (root / page).parent.rmdir()
    (root / "convert").rmdir()
    (root / "convert").write_text("replace a clean tracked directory")
    git(root, "add", "-f", "--", "convert", "tracked", "new", "cache/file", "ignored.bin", "dir/item", "folder")
    git(root, "commit", "-qm", "Incoming paths")
    settings["head"] = git(root, "rev-parse", "HEAD")
    check("deliver")
    (main / "convert/topic/extra").mkdir()
    check("deliver", "local entry")
    (main / "convert/topic/extra").rmdir()
    (main / "convert/topic/local").write_text("local evidence")
    check("deliver", "overlaps")
    (main / "convert/topic/local").unlink()
    check("deliver")
    (root / "tracked").write_text("extra task edit")
    check("deliver", "overlaps")
    git(root, "restore", "--", "tracked")
    for name in ("tracked", "new", "cache/evidence", "ignored.bin", "dir", "folder/local"):
        entry = main / name
        entry.parent.mkdir(exist_ok=True)
        entry.write_text("local")
        check("deliver", "overlaps")
        if name == "tracked":
            git(main, "add", "tracked")
            check("deliver", "overlaps")
            git(main, "restore", "--staged", "--", "tracked")
            entry.write_text("keep")
        else:
            entry.unlink()
            if entry.parent != main:
                entry.parent.rmdir()
    (main / "folder").mkdir()
    check("deliver", "directory replacement")
    (main / "folder").rmdir()
    (main / "unrelated").write_text("keep")
    check("deliver")
    git(main, "update-index", "--skip-worktree", "tracked")
    check("deliver", "hidden")
    git(main, "update-index", "--no-skip-worktree", "tracked")
    check("deliver")
    git(main, "worktree", "lock", str(root))
    check("release", "locked")
    git(main, "worktree", "unlock", str(root))
    for name in ("untracked", "personal.bin", "cache/local"):
        entry = root / name
        entry.write_text("local evidence")
        check("release", "preserve")
        entry.unlink()
    (root / "empty").mkdir()
    check("release", "Inspect local entry")
    (root / "empty").rmdir()

    # Removal is confined to this fixture. A failed or interrupted removal cannot permit unlink.
    identity = check("release").split("Link ID ")[1].strip()
    check("unlink", "still present", link_id=identity)
    git(main, "worktree", "remove", str(root))
    check("unlink", link_id=identity)
    replacement = storage / "other"
    replacement.symlink_to(root)
    replacement.replace(slot)
    check("unlink", "changed after removal", link_id=identity)
    if git(nested, "rev-parse", "--absolute-git-dir") != keep or (main / "unrelated").read_text() != "keep":
        raise AssertionError("Lost unrelated registration or local work")
    print(f"PASS {count} read-only lifecycle checks, including refusal and recovery cases")


if __name__ == "__main__":
    with tempfile.TemporaryDirectory(dir="/tmp") as temp:
        exercise(Path(temp))
