"""Read-only checks for maintainer worktrees. A pass never grants authority or locks a path."""

import argparse
import hashlib
import os
from pathlib import Path
import re
import stat
import subprocess
import sys


GIT = ("git", "--no-pager", "--no-lazy-fetch", "--no-replace-objects", "--no-optional-locks",
       "-c", "core.fsmonitor=false", "-c", "core.hooksPath=/dev/null", "-c", "diff.autoRefreshIndex=false")
IGNORE = ".worktree/.gitignore"


def require(condition, message):
    if not condition:
        raise ValueError(message)


def clean_environment():
    redirects = {"GIT_DIR", "GIT_WORK_TREE", "GIT_COMMON_DIR", "GIT_INDEX_FILE", "GIT_OBJECT_DIRECTORY",
                 "GIT_ALTERNATE_OBJECT_DIRECTORIES", "GIT_NAMESPACE", "GIT_SHALLOW_FILE", "GIT_CONFIG",
                 "GIT_CONFIG_PARAMETERS", "GIT_CONFIG_COUNT", "GIT_REPLACE_REF_BASE", "GIT_QUARANTINE_PATH",
                 "GIT_PREFIX", "GIT_GRAFT_FILE", "GIT_EXEC_PATH"}
    tracing = any(key.startswith("GIT_TRACE") and value.lower() not in ("", "0", "false")
                  for key, value in os.environ.items())
    require(not tracing and not redirects.intersection(os.environ), "Use an unredirected Git environment")


def git(root, *args):
    return subprocess.check_output([*GIT, *args], cwd=root)


def line(root, *args):
    return os.fsdecode(git(root, *args)).removesuffix("\n")


def fields(raw):
    return [os.fsdecode(item) for item in raw.split(b"\0") if item]


def path(raw):
    value = Path(raw)
    require(value.anchor == os.sep and ".." not in value.parts and os.fspath(raw) == str(value)
            and not any(ord(c) < 32 for c in str(value)), "Use the exact absolute physical path")
    return value


def directory(raw):
    value = path(raw)
    for entry in (*reversed(value.parents), value):
        require(stat.S_ISDIR(entry.lstat().st_mode), f"Redirected or invalid directory {entry}")
    return value


def regular(file):
    require(stat.S_ISREG(file.lstat().st_mode), f"Expected a regular file at {file}")
    return file


def exists(entry):
    try:
        entry.lstat()
    except FileNotFoundError:
        return False
    return True


def commit(root, pin):
    require(pin and re.fullmatch(r"[a-f0-9]{40}|[a-f0-9]{64}", pin)
            and line(root, "rev-parse", "--verify", f"{pin}^{{commit}}") == pin,
            "Expected the full local commit ID")


def registration(main):
    records = []
    for record in git(main, "worktree", "list", "--porcelain", "-z").split(b"\0\0"):
        if record:
            row = fields(record)
            require(row[0].startswith("worktree "), "Unexpected worktree registration")
            records.append((path(row[0][9:]).resolve(), row))
    return records


def check_head(root, branch, head):
    commit(root, head)
    require(line(root, "rev-parse", "--show-toplevel") == str(root)
            and line(root, "symbolic-ref", "--quiet", "HEAD") == f"refs/heads/{branch}"
            and line(root, "rev-parse", "--verify", "HEAD^{commit}") == head,
            "Wrong checkout root, branch or HEAD")


def unique(rows, root, branch, head):
    ref = f"branch refs/heads/{branch}"
    found = [row for place, row in rows if place == root or ref in row]
    require(len(found) == 1 and found[0][:3] == [f"worktree {root}", f"HEAD {head}", ref]
            and not any(field.startswith("prunable") for field in found[0]),
            "Expected one registered worktree for this root and branch")
    return found[0]


def primary(raw, base):
    clean_environment()
    main = directory(raw)
    common = directory(main / ".git")
    # Git may create this parent for the first registration. An existing redirect is unsafe.
    if exists(common / "worktrees"):
        directory(common / "worktrees")
    regular(common / "HEAD")
    regular(common / "index")
    check_head(main, "main", base)
    require(line(main, "rev-parse", "--absolute-git-dir") == str(common)
            and line(main, "rev-parse", "--path-format=absolute", "--git-common-dir") == str(common),
            "Expected the primary worktree")
    rows = registration(main)
    unique(rows, main, "main", base)
    return main, rows


def pointer(file, prefix=""):
    text = os.fsdecode(regular(file).read_bytes()).removesuffix("\n").removesuffix("\r")
    require(text.startswith(prefix) and text != prefix and "\n" not in text and "\r" not in text,
            f"Invalid Git pointer at {file}")
    return Path(os.path.abspath(file.parent / text[len(prefix):]))


def linked(main, rows, raw, branch, head):
    root = directory(raw)
    require(root != main and branch != "main", "Expected an isolated task checkout")
    row = unique(rows, root, branch, head)
    private = pointer(root / ".git", "gitdir: ")
    require(private.parent == main / ".git/worktrees", "Expected an active private Git directory")
    directory(private)
    require(pointer(private / "gitdir") == root / ".git" and pointer(private / "commondir") == main / ".git",
            "Wrong private Git backlink or common directory")
    regular(private / "HEAD")
    regular(private / "index")
    require(line(root, "rev-parse", "--absolute-git-dir") == str(private)
            and line(root, "rev-parse", "--path-format=absolute", "--git-common-dir") == str(main / ".git")
            and line(root, "rev-parse", "--path-format=absolute", "--git-path", "index") == str(private / "index"),
            "Unexpected private Git directory, common directory or index")
    check_head(root, branch, head)
    return row


def check_slot(main, base, name):
    require(name and name.casefold() not in (".", "..", ".git", ".gitignore")
            and not any(c in "/\\" or ord(c) < 32 for c in name), "Expected a single task name")
    slot = directory(main / ".worktree") / name
    # This directory has exactly one tracked owner. Check the commit, index and effective file.
    oid = line(main, "rev-parse", "--verify", f"{base}:{IGNORE}")
    require(fields(git(main, "ls-tree", "-rz", base, "--", ".worktree")) == [f"100644 blob {oid}\t{IGNORE}"]
            and fields(git(main, "ls-files", "-z", "--stage", "--", ".worktree")) == [f"100644 {oid} 0\t{IGNORE}"]
            and regular(main / IGNORE).read_bytes() == git(main, "cat-file", "blob", oid),
            "Unexpected tracked slot or changed worktree ignore file")
    git(main, "check-ignore", "--no-index", "-q", "--", f".worktree/{name}")
    return slot


def link_identity(slot, root):
    info = slot.lstat()
    require(stat.S_ISLNK(info.st_mode), "Occupied IDE slot")
    target = os.readlink(slot)
    require(Path(os.path.abspath(slot.parent / target)) == root, "Wrong IDE link target")
    # Bind the original link itself, even when a replacement has the same spelling.
    identity = (str(slot), str(root), target, info.st_dev, info.st_ino, info.st_ctime_ns)
    return hashlib.sha256(os.fsencode(repr(identity))).hexdigest()


def local_paths(root):
    # Hidden tracked changes, filters and submodules need separate inspection before status.
    keys = line(root, "config", "--includes", "--name-only", "--list").splitlines()
    require(not any(re.fullmatch(r"filter\..+\.(clean|process)", key) for key in keys),
            "Establish a helper-free comparison before inspecting local changes")
    require(all(row.startswith("H ") for row in fields(git(root, "ls-files", "-v", "-z")))
            and not any(row.startswith("160000 ") for row in fields(git(root, "ls-files", "--stage", "-z"))),
            "Inspect hidden, conflicted or nested inputs separately")
    status = git(root, "status", "--porcelain=v1", "-z", "--untracked-files=all", "--ignored=matching",
                 "--no-renames", "--ignore-submodules=none")
    return {Path(row[3:]) for row in fields(status)}


def delivery(main, root, base, head):
    git(main, "merge-base", "--is-ancestor", base, head)
    incoming = {Path(p) for p in fields(git(main, "diff", "--no-ext-diff", "--no-textconv", "--no-renames",
                                           "--name-only", "-z", base, head, "--"))}
    require(not any(p.parts[0] == ".worktree" for p in incoming), "Inspect changes to worktree storage first")
    for checkout in (main, root):
        for local in local_paths(checkout):
            require(not any(p.is_relative_to(local) or local.is_relative_to(p) for p in incoming),
                    f"Local work overlaps an incoming path in {checkout}: {local}")
    # Status does not list empty local directories. Do not follow a redirect to check for them.
    leaves = {Path(p) for p in fields(git(main, "ls-tree", "-rz", "--name-only", head))}
    tracked = {Path(p) for p in fields(git(main, "ls-tree", "-rz", "--name-only", base))}
    for p in incoming & leaves:
        for component in (*reversed(p.parents), p):
            entry = main / component
            if not exists(entry) or not stat.S_ISDIR(entry.lstat().st_mode):
                break
        else:
            # A new leaf replaces every old tracked descendant. Preserve anything else.
            only_tracked(main, p, tracked)


def only_tracked(root, start, tracked):
    parents = {parent for p in tracked for parent in p.parents if parent.is_relative_to(start)}
    require(start in parents, f"Check directory replacement at {start}")
    # Refuse even a local directory that Git considers empty. Do not descend into unknown entries.
    for folder in parents:
        for item in directory(root / folder).iterdir():
            rel = item.relative_to(root)
            require(rel == Path(".git") or rel in tracked or rel in parents, f"Inspect local entry {rel}")


def check_release(root):
    require(not local_paths(root), "Inspect and preserve all local changes, untracked and ignored entries")
    only_tracked(root, Path("."), {Path(p) for p in fields(git(root, "ls-files", "-z"))})


def check(args):
    main, rows = primary(args.main, args.base)
    branch, head, action = args.branch, args.head, args.action
    require(branch != "main" and line(main, "check-ref-format", "--branch", branch) == branch,
            "Expected a valid task branch")
    slot = check_slot(main, args.base, args.name)
    root = path(args.root)
    external = not root.is_relative_to(main)
    require(external or root == slot, "Wrong nested worktree slot")
    require(not main.is_relative_to(root), "Task checkout cannot contain the primary checkout")
    creating = action in ("parent", "add")
    # The slot can belong to a locked or unavailable nested checkout. Check even when it
    # does not exist on disk, and keep the registered spelling as well as the resolved path.
    for place, row in rows:
        listed = path(row[0][9:])
        if listed == place and place in (main, root):
            continue
        for destination in (root, slot):
            require(not any(destination.is_relative_to(other) or other.is_relative_to(destination)
                            for other in (listed, place)), "Task path or IDE slot overlaps another worktree")
    if args.external or (external and (creating or action in ("attach", "link"))):
        require(external and args.external and directory(args.external) / args.name / main.name == root,
                "Expected the exact host worktree path")
    if creating:
        require(not head or head == args.base, "New worktree must start at the expected base")
        require(not exists(slot), "Occupied task slot")
        if action == "parent":
            require(external and not exists(root.parent), "Expected an absent external task parent")
        else:
            directory(root.parent)
            require(not exists(root), "Occupied worktree destination")
        require(all(place not in (root, slot) and f"branch refs/heads/{branch}" not in row
                    for place, row in rows), "Task already registered")
        ref = Path("refs/heads") / branch
        for existing in line(main, "for-each-ref", "--format=%(refname)", "refs/heads").splitlines():
            require(not (ref.is_relative_to(existing) or Path(existing).is_relative_to(ref)),
                    "Task branch already exists or conflicts")
        return

    commit(main, head)
    if action == "unlink":
        directory(root.parent)
        require(external and not exists(root) and all(place != root and f"branch refs/heads/{branch}" not in row
                                                      for place, row in rows), "Worktree still present or registered")
        require(line(main, "rev-parse", "--verify", f"refs/heads/{branch}") == head
                and link_identity(slot, root) == args.link_id, "Link or task branch changed after removal")
        return

    row = linked(main, rows, root, branch, head)
    if action in ("link", "attach"):
        require(external and head == args.base, "Check the newly assigned external worktree at its base")
    token = None
    if external:
        if exists(slot):
            token = link_identity(slot, root)
            require(slot.samefile(root), "IDE link no longer reaches the task")
        else:
            require(action in ("attach", "link", "release"), "Missing IDE link")
    if action == "deliver":
        delivery(main, root, args.base, head)
    if action == "release":
        require(not any(item.startswith("locked") for item in row), "Worktree is locked")
        check_release(root)
        return token


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=["parent", "add", "attach", "link", "ready", "deliver", "release", "unlink"])
    for field in ("main", "base", "name", "root", "branch"):
        parser.add_argument("--" + field, required=True)
    parser.add_argument("--head", help="full assigned HEAD, required after creation")
    parser.add_argument("--external", help="approved host directory containing task directories")
    parser.add_argument("--link-id", help="identity from the successful release check")
    try:
        identity = check(parser.parse_args())
    except (OSError, ValueError, RuntimeError, subprocess.CalledProcessError) as error:
        sys.exit(f"Worktree check stopped: {error}")
    print("Worktree inputs match. Recheck authority and exclusive access before acting.")
    if identity:
        print(f"Link ID {identity}")


if __name__ == "__main__":
    main()
