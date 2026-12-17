"""Check a trusted installed native assignment offline. A pass grants no permission."""

import os
from pathlib import Path
import subprocess
import sys
import tomllib


# Keep in step with the distributed profiles. The maintainer tests exercise each pair.
EFFORT = {
    "builder-routine": "low",
    "builder-standard": "medium",
    "builder-difficult": "high",
    "reviewer-routine": "low",
    "reviewer-standard": "medium",
    "reviewer-difficult": "xhigh",
    "architecture-designer": "xhigh",
    "consulting-architect": "xhigh",
}


def git(*args):
    return subprocess.check_output(
        ["git", "--no-lazy-fetch", "--no-optional-locks", "--no-replace-objects", *args],
        stderr=subprocess.PIPE,
    )


def line(*args):
    return os.fsdecode(git(*args)).removesuffix("\n")


def check(mode, owner, role, branch, expected_root, head):
    if mode not in ("delegated", "supervised") or owner not in ("planner", "architect"):
        raise SystemExit("Expected the adopted writer mode and a main coordinator.")
    if role not in EFFORT:
        raise SystemExit("Unknown native role.")
    if role.startswith("builder-") and mode == "supervised":
        raise SystemExit("Builders are suspended.")
    if role == "consulting-architect" and (mode, owner) != ("supervised", "planner"):
        raise SystemExit("Only a supervised Planner can commission an Architect.")

    root = Path.cwd()
    if expected_root != str(root) or any(k in os.environ for k in (
        "GIT_DIR", "GIT_WORK_TREE", "GIT_COMMON_DIR", "GIT_INDEX_FILE", "GIT_OBJECT_DIRECTORY"
    )):
        raise SystemExit("Use the exact assigned physical root and unredirected Git environment.")
    if (root / ".codex").is_symlink() or Path(__file__).resolve() != root / ".codex/check-assignment.py":
        raise SystemExit("Use the trusted guard in the assigned checkout.")
    private = Path(line("rev-parse", "--absolute-git-dir"))
    common = Path(line("rev-parse", "--path-format=absolute", "--git-common-dir"))
    if (private.samefile(common) or (root / ".git").is_symlink() or not (root / ".git").is_file()
            or line("rev-parse", "--show-toplevel") != expected_root
            or line("symbolic-ref", "--quiet", "HEAD") != f"refs/heads/{branch}"
            or line("rev-parse", "--verify", "HEAD^{commit}") != head):
        raise SystemExit("Expected a linked worktree, exact assigned branch and full HEAD.")

    # A copied .git file can report the expected HEAD and top level while still
    # sharing a different worktree's index. Check Git's registration as well.
    registration = [os.fsencode(f"worktree {expected_root}"), os.fsencode(f"HEAD {head}"),
                    os.fsencode(f"branch refs/heads/{branch}")]
    records = git("worktree", "list", "--porcelain", "-z").split(b"\0\0")
    # A backup can retain an identical backlink and common directory.
    # Require the active slot and exactly one row for this physical root,
    # including aliases or conflicting registrations with a different HEAD.
    registry = common.resolve(strict=True) / "worktrees"
    assigned = []
    for record in records:
        if not record:
            continue
        fields = record.split(b"\0", 3)[:3]
        checkout = os.fsdecode(fields[0].removeprefix(b"worktree "))
        if (private / checkout).resolve() == root:
            assigned.append(fields)
    if private.resolve(strict=True).parent != registry or assigned != [registration]:
        raise SystemExit("Expected the registered linked worktree for this assignment.")

    # Two registered worktrees can have the same branch and HEAD. Bind the
    # actual private directory (and index) to this checkout as well as its row.
    backlink = private / "gitdir"
    if backlink.is_symlink() or not backlink.is_file():
        raise SystemExit("Expected a regular linked worktree backlink.")
    target = os.fsdecode(backlink.read_bytes().rstrip(b"\r\n"))
    # Git registers the containing directory. Following a final symlink
    # could accept a different checkout whose .git points at this file.
    if os.path.basename(target) != ".git" or (private / target).parent.resolve(strict=True) != root:
        raise SystemExit("Expected the registered linked worktree for this assignment.")

    relative = f".codex/agents/{role}.toml"
    path = root / relative
    if path.parent.is_symlink() or path.is_symlink() or not path.is_file():
        raise SystemExit("Expected a regular local native profile.")
    raw = path.read_bytes()
    if raw != git("cat-file", "blob", f"{head}:{relative}"):
        raise SystemExit("Native profile differs from the assigned commit.")
    data = tomllib.loads(raw.decode("utf-8"))
    settings = {"name": role, "model": "gpt-6.3-astra", "model_reasoning_effort": EFFORT[role]}
    fields = {"description", "developer_instructions"}
    if data.keys() != settings.keys() | fields or any(data[k] != v for k, v in settings.items()):
        raise SystemExit("Unexpected native profile fields, model, name or effort.")
    if not all(isinstance(data[k], str) and data[k].strip() for k in fields):
        raise SystemExit("Expected nonempty profile description and instructions.")


if __name__ == "__main__":
    if len(sys.argv) != 7:
        raise SystemExit("Usage: check-assignment.py MODE COORDINATOR ROLE BRANCH ABSOLUTE_ROOT FULL_HEAD")
    try:
        check(*sys.argv[1:])
    except (OSError, ValueError, RuntimeError, subprocess.CalledProcessError) as error:
        raise SystemExit(f"Cannot verify native assignment: {error}") from None
    print("Assignment inputs match. Check release, authority and effective permissions separately.")
