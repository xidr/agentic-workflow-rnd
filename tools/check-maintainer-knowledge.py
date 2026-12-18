"""Check maintainer navigation and decision records in a local commit or the Git index."""

import argparse
from datetime import date
from functools import cache
import os
from pathlib import Path, PurePosixPath
import posixpath
import re
import runpy
import subprocess
import sys
from types import SimpleNamespace
from urllib.parse import unquote, urlsplit


def sibling(name):
    """Use only the planner's inspected scripts, even when examining an older revision."""
    source = Path(__file__).with_name(name)
    if source.resolve() != source or not source.is_file():
        raise ValueError(f"Expected a local regular file at {source}")
    return SimpleNamespace(**runpy.run_path(str(source)))


work = sibling("maintainer_checkout.py")
markup = sibling("markdown_routes.py")
STARTS = ("AGENTS.md", "knowledge/INDEX.md")
DECISIONS = "knowledge/decisions/"
INDEX = DECISIONS + "INDEX.md"
PLAN = "PLAN.md"


def entries(root, pin):
    """Yield the actual snapshot, including empty files but excluding intent-to-add entries."""
    if pin is not None:
        work.commit(root, pin)
        for entry in work.fields(work.git(root, "ls-tree", "-rz", "--full-tree", pin)):
            header, name = entry.split("\t", 1)
            mode, _, oid = header.split()
            yield name, mode, oid
        return

    # Against an empty tree every staged path is an addition. A stage-zero ls-files
    # entry alone can also mean "git add -N", whose empty blob would not be committed.
    empty = work.line(root, "hash-object", "-t", "tree", os.devnull)
    raw = work.git(root, "diff", "--cached", "--ita-invisible-in-index", "--raw", "--no-abbrev",
                   "--no-ext-diff", "--no-textconv", "--no-renames", "-z", empty, "--")
    fields = iter(work.fields(raw))
    for header, name in zip(fields, fields, strict=True):
        _, mode, _, oid, change = header.split()
        if change != "A":
            raise ValueError(f"{name}: resolve the index conflict first")
        yield name, mode, oid


def inventory(root, pin):
    """Read tracked names and object IDs only. Never resolve a Markdown path on disk."""
    work.clean_environment()
    if work.line(root, "rev-parse", "--show-toplevel") != str(root):
        raise ValueError("Run from the physical repository root")
    blobs = {}
    for name, mode, oid in entries(root, pin):
        if name.startswith(".worktree/"):
            continue
        if mode in {"100644", "100755"}:
            blobs[name] = oid
        elif name.lower().endswith(".md") and not name.startswith("templates/"):
            raise ValueError(f"{name}: expected regular Markdown")
    return blobs


def metadata(path, source):
    match = re.fullmatch(DECISIONS + r"(\d{4}-\d\d-\d\d)-[a-z0-9]+(?:-[a-z0-9]+)*\.md", path)
    header = re.match(r"\A---[ \t]*\n(.*?)^---[ \t]*(?:\n|\Z)", source, re.M | re.S)
    if not match or not header:
        raise ValueError(f"{path}: expected a dated decision filename and frontmatter")
    fields = {}
    for line in header[1].splitlines():
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        pair = re.fullmatch(r"([a-z][a-z0-9_-]*):(?:[ \t]+(.*))?", line)
        if not pair or pair[1] in fields:
            raise ValueError(f"{path}: malformed or duplicate field {line!r}")
        fields[pair[1]] = markup.field_value(pair[1], pair[2] or "")
    try:
        if date.fromisoformat(fields.get("date", "")).isoformat() != match[1] or fields["date"] != match[1]:
            raise ValueError
    except ValueError:
        raise ValueError(f"{path}: expected a real YYYY-MM-DD date matching the filename") from None
    status = fields.get("status")
    if not fields.get("title") or status not in {"proposed", "accepted", "replaced", "replaced in part"}:
        raise ValueError(f"{path}: expected a title and recognized status")
    return status


def relative(path, raw):
    url = urlsplit(raw)
    if url.scheme or url.netloc or url.path.startswith("/"):
        return None
    name = unquote(url.path, errors="strict")
    target = posixpath.normpath(posixpath.join(posixpath.dirname(path), name)) if name else path
    if (target.startswith(("/", "../")) or target == ".." or "\\" in name
            or re.search(r"[\x00-\x1f]", name) or re.search(r"%(?![\da-fA-F]{2})", raw)):
        raise ValueError(f"{path}: invalid relative link {raw}")
    return target, name.endswith("/"), unquote(url.fragment, errors="strict")


def check(root, pin):
    blobs = inventory(root, pin)
    directories = {str(d) for path in blobs for d in PurePosixPath(path).parents}
    pages = {p for p in blobs if p.lower().endswith(".md") and not p.startswith("templates/")}
    for start in (*STARTS, INDEX):
        if start not in pages:
            raise ValueError(f"Missing entry point {start}")
    records = {p for p in pages if p.startswith(DECISIONS) and p != INDEX}

    @cache
    def source(path):
        return work.git(root, "cat-file", "blob", blobs[path]).decode("utf-8").replace("\r\n", "\n")

    @cache
    def headings(path):
        return markup.fragments(path, source(path))

    @cache
    def verify_blob(path):
        # Even a plain file link must have its object available locally.
        if work.line(root, "cat-file", "-t", blobs[path]) != "blob":
            raise ValueError(f"{path}: expected a blob")

    def destinations(path, text):
        if re.search(r"^ {0,3}\[[^\]\n]+\]:", text, re.M):
            raise ValueError(f"{path}: use inline destinations instead of reference definitions")
        for raw, label in markup.links(path, text):
            link = relative(path, raw)
            if link is None:
                continue
            target, directory, fragment = link
            if (target not in (directories if directory else blobs)
                    or (target == PLAN and path != PLAN)):
                raise ValueError(f"{path}: missing or excluded destination {raw}")
            if not directory and target not in pages:
                verify_blob(target)
            if fragment and (directory or not target.lower().endswith(".md") or fragment not in headings(target)):
                raise ValueError(f"{path}: missing heading {raw}")
            if label and target in pages:
                yield target

    # Check the disposable plan's own links but never let it register permanent guidance.
    text = {p: markup.navigation_text(p, source(p)) for p in sorted(pages)}
    edges = {p: set(destinations(p, body)) for p, body in text.items()}
    missing = records - edges[INDEX]
    if missing:
        raise ValueError(f"{INDEX}: missing direct decision links {sorted(missing)}")
    statuses = {p: metadata(p, source(p)) for p in sorted(records)}
    replaced = 0
    for path, status in statuses.items():
        if status.startswith("replaced"):
            pattern = r"^ {0,3}## +Decision(?: +#+)?[ \t]*\n(.*?)(?=^ {0,3}#{1,2}(?:[ \t]+|$)|\Z)"
            section = re.search(pattern, text[path], re.M | re.S)
            candidates = set(destinations(path, section[1])) if section else set()
            if not any(statuses[p] != "proposed" for p in (candidates & records) - {path}):
                raise ValueError(f"{path}: missing possible successor link in Decision")
            replaced += 1

    pages.discard(PLAN)
    gaps = []
    for entry in STARTS:
        seen = {entry}
        pending = [entry]
        while pending:
            new = edges[pending.pop()] - seen
            seen.update(new)
            pending.extend(new)
        if pages - seen:
            gaps.append(f"{entry}: unreachable pages {sorted(pages - seen)}")
    if gaps:
        raise ValueError("\n".join(gaps))
    print(f"PASS {pin or 'index'}: {len(pages)} maintainer pages from each start, "
          f"{len(records)} directly indexed decisions. Review the meaning of {replaced} replacement records.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--commit", help="full local commit ID")
    mode.add_argument("--index", action="store_true", help="staged files only")
    args = parser.parse_args()
    try:
        check(Path.cwd(), args.commit)
    except (AssertionError, OSError, ValueError, subprocess.CalledProcessError) as error:
        sys.exit(f"FAIL {error}")
