"""Verify a native maintainer assignment offline. Never launch agents or run candidate tools."""

import argparse
import os
from pathlib import Path
import re
import runpy
import subprocess
import sys
from types import SimpleNamespace


# The planner inspects this guard and its siblings at the approved source before invocation.
GUARD = Path(__file__)
TRUSTED = GUARD.parents[1]
if GUARD != GUARD.resolve() or GUARD != TRUSTED / "tools/check-maintainer-assignment.py":
    raise SystemExit("Use the approved physical guard path")
CHECKOUT = TRUSTED / "tools/maintainer_checkout.py"
if CHECKOUT.is_symlink() or not CHECKOUT.is_file():
    raise SystemExit("Expected the approved local worktree checker")


def load_checkout(pin):
    """Check the sibling before loading it. The caller must independently trust the guard and pin."""
    if not re.fullmatch(r"[a-f0-9]{40}|[a-f0-9]{64}", pin):
        raise ValueError("Expected the full local commit ID for trusted controls")
    # Ignore ambient Git overrides for this bootstrap read. The shared check then rejects redirection.
    clean = {key: value for key, value in os.environ.items() if not key.startswith("GIT_")}
    clean.update(GIT_CONFIG_GLOBAL=os.devnull, GIT_CONFIG_NOSYSTEM="1")
    approved = subprocess.check_output(
        ["git", "--no-pager", "--no-optional-locks", "--no-replace-objects", "--no-lazy-fetch",
         "-c", "core.fsmonitor=false", "cat-file", "blob", f"{pin}:tools/{CHECKOUT.name}"],
        cwd=TRUSTED, env=clean)
    if CHECKOUT.read_bytes() != approved:
        raise ValueError("Worktree checker differs from the trusted controls")
    return SimpleNamespace(**runpy.run_path(str(CHECKOUT)))


def pinned(root, pin, relative):
    file = root / relative
    work.directory(file.parent)
    raw = work.regular(file).read_bytes()
    record = work.git(root, "ls-tree", "-z", pin, "--", relative)
    work.require(record.startswith((b"100644 blob ", b"100755 blob "))
                 and raw == work.git(root, "cat-file", "blob", f"{pin}:{relative}"),
                 f"{relative} differs from the assigned commit")
    return raw


def controls(main, rows, pin):
    """The control checkout and current policy tip may differ."""
    if TRUSTED == main:
        work.check_head(main, "main", pin)
    else:
        branch = work.line(TRUSTED, "symbolic-ref", "--short", "HEAD")
        work.linked(main, rows, TRUSTED, branch, pin)
    for tool in (GUARD.name, CHECKOUT.name, "check-codex-roles.py"):
        pinned(TRUSTED, pin, f"tools/{tool}")
    return SimpleNamespace(**runpy.run_path(str(TRUSTED / "tools/check-codex-roles.py")))


def pinned_profiles(root, pin, expected):
    # A local deletion must not conceal a committed launch profile or retired CLI role.
    entries = work.fields(work.git(root, "ls-tree", "-rz", "--name-only", pin, "--", ".codex/agents",
                                   ".codex/roles", ".codex/run-role.py", ".codex/role-defaults.toml"))
    profiles = {name for name in entries if name.endswith(".toml") or name == ".codex/run-role.py"}
    work.require(profiles == expected, f"Unexpected committed profile inventory at {pin}")


def evidence(main, pin):
    """Require local commits, trees and blobs without running anything from them."""
    work.commit(main, pin)
    entries = work.git(main, "ls-tree", "-rz", pin).split(b"\0")
    objects = set()
    for entry in filter(None, entries):
        _, kind, oid = entry.split(b"\t", 1)[0].split()
        work.require(kind == b"blob", "Check external evidence separately")
        objects.add(oid)
    result = subprocess.check_output([*work.GIT, "cat-file", "--batch-check=%(objecttype)"],
                                     input=b"".join(oid + b"\n" for oid in objects), cwd=main)
    work.require(result.splitlines() == [b"blob"] * len(objects), "Review evidence is incomplete")


def check(args):
    main, rows = work.primary(args.main, args.base)
    root = work.directory(args.root)
    work.require(Path.cwd() == root, "Start in the assigned physical checkout")
    roles = controls(main, rows, args.controls)
    instructions = ("AGENTS.md", "CODEX.md", "CODEX_GENERAL.md")
    for relative in instructions:
        pinned(main, args.base, relative)
    work.require(args.role in roles.TIERED and args.model == roles.MODEL and args.effort == roles.TIERED[args.role],
                 "Unexpected maintainer role, model or effort")
    writer = args.kind == "build"
    work.require(writer == args.role.startswith("builder-"), "Wrong role for this assignment")
    if root == main:
        work.require(not writer and not args.name and not args.external, "Primary assignments are read-only")
        work.require(args.branch == "main" and args.head == args.base, "Wrong primary branch or HEAD")
    else:
        args.action = "ready"
        work.check(args)

    # Bind the actual checkout files to their own commit and to the approved launch source.
    expected = {f".codex/agents/{name}.toml" for name in roles.TIERED}
    pinned_profiles(TRUSTED, args.controls, expected)
    pinned_profiles(root, args.head, expected)
    files = [".codex/config.toml", *sorted(expected)]
    if not writer:
        files.extend(instructions)
    for relative in files:
        approved = pinned(TRUSTED, args.controls, relative)
        work.require(pinned(root, args.head, relative) == approved,
                     f"{relative} differs from the trusted controls")

    if args.kind in ("batch", "correction"):
        work.require(args.parent and args.candidate, "Supply the immediate parent and candidate")
        work.require(args.candidate not in (args.controls, args.head), "Review from separate trusted controls")
        evidence(main, args.parent)
        evidence(main, args.candidate)
        parents = work.git(main, "cat-file", "commit", args.candidate).split(b"\n\n", 1)[0].splitlines()
        parents = [line[7:].decode("ascii") for line in parents if line.startswith(b"parent ")]
        work.require(parents and parents[0] == args.parent, "Wrong immediate parent")
        for extra in parents[1:]:
            evidence(main, extra)
            print(f"Check integration with additional parent {extra}")
    else:
        work.require(not args.parent and not args.candidate, "Only batch and correction reviews take a range")
    for pin in args.evidence:
        evidence(main, pin)
    work.check_head(main, "main", args.base)
    work.check_head(root, args.branch, args.head)
    roles.check(root, maintainer=True)


def main():
    global work
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("kind", choices=("build", "investigation", "proposal", "batch", "correction"))
    for name in ("main", "base", "controls", "root", "branch", "head", "role", "model", "effort"):
        parser.add_argument("--" + name, required=True)
    parser.add_argument("--name", help="task name for a linked checkout")
    parser.add_argument("--external", help="approved Desktop worktree parent")
    parser.add_argument("--parent")
    parser.add_argument("--candidate")
    parser.add_argument("--evidence", action="append", default=[], help="additional local evidence commit")
    try:
        args = parser.parse_args()
        work = load_checkout(args.controls)
        check(args)
    except (OSError, ValueError, RuntimeError, subprocess.CalledProcessError) as error:
        sys.exit(f"Assignment check stopped: {error}")
    print("Assignment inputs match. Verify approval, current limits and effective runtime settings separately.")


if __name__ == "__main__":
    main()
