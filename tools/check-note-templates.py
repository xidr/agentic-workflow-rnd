"""Exercise the trusted Foundry authoring and checkout checks in disposable copies."""

import argparse
from datetime import date
import inspect
import os
from pathlib import Path
import re
import runpy
import shutil
import subprocess
import sys
from types import SimpleNamespace
from urllib.parse import unquote, urlsplit

# Use the inspected source directly. A package or cached import can shadow it.
producer = Path(__file__).with_name("stage_foundry.py")
if producer.parent.is_symlink() or producer.is_symlink() or not producer.is_file():
    raise SystemExit("Expected a local regular assembler.")
stage = SimpleNamespace(**runpy.run_path(str(producer)))


def procedure_field(key, raw):
    """Read the simple single-line fields used by shared guides."""
    value = raw.strip()
    if key != "tags":
        quoted = re.fullmatch(r"""(?:"([^"]*)"|'([^']*)')(?:\s+#.*)?""", value)
        if quoted:
            # Whitespace inside quotes belongs to the field, including dates and status.
            content = quoted[1] or quoted[2] or ""
            return content if content.strip() else ""
    plain = re.split(r"(?:^|\s)#", value, maxsplit=1)[0].strip()
    return "" if plain.lower() in {"null", "~"} else plain


def without_blocks(name, body):
    """Exclude fenced examples and HTML comment blocks before scanning inline markup."""
    lines = []
    fence = None
    block_comment = False
    for line in body.splitlines():
        # A line-leading HTML comment hides the rest of its closing line as well.
        if block_comment or (not fence and re.match(r" {0,3}<!--", line)):
            block_comment = "-->" not in line
            lines.append("")
            continue
        if fence:
            if re.fullmatch(r" {0,3}" + fence + r"+[ \t]*", line):
                fence = None
            continue
        marker = re.match(r" {0,3}(`{3,}|~{3,})", line)
        if marker:
            fence = marker[1]
        else:
            lines.append(line)
    if fence:
        raise AssertionError(f"{name}: unterminated code fence")
    return "\n".join(lines)


inline_comment = r"<!--.*?(?:-->|\Z)"


def visible_prose(text):
    # Tabs are blank for content checks but cannot supply a literal space in a heading or marker.
    return re.sub(inline_comment, "\t", text, flags=re.S)


def check_shared_procedures(vault):
    """Check only the supplied format, before adding package or project notes."""
    template = vault / "templates/how-to.md"
    headings = ["When to use", "Steps", "Check it worked", "If it goes wrong"]
    for path in [template, *sorted((vault / "how-to").rglob("*.md"))]:
        name = path.relative_to(vault)
        text = path.read_text(encoding="utf-8")
        header = re.match(r"\A---\n(.*?)^---\n", text, re.M | re.S)
        if not header:
            raise AssertionError(f"{name}: expected frontmatter")
        pairs = re.findall(r"^([a-z_]+):[ \t]*(.*)$", header[1], re.M)
        fields = {k: procedure_field(k, v) for k, v in pairs}
        required = ("title", "updated", "tags", "status", "source")
        if len(pairs) != len(fields) or not all(fields.get(k) for k in required):
            raise AssertionError(f"{name}: missing or duplicate procedure fields")
        if fields["status"] != "draft" or "verified" in fields:
            raise AssertionError(f"{name}: expected a draft without project verification")
        if not re.fullmatch(r"\[procedure(?:, *[a-z0-9_-]+)+\]", fields["tags"]):
            raise AssertionError(f"{name}: expected procedure and subject tags")
        if path == template:
            if fields.get("created") != "YYYY-MM-DD" or fields["updated"] != "YYYY-MM-DD":
                raise AssertionError(f"{name}: expected date placeholders")
        else:
            # The original delivery guides have no documented creation date.
            for field in ("updated", "created"):
                if field == "created" and field not in fields:
                    continue
                try:
                    if date.fromisoformat(fields[field]).isoformat() != fields[field]:
                        raise ValueError
                except ValueError:
                    raise AssertionError(f"{name}: expected YYYY-MM-DD for {field}") from None

        body = visible_prose(without_blocks(name, text[header.end():]))
        if re.findall(r"^# (.+)$", body, re.M) != [fields["title"]]:
            raise AssertionError(f"{name}: title must match the one action heading")
        parts = re.split(r"^## (.+)$", body, flags=re.M)
        if parts[1::2] != headings or not all(s.strip() for s in parts[2::2]):
            raise AssertionError(f"{name}: expected nonempty sections {headings}")
        sections = dict(zip(parts[1::2], parts[2::2]))
        if not re.search(r"^TODO: unverified\b", sections["Check it worked"], re.M):
            raise AssertionError(f"{name}: mark project verification pending")


def exercise_procedure_format(vault):
    check_shared_procedures(vault)
    guide = vault / "how-to/format-probe.md"
    valid = """---
title: 'Check a fixture'
created: 2026-01-02
updated: 2026-01-02
tags: [procedure, testing]
status: 'draft' # pending
source: "Test #1"
---
# Check a fixture
## When to use
During setup.
## Steps
1. Run the check.
~~~text
## Example
~~~
## Check it worked
TODO: unverified
Expect success.
## If it goes wrong
Check the fixture.
"""
    with guide.open('x') as out:
        out.write(valid)
    check_shared_procedures(vault)
    for old, new in (('"Test #1"', "# add later"), ('"Test #1"', "null"),
                     ("'draft'", "' draft '"), ("updated: 2026-01-02", 'updated: "2026-01-02 "'),
                     (", testing", ",  "), ("## Steps", "#<!-- old --># Steps"),
                     ("## Steps", "<!-- old -->## Steps"),
                     ("## Steps", "##<!-- old -->Steps"),
                     ("When to use", "When<!-- old -->to use"),
                     ("TODO: unverified", "TODO:<!-- old -->unverified"),
                     ("TODO: unverified", "TODO: un<!--\n-->verified"),
                     ("During setup.", "<!-- hidden -->"),
                     ("TODO: unverified", "<!-- TODO: unverified -->"),
                     ("~~~text", "~~~~text")):
        guide.write_text(valid.replace(old, new))
        try:
            check_shared_procedures(vault)
        except AssertionError as error:
            if guide.name not in str(error):
                raise
        else:
            raise AssertionError(f"accepted malformed guide with {new!r}")
    guide.unlink()


def page_body(path):
    text = path.read_text(encoding="utf-8")
    text = re.sub(r"\A---[ \t]*\n.*?^---[ \t]*(?:\n|\Z)", "", text, count=1, flags=re.M | re.S)
    return without_blocks(path, text.expandtabs(4))


def navigation_text(path):
    # Shipped notes reserve four-space indentation for code. Keep code-formatted
    # link labels visible, but never follow a link demonstrated inside a code span.
    indented = r"^ {4}[^\n]*"
    span = r"(?<!`)(`+)(?!`)(?:(?!\n[ \t]*\n).)*?(?<!`)\1(?!`)"

    def visible(match):
        if match[1] is None:
            return "\t" if match[0].startswith("<!--") else ""
        width = len(match[1])
        return "CODE" if match[0][width:-width].strip() else " "

    # Read in order. A comment can end on an indented line, and a code example
    # can contain a literal comment opener.
    return re.sub("|".join((indented, span, inline_comment)), visible, page_body(path), flags=re.M | re.S)


# Match the standalone authoring check. The stage also checks headings and non-note files.
inline_link = re.compile(
    r'(\\*)(!?)\[((?:[^\[\]\\]|\\.|\[[^\[\]]*\])*)\]\([ \t]*'
    r'(<[^<>]+>|(?:[^<>()\s\\]|\\.|\([^()]*\))+)'
    r"""(?:[ \t]+(?:"(?:[^"\\]|\\.)*"|'(?:[^'\\]|\\.)*'|\((?:[^()\\]|\\.)*\)))?[ \t]*\)"""
)

def links(path, text):
    """Read single-line links with plain or angle-bracketed paths and optional titles."""
    for line in text.splitlines():
        if "](" not in line:
            continue
        # A literal escaped closing bracket cannot end a link label.
        if re.search(r"(?<!\\)(?:\\\\)*\]\(", inline_link.sub("", line)):
            raise AssertionError(f"{path}: unsupported inline link, check syntax and URL encoding")
        for escapes, image, label, target in inline_link.findall(line):
            if len(escapes) % 2:
                if not image:
                    continue  # An escaped opening bracket is literal text.
                image = ""  # An escaped exclamation mark leaves an ordinary link.
            yield target.strip("<>"), "" if image else label.strip()


def require_link(source, target, label=None):
    destinations = {raw for raw, title in links(source, navigation_text(source))
                    if title and (label is None or title == label)}
    if target not in destinations or (label and destinations != {target}):
        raise AssertionError(f"{source}: expected direct link to {target} for {label or 'navigation'}")
    if not (source.parent / unquote(urlsplit(target).path)).is_file():
        raise AssertionError(f"{source}: expected direct link to {target}, missing file")


def heading_offsets(text):
    """Map each supplied ATX fragment to the end of its heading, including duplicate titles."""
    offsets = {}
    for heading in re.finditer(r"^ {0,3}#{1,6}[ \t]+(.+?)(?:[ \t]+#+)?[ \t]*$", text, re.M):
        base = re.sub(r"[^\w -]", "", heading[1].strip().lower()).replace(" ", "-")
        anchor = base
        suffix = 0
        while anchor in offsets:
            suffix += 1
            anchor = f"{base}-{suffix}"
        offsets[anchor] = heading.end()
    return offsets


def check_navigation(root):
    """Check shipped destinations and walk the graph separately from each entry point."""
    root = root.resolve()
    pages = {p: navigation_text(p) for p in sorted(root.rglob("*.md"))}
    headings = {p: heading_offsets(text) for p, text in pages.items()}
    edges = {p: set() for p in pages}
    for path, text in pages.items():
        for raw, label in links(path, text):
            url = urlsplit(raw)
            if url.scheme or url.netloc:
                continue
            relative = unquote(url.path)
            target = (path.parent / relative).resolve() if relative else path
            if relative.startswith("/") or not target.is_relative_to(root):
                raise AssertionError(f"{path}: link outside stage {raw}")
            exists = target.is_dir() if relative.endswith("/") else target.is_file()
            if not exists or (target.suffix.lower() == ".md" and target not in pages):
                raise AssertionError(f"{path}: missing target {raw}")
            if url.fragment and unquote(url.fragment) not in headings.get(target, ()):
                raise AssertionError(f"{path}: missing heading {raw}")
            if label and target in pages:
                edges[path].add(target)

    for entry in (root / "AGENTS.md", root / "knowledge base/INDEX.md"):
        if entry not in pages:
            raise AssertionError(f"missing entry point {entry}")
        reached = {entry}
        pending = [entry]
        while pending:
            new = edges[pending.pop()] - reached
            reached.update(new)
            pending.extend(new)
        missing = sorted(str(p.relative_to(root)) for p in pages.keys() - reached)
        if missing:
            raise AssertionError(f"{entry}: unreachable pages {missing}")


def check_coordination(root):
    """Require the short recovery, delegation and design routes in every fresh layout."""
    consult = "knowledge%20base/how-to/architecture/consult-an-architect.md"
    for entry, targets in (
        ("AGENTS.md", ("knowledge%20base/how-to/refresh-and-recover.md",
                       "knowledge%20base/how-to/coordinate-an-assignment.md#activation", consult,
                       "knowledge%20base/how-to/coordinate-an-assignment.md#resolve-a-contract-gap",
                       "CODEX.md#delegation-approval", "CODEX.md#task-checkouts",
                       "CODEX.md#link-an-external-worktree")),
        ("CODEX_PLANNER.md", ("CODEX.md#task-checkouts", consult + "#choose-the-route",
                              consult + "#reconcile-levels-14")),
        ("CODEX_ARCHITECT.md", ("CODEX.md#task-checkouts", consult, consult + "#reconcile-levels-14",
                               "knowledge%20base/how-to/coordinate-an-assignment.md#handle-a-user-relay")),
        ("CODEX.md", ("CODEX_ARCHITECT.md", "CODEX_PLANNER.md", ".codex/agents/architecture-designer.toml",
                      ".codex/agents/consulting-architect.toml", ".codex/check-assignment.py",
                      consult + "#check-the-grant", consult + "#work-during-a-consultation")),
        ("knowledge base/how-to/architecture/consult-an-architect.md", (
            "../coordinate-an-assignment.md#handle-a-user-relay",
            "../refresh-and-recover.md#recover-a-consultation", "run-the-architect.md#architect-prompt",
            "resolve-a-planner-architecture-question.md#return-message", "review-architecture-design.md",
            "../coordinate-an-assignment.md#verify-the-committed-record",
            "../../../CODEX.md#review-safeguards")),
        ("knowledge base/how-to/coordinate-an-assignment.md", (
            "deploy-to-live.md#switch-coordination-workflows", "architecture/consult-an-architect.md#publish-the-contract")),
        ("knowledge base/INDEX.md", ("how-to/refresh-and-recover.md",
                                     "how-to/architecture/consult-an-architect.md",
                                     "how-to/refresh-and-recover.md#recover-a-consultation",
                                     "how-to/coordinate-an-assignment.md#choose-the-next-action",
                                     "how-to/coordinate-an-assignment.md#resolve-a-contract-gap",
                                     "how-to/work-as-a-planner.md", "how-to/architecture/work-as-an-architect.md")),
    ):
        for target in targets:
            require_link(root / entry, target)
    # A link elsewhere on the page cannot guide someone entering at these headings.
    for entry, anchor, target in (
        ("CODEX.md", "link-an-external-worktree", "#before-each-setup-write"),
        ("knowledge base/how-to/refresh-and-recover.md", "recover-a-consultation",
         "coordinate-an-assignment.md#handle-a-user-relay"),
    ):
        guide = root / entry
        text = navigation_text(guide)
        headings = heading_offsets(text)
        if anchor not in headings:
            raise AssertionError(f"{guide}: missing section {anchor}")
        section = re.split(r"^ {0,3}#{1,3}[ \t]+", text[headings[anchor]:], maxsplit=1, flags=re.M)[0]
        if not any(raw == target and title for raw, title in links(guide, section)):
            raise AssertionError(f"{guide}#{anchor}: expected direct link to {target}")


def exercise_checkout_paths(package):
    """Run the read-only path check separately from project-specific exclusion decisions."""
    guide = (package / "CODEX.md").read_text()
    marker = """python3 -I - "$parent" "$name" "$use" "${root-}" <<'CHECK_SLOT'\n"""
    if guide.count(marker) != 1:
        raise AssertionError(f"{package.name}: missing checkout path command")
    script = guide.split(marker)[1].split("\nCHECK_SLOT\n")[0]
    with stage.temporary_directory() as temp:
        scratch = Path(temp).resolve()
        target = scratch / "external"
        target.mkdir()
        parent = scratch / ".worktree"
        slot = parent / "local"

        def check(expected, *, directory=parent, name="local", use="new"):
            result = subprocess.run([sys.executable, "-I", "-", str(directory), name, use, str(target)],
                                    cwd=scratch, input=script, text=True, capture_output=True, timeout=10)
            success = expected in {"free", "directory", "matching link"}
            if (result.returncode != int(not success)
                    or (result.stdout if success else result.stderr).strip() != expected):
                raise AssertionError(f"{package.name}: expected {expected}, got {result}")

        check("free")
        if parent.exists():
            raise AssertionError("path check created the parent")
        check("Check the absolute parent and intended use", directory=Path("relative"))
        check("Check the absolute parent and intended use", directory=parent / ".." / "other")
        check("Check the absolute parent and intended use", use="unknown")
        for name in ("", ".", "..", "/absolute", "a/b", r"a\b", "C:local"):
            check("Require one directory name", name=name)
        for dest in (target, scratch / "missing"):
            parent.symlink_to(dest, target_is_directory=True)
            check(f"Review parent {parent}")
            check(f"Review parent {parent}", directory=parent / "nested")
            parent.unlink()
        parent.write_text("local evidence\n")
        check(f"Review parent {parent}")
        parent.unlink()
        parent.mkdir()
        check("free")
        check("Missing assignment", use="assigned")
        check("free", use="link")
        slot.mkdir()
        check("Occupied slot")
        check("Occupied slot", use="link")
        check("directory", use="assigned")
        slot.rmdir()
        for destination, result in ((target, "matching link"), (scratch, "Conflicting link"),
                                    (scratch / "missing", "Unverified link")):
            slot.symlink_to(destination, target_is_directory=True)
            check("Occupied slot")
            check("Occupied slot", use="assigned")
            check(result, use="link")
            if not slot.is_symlink() or slot.readlink() != destination or any(target.iterdir()):
                raise AssertionError("path check changed an entry")
            slot.unlink()
    print(f"{package.name}: checkout checks passed")


def check_smoke(vault, kind):
    overview = vault / "topics" / kind / "_overview.md"
    checklist = vault / "how-to" / f"check-a-foundry-{kind}.md"
    require_link(overview, f"../../how-to/{checklist.name}")
    if not re.search(r"^1\. +\S", navigation_text(checklist), re.M):
        raise AssertionError(f"{checklist}: expected a smoke test step")
    live = "run-live-foundry-checks/run-live-foundry-checks.md"
    require_link(checklist, live + "#check-it-worked", label="live-check result table")
    require_link(checklist, live + "#compare-configurations")
    guide = checklist.parent / live
    text = navigation_text(guide)
    start = heading_offsets(text).get("check-it-worked")
    if start is None:
        raise AssertionError(f"{guide}: missing heading #check-it-worked")
    section = re.split(r"^ {0,3}#{1,2}[ \t]+", text[start:], maxsplit=1, flags=re.M)[0]
    header = (r"^\| Role and action \| Expected \| Observed \| Result \|\n"
              r"\|(?: *-{3,} *\|){4}\n")
    tables = list(re.finditer(header, section, re.M))
    if len(tables) != 1:
        raise AssertionError(f"{guide}: expected the live result table under Check it worked")

    # Count the supplied example's visible items and contiguous rows before
    # parsing them. An extra entry in a different format can change the meaning.
    items = re.findall(r"^ {0,3}(?:(?:[-+*]|\d+[.)])[ \t]+|\*\*).*$", section, re.M)
    rows = section[tables[0].end():].split("\n\n", 1)[0].splitlines()
    problem = f"{guide}: expected one result per setup for the same action"
    if len(items) != 2 or len(rows) != 2:
        raise AssertionError(problem)

    setups = [re.fullmatch(r"- \*\*(\w+)\*\* — (.+) (enabled|disabled)\.", line) for line in items]
    results = [re.fullmatch(r"\| (\w+) · ([^|]+) \|(?:[^|]+\|){3}", line) for line in rows]
    if (not all(setups + results) or len({entry[1] for entry in setups}) != 2
            or len({entry[2] for entry in setups}) != 1
            or {entry[3] for entry in setups} != {"enabled", "disabled"}
            or {entry[1] for entry in results} != {entry[1] for entry in setups}
            or len({entry[2] for entry in results}) != 1):
        raise AssertionError(problem)


def check_starters(vault):
    defaults = {"bug": "open", "decision": "proposed", "feature": "proposed", "how-to": "draft",
                "principle": "draft", "reference": "draft", "roadmap": "draft", "topic": "draft"}
    for name, default in defaults.items():
        path = vault / f"templates/{name}.md"
        header = re.match(r"\A---\n(.*?)^---\n", path.read_text(encoding="utf-8"), re.M | re.S)
        fields = header[1] if header else ""
        statuses = re.findall(r"^status:(.*)$", fields, re.M)
        if (len(statuses) != 1 or not statuses[0].startswith((" ", "\t"))
                or procedure_field("status", statuses[0]) != default
                or re.search(r"^verified:", fields, re.M)):
            raise AssertionError(f"{path}: expected status {default} without verified")


def reject_change(path, text, expected, check, *args):
    """Change one file in a disposable copy and require the intended diagnostic."""
    original = path.read_bytes()
    try:
        if text is None:
            path.unlink()
        else:
            path.write_text(text, encoding="utf-8")
        check(*args)
    except AssertionError as error:
        if expected not in str(error):
            raise
    else:
        raise AssertionError(f"{path}: expected rejection for {expected}")
    finally:
        path.write_bytes(original)


def exercise_navigation():
    with stage.temporary_directory() as temp:
        root = Path(temp) / "stage"
        vault = root / "knowledge base"
        vault.mkdir(parents=True)
        entry = root / "AGENTS.md"
        index = vault / "INDEX.md"
        (root.parent / "outside.md").write_text("# Sibling\n")
        for area, other in (("one", "two"), ("two", "one")):
            (vault / area).mkdir()
            (vault / area / "_overview.md").write_text(f"[Other](../{other}/_overview.md)\n")
        start = "# Start here\n[Self](#start-here)\n[Notes](knowledge%20base/INDEX.md#notes)\n"
        examples = ("    [Skip](missing.md)\n\n`\n[Skip](missing.md)\n`\n"
                    "`[Skip](missing.md)`\n<!-- [Skip](missing.md) -->\n"
                    "~~~md\n[Skip](missing.md)\n~~~\n")
        entry.write_text(start + "\n" + examples)
        back = "# Notes\n[Start](../AGENTS.md)\n"
        index.write_text(back + "[One](one/_overview.md)\n")
        check_navigation(root)
        for link, diagnostic in (("../outside.md", "outside stage"), ("#missing", "missing heading"),
                                 ("knowledge%20base/Index.md", "missing target"),
                                 ("knowledge%2520base/INDEX.md", "missing target"),
                                 ("knowledge%20base/INDEX.md#missing", "missing heading")):
            reject_change(entry, start + f"See <!-- sample --> [Probe]({link})", diagnostic, check_navigation, root)
        # A literal comment opener in code must not hide a later real link.
        for example in ("    <!--", "Use `<!--` here.", "~~~md\n<!--\n~~~"):
            for block in ("<!-- local -->", "<!-- local\n-->"):
                prefix = start + f"\n{example}\n\n{block}\n"
                reject_change(entry, prefix + "[Probe](#missing)", "missing heading", check_navigation, root)
                reject_change(entry, prefix + "[Old](moved.md)", "missing target", check_navigation, root)
        for indent in ("    ", "\t"):
            prefix = start + f"\nSee <!-- hidden\n{indent}-->\n\n"
            reject_change(entry, prefix + "[Probe](#missing)", "missing heading", check_navigation, root)
            reject_change(entry, prefix + "[Old](moved.md)", "missing target", check_navigation, root)
        reject_change(index, "# Notes\n[One](one/_overview.md)\n",
                      f"{index}: unreachable pages", check_navigation, root)
        for opening, closing in (("---  ", "---"), ("---", "---\t"), ("--- ", "---  ")):
            metadata = f'{opening}\nsource: [One](one/_overview.md "Hidden")\n{closing}\n'
            reject_change(index, metadata + back, "unreachable pages", check_navigation, root)
        for literal in ("`[One](one/_overview.md)`", r"\[One](one/_overview.md)", r"[One\](one/_overview.md)"):
            reject_change(index, back + literal, "unreachable pages", check_navigation, root)
        for link in (r"\\[One](one/_overview.md)", r"[One\\](one/_overview.md)",
                     '[One [B7]](one/_overview.md "Title")', "[One](<one/_overview.md> 'Title')",
                     "[One](one/_overview.md (Title))"):
            index.write_text(back + link)
            check_navigation(root)


def exercise_smoke(vault, kind):
    check_smoke(vault, kind)
    checklist = vault / "how-to" / f"check-a-foundry-{kind}.md"
    overview = vault / "topics" / kind / "_overview.md"
    route = f"../../how-to/{checklist.name}"
    hidden = overview.read_text().replace(route, "../../gotchas.md") + f"\n`[Example]({route})`"
    reject_change(overview, hidden, f"expected direct link to {route}", check_smoke, vault, kind)
    label = f"[{kind} smoke checklist]"
    for literal in ("\\" + label, label[:-1] + r"\]"):
        escaped = overview.read_text().replace(label, literal)
        reject_change(overview, escaped, f"expected direct link to {route}", check_smoke, vault, kind)
    content = checklist.read_text()
    live = "run-live-foundry-checks/run-live-foundry-checks.md"
    swapped = content.replace(live + "#check-it-worked)", live + "#steps)").replace(
        live + ")", live + "#check-it-worked)")
    for change, expected in ((None, "expected direct link"), ("", "expected a smoke test step"),
                             (content.replace("#check-it-worked", "#absent"), "expected direct link"),
                             (content.replace("#check-it-worked", "#steps"), "expected direct link"),
                             (swapped, "expected direct link")):
        reject_change(checklist, change, expected, check_smoke, vault, kind)
    guide = checklist.parent / live
    text = guide.read_text()
    moved = text.replace("| Role and action |", "  ## Elsewhere\n\n| Role and action |")
    duplicate = text.replace("## Steps", "### Check it worked\n\n## Steps")
    for change in (moved, duplicate):
        reject_change(guide, change, "expected the live result table", check_smoke, vault, kind)
    extra = "| Player opens map | Route | Unknown setup | Pass"
    for change in (text.replace("| A · ", "| "), text.replace("| A · ", "| B · "),
                   text.replace("- **B**", "- **A** — Overlay absent.\n- **B**"),
                   text.replace("- **B**", "- **A** — Overlay 2.1 disabled\n- **B**"),
                   re.sub(r"^(\| B · .*?)$", rf"\1\n{extra}", text, flags=re.M),
                   text.replace("**A** —", "**B** —"), text.replace(" enabled.", " disabled."),
                   re.sub(r"^- \*\*B\*\* — .*?$", "", text, flags=re.M),
                   re.sub(r"^\| B · .*?$", "", text, flags=re.M)):
        reject_change(guide, change, "expected one result per setup", check_smoke, vault, kind)


def check_pack_routes(root, kind):
    """Callers must reach the choice of checks before any build instructions."""
    vault = root / "knowledge base"
    how = vault / "how-to"
    pack = "build-and-verify-compendium-packs.md"
    choice = pack + "#steps"
    action = "Choose pack and consumer checks"
    require_link(root / "AGENTS.md", "knowledge%20base/how-to/" + choice, action)
    require_link(vault / "INDEX.md", "how-to/" + choice, action)
    require_link(vault / "gotchas.md", "how-to/" + choice, "Rebuild and inspect the pack")
    require_link(how / "commit-and-test.md", choice, action)
    require_link(how / "deploy-to-live.md", choice, "pack checks")
    require_link(how / "verify-a-data-migration.md", choice, "previously saved reference")
    if kind != "generalized":
        checklist = how / f"check-a-foundry-{kind}.md"
        require_link(checklist, choice, "choose the pack checks")
        require_link(checklist, pack + "#check-the-consumer", "check the entry and its caller")

    guide = how / pack
    text = navigation_text(guide)
    headings = heading_offsets(text)
    start = headings.get("steps")
    if start is None or start >= headings.get("build-and-inspect", 0):
        raise AssertionError(f"{guide}: expected pack selection before build instructions")
    section = re.split(r"^ {0,3}#{1,3}[ \t]+", text[start:], maxsplit=1, flags=re.M)[0]
    # Each choice must reach its own section, even when two valid destinations are swapped.
    expected = {
        "unchanged": "#verify-an-unchanged-pack",
        "consumer": "#check-the-consumer",
        "Build in isolation and inspect": "#build-and-inspect",
        "Trace where they ship": "#check-translations",
    }
    for label, target in expected.items():
        if {raw for raw, title in links(guide, section) if title == label} != {target}:
            raise AssertionError(f"{guide}: expected pack selection route {label} to {target}")


def exercise_pack_routes(root, kind):
    check_pack_routes(root, kind)
    pack = "build-and-verify-compendium-packs.md"
    how = root / "knowledge base/how-to"
    entry = root / "AGENTS.md" if kind == "generalized" else how / f"check-a-foundry-{kind}.md"
    bypass = entry.read_text().replace(pack + "#steps)", pack + "#build-and-inspect)")
    reject_change(entry, bypass, pack + "#steps", check_pack_routes, root, kind)
    guide = how / pack
    text = guide.read_text()
    bypass = text.replace("](#verify-an-unchanged-pack)", "](#build-and-inspect)", 1)
    swapped = text.replace("](#build-and-inspect)", "](#verify-an-unchanged-pack)", 1).replace(
        "](#verify-an-unchanged-pack)", "](#build-and-inspect)", 1)
    for change in (bypass, swapped):
        reject_change(guide, change, "expected pack selection route", check_pack_routes, root, kind)


def fix_routes(vault, kind):
    """Distinguish repeated destinations by the visible link for each action."""
    how = vault / "how-to"
    live = "run-live-foundry-checks/run-live-foundry-checks.md"
    fix = "commit-and-test.md#establish-a-live-baseline"
    recovery = live + "#if-it-goes-wrong"
    bug = vault / "templates/bug.md"
    yield bug, "../how-to/" + fix, "define the symptom and safe baseline"
    yield bug, "../how-to/" + recovery, "recovery"
    yield how / "write-notes.md", "commit-and-test.md#verify-a-fix", "Verify a fix"
    yield how / "commit-and-test.md", recovery, "live recovery"
    for label in ("possible triggers", "migration preflight"):
        yield how / "commit-and-test.md", "verify-a-data-migration.md#before-the-first-trigger", label
    yield how / "verify-a-data-migration.md", fix, "define the symptom and isolation"
    yield how / "verify-a-data-migration.md", recovery, "live failure handling"
    yield how / "deploy-to-live.md", recovery, "reproduced pre-fix defect"
    for label in ("define the baseline and symptom", "authorized disposable baseline"):
        yield how / live, "../" + fix, label
    for label in ("coordinate recovery", "Stop further updates and coordinate recovery"):
        yield how / live, "../deploy-to-live.md#if-it-goes-wrong", label
    browser = how / "run-live-foundry-checks/use-playwright-mcp-for-foundry.md"
    yield browser, "../" + fix, "declare the pre-fix case"
    for label in ("live recovery", "Reconcile effects and cleanup"):
        yield browser, "run-live-foundry-checks.md#if-it-goes-wrong", label
    if kind != "generalized":
        checklist = how / f"check-a-foundry-{kind}.md"
        yield checklist, "commit-and-test.md#verify-a-fix", "plan the baseline and repeat"
        yield checklist, recovery, "live recovery"


def check_fix_routes(vault, kind):
    for page, target, label in fix_routes(vault, kind):
        require_link(page, target, label)


def exercise_fix_routes(vault, kind):
    check_fix_routes(vault, kind)
    # Redirect just one link to another valid heading. A second occurrence must not hide it.
    for page, target, label in fix_routes(vault, kind):
        link = f"[{label}]({target})"
        bypass = link.replace(target, target.partition("#")[0] + "#steps")
        changed = page.read_text().replace(link, bypass, 1)
        reject_change(page, changed, target, check_fix_routes, vault, kind)


def exercise_starters(vault):
    check_starters(vault)
    for name, status in (("feature", "status: done"), ("bug", "status: fixed"),
                         ("roadmap", "status: active"), ("decision", "status:proposed")):
        path = vault / f"templates/{name}.md"
        changed = re.sub(r"^status:.*", status, path.read_text(), count=1, flags=re.M)
        reject_change(path, changed, f"{path}: expected status", check_starters, vault)


def check_gotchas(vault, kind):
    """Check only the supplied pages, before any project-specific notes are added."""
    def entries(path):
        count = 0
        for line in visible_prose(page_body(path)).splitlines():
            if not line.strip():
                continue
            if not count and not re.match(r"\s*(?:[-+*]|\d+[.)])", line):
                continue  # Page title and introduction.
            entry = re.fullmatch(r"- \*\*([^*]+)\*\* +(.+)", line)
            if not entry or entry[1] != entry[1].strip() or not entry[2].strip():
                raise AssertionError(f"{path}: expected a bold symptom and a check in {line!r}")
            count += 1
        if not count:
            raise AssertionError(f"{path}: missing gotchas")

    require_link(vault.parent / "AGENTS.md", "knowledge%20base/INDEX.md")
    require_link(vault / "INDEX.md", "gotchas.md")
    entries(vault / "gotchas.md")
    if kind != "generalized":
        area = vault / "topics" / kind
        require_link(vault / "INDEX.md", f"topics/{kind}/_overview.md")
        require_link(area / "_overview.md", "gotchas.md")
        require_link(area / "_overview.md", "../../gotchas.md")
        entries(area / "gotchas.md")
        require_link(area / "gotchas.md", "../../gotchas.md")


def exercise_gotchas(vault, kind):
    check_gotchas(vault, kind)
    area = vault if kind == "generalized" else vault / "topics" / kind
    page = area / "gotchas.md"
    owner = area / ("INDEX.md" if kind == "generalized" else "_overview.md")

    def reject(path, text, expected):
        reject_change(path, text, f"{path}: {expected}", check_gotchas, vault, kind)

    example = "- **Stale value.** Reload the record."
    for hidden in ("", f"<!-- {example} -->", f"```md\n{example}\n```"):
        reject(page, "# Warnings\n" + hidden, "missing gotchas")
    for malformed in ("- No title", "- ** Padded** Check it.", "- **No check.** <!-- hidden -->"):
        reject(page, example + "\n" + malformed, "expected a bold symptom")
    other = "INDEX.md" if kind == "generalized" else "../../gotchas.md"
    wrong = owner.read_text().replace("](gotchas.md)", f"]({other})")
    reject(owner, wrong + "\n``[Warnings](gotchas.md)``", "expected direct link to gotchas.md")


def exercise_roadmaps(vault, rule, check, probe):
    """Use the installed registry, starter and checker on new and existing owners."""
    index = vault / "INDEX.md"
    registry = vault / "roadmaps/_overview.md"
    guide = vault / "how-to/manage-a-roadmap.md"
    for target in ("roadmaps/_overview.md", "templates/roadmap.md", "how-to/manage-a-roadmap.md"):
        require_link(index, target)
    require_link(guide, "coordinate-an-assignment.md#choose-the-next-action")
    require_link(guide, "refresh-and-recover.md#resume-here")
    require_link(vault / "architecture/refactor-plan.md",
                 "../how-to/manage-a-roadmap.md#choose-the-smallest-useful-record")
    probe(index, index.read_text().replace("[Roadmap](templates/roadmap.md)", "Roadmap"),
          "missing link to templates/roadmap.md")

    # Retain two local owners with their own paths, headings and status conventions.
    architecture = vault / "architecture/refactor-plan.md"
    old = architecture.read_text()
    architecture.write_text(old.replace("status: draft", "status: active") + "\n## Stage 3\nDesign complete.\n")
    migration = vault / "topics/migration.md"
    migration.write_text("---\nstatus: on-hold\n---\n# Migration\nAwait approval.\n")
    saved = registry.read_text()
    rows = ("| R1 | [Imports](imports.md) | Attribute creation |\n"
            "| R2 | [Transition](../architecture/refactor-plan.md) | Stage 3 |\n"
            "| R3 | [Migration](../topics/migration.md) | Preserve older readers |\n")
    registry.write_text(saved.replace("|---|---|---|\n", "|---|---|---|\n" + rows))
    page = vault / "roadmaps/imports.md"
    draft = (vault / "templates/roadmap.md").read_text()
    page.write_text(draft)
    check("new draft and registered existing owners")
    legacy = vault / "roadmaps/team.md"
    legacy.write_text("---\nstatus: on-hold\n---\n# Team\n## Local milestones\n")
    registered = registry.read_text()
    registry.write_text(registered.replace(rows, rows + "| R4 | [Team](team.md) | Local milestones |\n"))
    check("existing nonstandard roadmap inside registry directory", warning="legacy roadmap")
    legacy.write_text(legacy.read_text() + "\n## Work\n- [ ] Legacy task\n")
    check("local work checklist without the table", warning="legacy roadmap")
    legacy.unlink()
    registry.write_text(registered)
    probe(page, draft.replace("initiative: R1\n", ""), "matching initiative registration")
    probe(registry, saved, "expected matching initiative registration")
    for old_value, duplicate in (("| R2 |", "| R1 |"), ("../topics/migration.md", "imports.md")):
        probe(registry, registry.read_text().replace(old_value, duplicate), "duplicate initiative")
    active = draft.replace("status: draft", "status: active")
    page.write_text(active)
    for before, after, diagnostic in (
            ("initiative: R1", "initiative: R1\ninitiative: R1", "duplicate roadmap field"),
            ("initiative: R1", "initiative: other", "matching initiative registration"),
            ("status: active", "status: done", "invalid roadmap status"),
            ("| S2 |", "| S1 |", "duplicate work ID"),
            ("| S1 S2 |", "| S1 S9 |", "missing prerequisite"),
            ("| - | pending", "| P1 | pending", "dependency cycle"),
            ("| S1 | pending", "| S2 | pending", "dependency cycle"),
            ("| S1 | pending | - |", "| S1 | passed | B |", "unmet prerequisite"),
            ("| pending | - |", "| passed | - |", "missing result evidence"),
            ("status: active", "status: complete", "incomplete work")):
        probe(page, active.replace(before, after), diagnostic)
    complete = active.replace("status: active", "status: complete").replace("| pending | - |", "| passed | B |")
    probe(page, complete, None)
    probe(page, complete.replace("| - | passed", "| - | failed"), "unmet prerequisite")
    probe(page, active.replace("status: active", "status: cancelled") + "\nCleanup pending.\n", None)
    probe(page, active.replace("Pilot one caller", "See S2 for future compatibility. Pilot one caller"), None)

    current = rule.read_text()
    for path in ("roadmaps/imports.md", "architecture/refactor-plan.md", "topics/migration.md"):
        probe(rule, current.replace("../how-to/local.md", "../" + path), "link the replacement guidance")
    plan = vault.parent / "PLAN.md"
    plan.write_text("# Existing local plan\n")
    check("pre-existing plan", warning="legacy")
    plan.unlink()
    architecture.write_text(architecture.read_text() + "\n## Resume here\nKeep this older checkpoint.\n")
    check("pre-existing stage checkpoint", warning="legacy")
    for label in (" — T17, implementation coordinator", ": T17, implementation coordinator",
                  " T17 — implementation coordinator"):
        architecture.write_text(old + "\n## Resume here\n**Assignment**" + label + "\n")
        check("existing prose assignment", warning="legacy checkpoint")
    probe(architecture, old + "\n## Resume here\n**Assignment** T1 T2\n", "expected assignment ID")
    architecture.write_text(old)
    checkpoint = "## Resume here\n\n**Assignment** T17\n"
    recovery = "how-to/refresh-and-recover.md#recover-the-assignment"
    if "recover-the-assignment" not in heading_offsets(navigation_text(vault / "how-to/refresh-and-recover.md")):
        raise AssertionError("Missing recovery heading")
    root_link = f"knowledge%20base/{recovery}"
    moved_link = f"../{recovery}"
    moved = checkpoint + f"[Recover before acting]({moved_link})\n"
    checkpoint += f"[Recover before acting]({root_link})\n"
    checklist = "- [ ] B2 Check pilot\n  - [x] S1 Offline\n  - [ ] S2 Live\n"
    plan.write_text(checkpoint + checklist)
    require_link(plan, root_link)
    check("open batch with a completed step")
    probe(plan, checkpoint + checklist.replace("[ ] B2", "[x] B2"), "open in a checked batch")
    probe(plan, checkpoint + checklist.replace("S2", "S1"), "duplicate plan ID")
    probe(plan, checkpoint, "missing plan checkboxes")
    probe(plan, checkpoint + checklist + checkpoint, "duplicate resume checkpoint")
    probe(page, active + moved, "duplicate resume checkpoint")
    probe(page, active + moved.replace("Resume here", "Pending handover"), None)
    probe(page, active + "\n~~~md\n" + checkpoint + "~~~\n", None)
    page.write_text(active + moved)
    probe(plan, checkpoint.replace("Resume here", "Pending handover") + checklist, None)
    plan.unlink()
    require_link(page, moved_link)
    check("verified route after plan removal")
    page.unlink()
    migration.unlink()
    registry.write_text(saved)


def exercise_adoptions(records, rule, decision, check, probe):
    """Test provenance and both orders of a branched replacement."""
    first, middle, last = records
    originals = {p: p.read_text() for p in (*records, rule)}
    active = originals[rule]
    reference = "decisions/" + first.name

    def adopted(party, text=None):
        metadata = f"adopted_by: {party}\nauthority_ref: grant-23\n"
        return (text or decision()).replace("tags: [access]", metadata + "tags: [access]")

    def mixed(changed, full=False):
        first_change = middle if changed == "a" else last
        text = adopted("mixed", decision(first_change, "First change to " + changed))
        text = text.replace("tags: [access]", "clauses: a b\ntags: [access]")
        if full:
            text = text.replace("replaced in part", "replaced")
        details = ""
        for key, party, target in (("a", "coordinator", middle), ("b", "user", last)):
            result = f"[Changed]({target.name})" if full or key == changed else "current"
            details += f"### {key}\n\n**Authority** {party} | grant-23\n\n**Successor** {result}\n"
        return text.replace("## Alternatives", details + "## Alternatives")

    check("unmodified legacy history", warning="unknown provenance")
    # Reachability through a valid overview cannot replace a required direct link.
    index = rule.parents[1] / "INDEX.md"
    direct_index = index.read_text()
    overview = index.parent / "topics/_overview.md"
    overview.write_text(f"[Decision](../decisions/{middle.name})\n")
    via_overview = direct_index.replace(f"[Access](decisions/{middle.name})", "[Area](topics/_overview.md)")
    index.write_text(via_overview)
    check("legacy successor pending comparison", warning="unknown provenance")
    index.write_text(direct_index + "\n[Area](topics/_overview.md)\n")
    first.write_text(adopted("user"))
    middle.write_text(adopted("coordinator"))
    last.write_text(adopted("user"))
    check("technical adoption and independent user decision")
    probe(first, adopted("coordinator"), "expected dated user approval")
    probe(first, adopted("user").replace("authority_ref: grant-23", ""), "authority_ref")
    probe(first, adopted("user").replace("adopted_by: user", ""), "adopted_by")
    probe(first, adopted("user", decision(middle)), "coordinator cannot replace")
    probe(first, adopted("mixed"), "missing clause IDs")
    probe(middle, adopted("coordinator").replace('"accepted"', '"proposed"'), "cannot claim")
    rule.write_text(active.replace(reference, reference + "#b"))
    first.write_text(mixed("a"))
    check("surviving user clause after technical replacement")
    index.write_text(via_overview)
    check("clause successor via overview", f"link clause successor {middle.name} from INDEX.md")
    index.write_text(direct_index + "\n[Area](topics/_overview.md)\n")
    check("direct clause successor restored")
    overview.unlink()
    index.write_text(direct_index)
    for suffix in ("", "#a", "#unknown"):
        probe(rule, active.replace(reference, reference + suffix), "expected dated user approval")
    probe(first, mixed("a").replace("clauses: a b", "clauses: a a"), "clause")
    probe(first, mixed("a").replace("**Successor** current", ""), "clause")
    probe(first, mixed("a").replace("replaced in part", "replaced"), "clause coverage")
    rule.write_text(active.replace("source: " + reference, "source: user 2026-01-01"))
    for changed in ("a", "b"):
        first.write_text(mixed(changed))
        check("first replaced clause " + changed)
        first.write_text(mixed(changed, full=True))
        check("complete coverage after " + changed)
        probe(last, adopted("coordinator"), "coordinator cannot replace")
        probe(last, decision().replace('"accepted"', '"proposed"'), "proposed successor")
        probe(last, adopted("user", decision(first)), "cycle")
        probe(last, decision(), "no adopted successor")
    probe(first, mixed("b", full=True).replace(middle.name, last.name), "name all transferred clauses")
    # A single successor may explicitly take over both clauses.
    first.write_text(mixed("b", full=True).replace(middle.name, last.name))
    split = adopted("user").replace("tags:", "clauses: a b\ntags:").replace(
        "## Decision", "## Decision\n### a\n**Authority** user | G2\n**Successor** current\n"
        "### b\n**Authority** user | G2\n**Successor** current")
    last.write_text(split)
    check("both clauses identifiable in one successor")
    # Two distinct scopes can converge after separate transfers.
    for prior, key in ((first, "a"), (middle, "b")):
        marker = f"### {key}\n**Authority** user | G2\n**Successor** "
        prior.write_text(split.replace('"accepted"', '"replaced in part"').replace(
            "tags:", f"replaced_by: {last.name}\nreplaced_part: {key}\ntags:").replace(
            marker + "current", marker + f"[Changed]({last.name})"))
    check("converging transfers name both successor clauses")
    probe(last, adopted("user"), "name all transferred clauses")
    # Each branch can pass through its own single-scope intermediate before converging.
    saved_index = index.read_text()
    direct = {p: p.read_text() for p in (first, middle)}
    intermediates = []
    for prior, key in ((first, "a"), (middle, "b")):
        step = prior.with_name(f"2026-01-02-step-{key}.md")
        step.write_text(adopted("user", decision(last)).replace("date: 2026-01-01", "date: 2026-01-02"))
        intermediates.append(step)
        with index.open("a") as out:
            out.write(f"\n[Step {key}](decisions/{step.name})\n")
        prior.write_text(prior.read_text().replace(last.name, step.name))
    check("indirect convergence with both named grants")
    probe(last, split.replace("clauses: a b", "clauses: a c").replace("### b", "### c"),
          "name all transferred clauses")
    for step in intermediates:
        step.unlink()
    index.write_text(saved_index)
    for prior, text in direct.items():
        prior.write_text(text)
    registry = rule.parents[1] / "roadmaps/_overview.md"
    saved = registry.read_text()
    row = f"| R4 | [Access](../decisions/{last.name}) | Access transition |"
    registry.write_text(saved.replace("|---|---|---|", "|---|---|---|\n" + row))
    rule.write_text(active.replace(reference, "decisions/" + last.name + "#b"))
    check("current named mixed-use source", warning="mixed-use page")
    first.write_text(adopted("user"))
    middle.write_text(adopted("user"))
    rule.write_text(active.replace(reference, "decisions/" + last.name + "#progress"))
    probe(last, adopted("user"), "expected dated user approval")
    rule.write_text(active.replace(reference, "decisions/" + last.name))
    probe(last, adopted("user"), "expected dated user approval")
    last.write_text(decision())
    check("existing unscoped legacy source", warning="legacy inventory")
    last.write_text(split)
    rule.write_text(active.replace("source: " + reference, "source: user 2026-01-01"))
    registry.write_text(saved)
    first.write_text(adopted("user", decision(middle)))
    middle.write_text(split.replace('"accepted"', '"replaced in part"').replace(
        "tags:", f"replaced_by: {last.name}\nreplaced_part: a\ntags:").replace(
        "**Successor** current", f"**Successor** [Changed]({last.name})", 1))
    check("an earlier whole link survives a later partial split")
    probe(middle, middle.read_text().replace("adopted_by: user", "adopted_by: mixed").replace(
        "**Authority** user", "**Authority** coordinator", 1), "coordinator cannot replace")
    for path, content in originals.items():
        path.write_text(content)


def observe_fixture(redirect):
    """Run in the checker process. Observe the Python filesystem calls the checker uses."""
    import os
    import sys

    package = os.getcwd()
    scratch = os.path.dirname(package)

    def observe(operation, name, follow=True):
        if not isinstance(name, (str, bytes, os.PathLike)):
            return
        raw = os.path.join(package, os.fsdecode(name))
        if raw == package:
            return
        if not raw.startswith(package + os.sep):
            if raw == scratch or raw.startswith(scratch + os.sep):
                print("OBSERVED", operation, "outside", file=sys.stderr)
            return  # Ignore the interpreter and its standard library.

        # A later '..' must not hide a prior escape or descent through an alias.
        path = package
        parts = raw[len(package) + 1:].split(os.sep)
        for i, part in enumerate(parts):
            if part in {"", "."}:
                continue
            path = os.path.dirname(path) if part == ".." else os.path.join(path, part)
            if path == scratch:
                print("OBSERVED", operation, "outside", file=sys.stderr)
                return
            if path == redirect and (follow or i < len(parts) - 1):
                print("OBSERVED", operation, "alias", file=sys.stderr)
                return

    def wrap(operation):
        original = getattr(os, operation)

        def watched(path, *args, **kwargs):
            follow = operation not in {"lstat", "readlink"} and kwargs.get("follow_symlinks", True)
            observe(operation, path, follow)
            return original(path, *args, **kwargs)

        setattr(os, operation, watched)

    # Metadata calls have no corresponding Python audit events.
    for name in ("stat", "lstat", "access", "readlink"):
        wrap(name)

    def audit(event, args):
        if event in {"open", "os.listdir", "os.scandir"}:
            observe(event, args[0])

    sys.addaudithook(audit)


def run_checker(root, script):
    return subprocess.run([sys.executable, "-I", "-"], cwd=root, input=script,
                          capture_output=True, text=True, timeout=15)


def exercise_bug_statuses(package, script):
    """Distinguish a structural error from a state that needs a local decision."""
    with stage.temporary_directory() as temp:
        root = Path(temp) / "package"
        shutil.copytree(package, root)
        vault = root / "knowledge base"
        index = vault / "INDEX.md"
        clean = index.read_text()
        expected = []
        links = ["\n## Imported records\n"]
        missing = ("# No header\n", "---\ntitle: Incident\n---\n")
        samples = {
            "empty": ("", "missing"),
            "space": ('"  "', "missing"),
            "null": ("null # empty", "missing"),
            "tilde": ("~", "missing"),
            "literal": ('"null" # literal', "unresolved 'null'"),
            "typo": ("investigatng", "unresolved 'investigatng'"),
            "custom": ("'under-review' # local", "unresolved 'under-review'"),
            "other": ('"private # value"', "unresolved"),
        }
        for directory in ("bugs", "bugs/fixed"):
            folder = vault / directory
            folder.mkdir(parents=True, exist_ok=True)
            overview = folder / "_overview.md"
            overview.write_text("# Earlier index\n")
            if directory == "bugs":
                links.append("[Overview](bugs/_overview.md)")
            cases = {f"legacy-{n}.md": (text, "missing") for n, text in enumerate(missing)}
            for name, (value, detail) in samples.items():
                cases[name + ".Md"] = (f"---\nstatus: {value}\n---\n# Report\n", detail)
            for name, (text, detail) in cases.items():
                note = folder / name
                note.write_text(text)
                if directory == "bugs":
                    links.append(f"[Imported]({note.relative_to(vault)})")
                expected.append(f"{note.relative_to(root)}: Pending bug status ({detail}), "
                                "confirm local meaning before adoption or closure")

        def verify(text, errors=(), notices=()):
            index.write_text(text)
            before = {p: p.read_bytes() for p in (vault / "bugs").rglob("*") if p.is_file()}
            result = run_checker(root, script)
            wanted = sorted(expected + list(errors) + list(notices))
            if result.returncode != int(bool(errors)) or sorted(result.stderr.splitlines()) != wanted:
                raise AssertionError(f"{package.name}: expected {wanted}, got {result.stderr}")
            after = {p: p.read_bytes() for p in (vault / "bugs").rglob("*") if p.is_file()}
            if before != after:
                raise AssertionError(f"{package.name}: bug records changed during the check")

        (vault / "bugs/known.md").write_text('---\nstatus: "investigating" # active\n---\n')
        (vault / "bugs/fixed/known.md").write_text("---\nstatus: fixed\n---\n")
        active = clean.replace("### Open bugs", "### Open bugs\n\n[Known](bugs/known.md)")
        populated = active + "\n".join(links) + "\n"
        verify(populated)
        legacy = "bugs/fixed/legacy-0.md"
        verify(populated.replace("### Open bugs", f"### Open bugs\n\n[Old]({legacy})"),
               [f"knowledge base/{legacy}: bugs/fixed/ conflicts with Open bugs, confirm the status before editing"])

        linked = populated.replace("### Open bugs", "### Open bugs\n\n[Case](bugs/fixed/case.md)")
        case = vault / "bugs/fixed/case.md"
        for state, advice in (("investigating", "move open report to bugs/ and update its links"),
                              ("fixed", "remove resolved report from Open bugs")):
            case.write_text(f"---\nstatus: {state}\n---\n")
            verify(linked, [f"knowledge base/bugs/fixed/case.md: {advice}"])

        conflict = vault / "bugs/conflict.md"
        for value, detail in (("investigatng", "unresolved 'investigatng'"), ("", "missing"), ("open", None)):
            notices = [] if detail is None else [
                f"knowledge base/bugs/conflict.md: Pending bug status ({detail}), "
                "confirm local meaning before adoption or closure"]
            for first, last in ((value, "fixed"), ("fixed", value)):
                conflict.write_text(f"---\nstatus: {first}\nstatus: {last}\n---\n")
                verify(populated + "[Case](bugs/conflict.md)\n",
                       ["knowledge base/bugs/conflict.md: duplicate bug status"], notices)


def exercise_boundaries(package, script):
    """Use trusted checker text obtained before introducing any redirected inputs."""
    with stage.temporary_directory() as temp:
        scratch = Path(temp)
        root = shutil.copytree(package, scratch / "package")
        vault = root / "knowledge base"
        index = vault / "INDEX.md"
        clean = index.read_text()
        sibling = scratch / "sibling.md"
        sibling.write_text("Outside fixture contents\n")
        bridge = root / "bridge"
        destination = scratch / "target"
        destination.mkdir()
        (destination / "sibling.md").write_text("Outside fixture contents\n")
        (scratch / "AGENTS.md").write_text("Outside fixture contents\n")
        bridge.symlink_to(destination, target_is_directory=True)
        (scratch / "pointer").symlink_to(sibling)
        monitor = inspect.getsource(observe_fixture)

        def watched(source, link=None):
            return run_checker(root, f"{monitor}\nobserve_fixture({str(link) if link else ''!r})\n{source}")

        # Calibrate each operation separately, including paths that appear local after normalization.
        for statement, event in (
            ("os.lstat('../sibling.md')", "lstat outside"),
            ("os.stat('../sibling.md')", "stat outside"),
            ("os.access('../sibling.md', os.R_OK)", "access outside"),
            ("os.readlink('../pointer')", "readlink outside"),
            ("open('../sibling.md').close()", "open outside"),
            ("os.listdir('..')", "os.listdir outside"),
            ("os.scandir('..').close()", "os.scandir outside"),
            ("os.stat('bridge')", "stat alias"),
            ("open('bridge/sibling.md').close()", "open alias"),
            ("os.stat('knowledge base/../../package/AGENTS.md')", "stat outside"),
            ("os.stat('knowledge base/../bridge/../AGENTS.md')", "stat alias"),
        ):
            control = watched("import os\n" + statement, bridge)
            if control.returncode or control.stderr.strip() != f"OBSERVED {event}":
                raise AssertionError(f"unreliable observation for {statement}: {control.stderr}")

        def check(label, error=None, *, link=None, warning=None):
            result = watched(script, link)
            output = result.stdout + result.stderr
            if (result.returncode != (1 if error else 0)
                    or (error and error not in result.stderr) or (warning and warning not in result.stderr)
                    or any(s in output for s in ("OBSERVED", "Outside fixture contents", "Traceback"))):
                raise AssertionError(f"{package.name}, {label}: expected {error or 'success'}, got {output}")

        # Exercise the uninstrumented isolated invocation as well.
        (root / "datetime.py").write_text("raise AssertionError('package import')\n")
        clean_run = run_checker(root, script)
        if clean_run.returncode or clean_run.stderr:
            raise AssertionError(f"isolated startup: {clean_run.stderr}")
        (root / "local file.md").write_text("# Local\n")
        index.write_text(clean + "\n[Local](../local%20file.md#local) [Entry](../AGENTS.md)\n"
                         "[Remote](https://example.org/guide.md) [Here](#project-records)\n")
        check("internal and web links, unrelated IDE alias", link=bridge)
        for link in ("../../sibling.md", "../../missing.md", "%2e%2e/%2E%2E/sibling.md",
                     "../../package/AGENTS.md", sibling.as_uri(), str(sibling), "C:/notes.md",
                     "C:%5Cnotes.md", r"\\server\share\note.md", "//server/share/note.md",
                     "%2Fabsolute.md", "%00.md", "../bridge/sibling.md", "../bridge/../AGENTS.md"):
            index.write_text(clean + f"\n[Outside]({link})\n")
            check(link, f"knowledge base/INDEX.md:{len(clean.splitlines())+2}: invalid Markdown target",
                  link=bridge)
        index.write_text(clean)
        bridge.unlink()

        mixed = vault / "topics/local.MD"
        mixed.write_text("[Outside](../../../sibling.md)\n")
        index.write_text(clean + "\n[Local](topics/local.MD)\n")
        check("mixed-case Markdown", "topics/local.MD:1: invalid Markdown target")
        mixed.write_text("[Entry](../../AGENTS.md)\n")
        check("mixed-case note with a valid link")
        mixed.unlink()
        index.write_text(clean)

        # Dedicated metadata paths must use the same boundary as Markdown references.
        decision = vault / "decisions/2026-01-01-one.md"
        decision.write_text("---\ntitle: One\ndate: 2026-01-01\ntags: [test]\nstatus: replaced\n"
                            "replaced_by: ../../../sibling.md\n---\n"
                            "## Context\n## Decision\n## Alternatives\n## Consequences\n")
        index.write_text(clean + f"\n[One](decisions/{decision.name})\n")
        check("decision", "invalid replaced_by path")
        decision.unlink()
        index.write_text(clean)
        register = vault / "roadmaps/_overview.md"
        saved = register.read_text()
        register.write_text(saved.replace("|---|---|---|", "|---|---|---|\n"
                                           "| R1 | [Outside](../../../sibling.md) | Test |"))
        check("initiative", "invalid initiative ID or link")
        register.write_text(saved)
        catalog = vault / "principles/_overview.md"
        local = vault / "principles/local.md"
        original = catalog.read_text()
        catalog.write_text(original + "\n| [Local](local.md) | All | outdated | local |\n")
        local.write_text("---\ntitle: Local\nupdated: 2026-01-01\ntags: [test]\nstatus: outdated\n"
                         "---\n**Replacement** [Guidance](../../../sibling.md)\n")
        check("retired principle", "link the replacement guidance")
        catalog.write_text(original)
        local.unlink()

        for path in (vault, vault / "how-to", vault / "how-to/write-notes.md", index, root / "AGENTS.md",
                     vault / "templates/topic.md", vault / "roadmaps"):
            original = path.rename(scratch / "original")
            path.symlink_to(original, target_is_directory=original.is_dir())
            check(str(path.relative_to(root)), "symlink", link=path)
            path.unlink()
            original.rename(path)
        alias = vault / "topics/alias.md"
        for target in (index, scratch / "absent", alias):
            alias.symlink_to(target)
            check(f"alias to {target.name}", "symlink", link=alias)
            alias.unlink()
        plan = root / "PLAN.md"
        plan.symlink_to(sibling)
        check("optional plan", link=plan, warning="review linked legacy plan")
        index.write_text(clean + "\n[Explicit](../PLAN.md)\n")
        check("required plan", "invalid Markdown target", link=plan)
        index.write_text(clean)
        plan.unlink()
        if hasattr(os, "mkfifo"):
            os.mkfifo(alias)
            check("pipe", "expected a regular document")
            alias.unlink()
        else:
            print(f"{package.name}: named pipe check pending, mkfifo unavailable")
        restricted = vault / "restricted"
        restricted.mkdir()
        restricted.chmod(0)
        try:
            try:
                list(restricted.iterdir())
            except PermissionError:
                check("unreadable directory", "cannot enumerate directory")
            else:
                print(f"{package.name}: unreadable directory check pending, no denial")
        finally:
            restricted.chmod(0o700)
        (root / "CODEX_ARCHITECT.md").unlink()
        check("required entry", "CODEX_ARCHITECT.md: expected a regular document")
        print(f"{package.name}: package boundary checks passed")


def exercise_registrations(package, script):
    """Distinguish a registered route from an arbitrary incoming link."""
    with stage.temporary_directory() as temp:
        root = shutil.copytree(package, Path(temp) / "package")
        vault = root / "knowledge base"
        index = vault / "INDEX.md"
        clean = index.read_text()
        area = vault / "topics/area/_overview.md"
        partner = vault / "topics/partner/_overview.md"
        child = area.with_name("subject.md")
        for overview in (area, partner):
            overview.parent.mkdir()
        child.write_text("---\nstatus: draft\n---\n# Local subject\n")
        area.write_text("[Subject](subject.md)\n[Partner](../partner/_overview.md)\n")
        partner.write_text("[Area](../area/_overview.md)\n")
        disconnected = (area, partner, child)
        start = "[Area](topics/area/_overview.md)"

        def expect(label, extra="", missing=(), *, original=clean, errors=()):
            index.write_text(original + "\n" + extra + "\n")
            result = run_checker(root, script)
            wanted = [f"Missing index entry: {p.relative_to(vault)}" for p in sorted(missing)]
            wanted.extend(errors)
            if result.returncode != int(bool(wanted)) or result.stderr.splitlines() != wanted:
                raise AssertionError(f"{package.name}, {label}: expected {wanted}, got {result.stderr}")

        expect("disconnected cycle with child", missing=disconnected)
        expect("index reaches cycle and child", start)
        expect("child registration alone", "[Subject](topics/area/subject.md)", (area, partner))
        for hidden in (f"<!-- {start} -->", f"`{start}`", "!" + start,
                       r"\[Area](topics/area/_overview.md)", "[](topics/area/_overview.md)",
                       "~~~md\n" + start + "\n~~~"):
            expect("invisible registration", hidden, disconnected)

        ordinary = vault / "topics/ordinary.md"
        ordinary.write_text("[Area](area/_overview.md)\n")
        expect("ordinary cross-reference", "[Topic](topics/ordinary.md)", disconnected)
        ordinary.unlink()
        for folder in ("archive/local", "bugs/fixed", "templates"):
            history = vault / folder / "_overview.md"
            history.parent.mkdir(parents=True, exist_ok=True)
            relative = "../" * len(Path(folder).parts)
            history.write_text(f"# Earlier example\n\n[Area]({relative}topics/area/_overview.md)\n")
            expect("unlinked historical overview", missing=disconnected)
            expect("linked but exempt overview", f"[Older]({folder}/_overview.md)", disconnected)
            expect("valid registration alongside unlisted history", start)
            hits = [p for p in vault.rglob("*.md") if "# Earlier example" in p.read_text()]
            if hits != [history]:
                raise AssertionError(f"{package.name}: history search returned {hits}")
            history.write_text("[Broken](missing.md)\n")
            failed = run_checker(root, script)
            if failed.returncode != 1 or "invalid Markdown target missing.md" not in failed.stderr:
                raise AssertionError(f"{package.name}: skipped links in {folder}")
            history.unlink()
        partner.write_text("[Self](_overview.md)\n")
        area.write_text("[Subject](subject.md)\n")
        expect("isolated self-link", start, (partner,))
        expect("direct route to self-link", start + "\n[Partner](topics/partner/_overview.md)")

        # Specific index sections and direct entries are stricter than general coverage.
        without_topic = clean.replace("[Topic](templates/topic.md)", "Topic")
        area.write_text("[Subject](subject.md)\n[Template](../../templates/topic.md)\n")
        both = start + "\n[Partner](topics/partner/_overview.md)"
        expect("template via overview", both, original=without_topic,
               errors=("INDEX.md: missing link to templates/topic.md",))
        report = vault / "bugs/local.md"
        report.write_text("---\nstatus: open\n---\n# Local\n")
        area.write_text("[Subject](subject.md)\n[Report](../../bugs/local.md)\n")
        expect("open report via overview", both,
               errors=("knowledge base/bugs/local.md: list under Open bugs",))
        expect("open report directly listed", both,
               original=clean.replace("### Open bugs", "### Open bugs\n\n[Local](bugs/local.md)"))
        print(f"{package.name}: registration checks passed")


def exercise(root, kind):
    vault = root / "knowledge base"
    index = vault / "INDEX.md"
    if kind == "generalized":
        exercise_procedure_format(vault)

    check_navigation(root)
    check_coordination(root)
    exercise_checkout_paths(root)
    if kind != "generalized":
        exercise_smoke(vault, kind)
    exercise_starters(vault)
    exercise_fix_routes(vault, kind)
    exercise_pack_routes(root, kind)
    exercise_gotchas(vault, kind)
    guide = (vault / "how-to/write-notes.md").read_text()
    script = guide.split("python3 -I - <<'CHECK'\n")[1].split("\nCHECK\n")[0]

    def check(label, error=None, warning=None):
        result = run_checker(root, script)
        if warning and warning not in result.stderr:
            raise AssertionError(f"{kind}, {label}: expected warning {warning}, got {result.stderr}")
        passed = result.returncode == 0
        if passed != (error is None) or (error and error not in result.stderr) or "Traceback" in result.stderr:
            raise AssertionError(f"{kind}, {label}: expected {error or 'success'}, got {result.stderr}")

    def probe(path, text, error):
        original = path.read_text()
        path.write_text(text)
        check(path.name, error)
        path.write_text(original)

    check("fresh package")
    exercise_bug_statuses(root, script)
    exercise_boundaries(root, script)
    exercise_registrations(root, script)
    # Run both checks on the same fresh catalog before adding project records.
    catalog = vault / "principles/_overview.md"
    original = catalog.read_text()
    for link in ('[Player-facing localization](<languages.md> "Locales")',
                 r"[Players \| GMs](languages.md)", "[`Language` ](languages.md)"):
        catalog.write_text(original.replace("[Player-facing localization](languages.md)", link))
        check_navigation(root)
        check("catalog " + link)
    catalog.write_text(original)
    if "\n## Fix\n" not in (vault / "templates/bug.md").read_text():
        raise AssertionError(f"{kind}: check links to templates/bug.md#fix")
    probe(vault / "templates/feature.md", "", "empty note template")
    without_topic = index.read_text().replace("[Topic](templates/topic.md)", "Topic")
    probe(index, without_topic, "templates/topic.md")

    def check_list_links(document, marker, link, diagnostic):
        for prefix in ("    ", "\t", "* * *\n\t\n    ", "- - -\n    \n\t",
                       "- Notes\n\n      ", "- Notes\n\t\n      - ",
                       "- Notes\n\n      example\nOther examples\n\t\n    ",
                       "- Notes\n\n  - See\n\n        ", "- Notes\n\n  - See\n\t\n        ",
                       "-\n      ", "Notes\n--\n    ", "Notes\n-\n    ", "Notes\n==\n    ",
                       "- # Heading\n      ", "-\n\n    ", "-  \n      ", "-  \n\t\n    ",
                       "- Notes\n-\n\n    ", "1.\n\n    ", "-\n<!-- outside -->\n    ",
                       "Notes\n\n*  \n      ", "- <!-- local -->  \n\n      ",
                       "- <!-- local -->\t\n\n      ", "1. <!-- local -->  \n\n       ",
                       "Notes\n- <!-- local -->  \n\n      ", "Notes\n-<!-- local -->  \n\n      ",
                       "Notes\n-<!-- local -->\t\n\n    ", "Notes\n<!-- local -->--\n      ",
                       "- Notes\n<!-- local -->--\n    ", "Notes\n<!-- local\n-->--\n      ",
                       "<!-- local -->", "  <!-- local\n-->"):
            probe(index, document.replace(marker, prefix + link), diagnostic)
        for prefix in ("- Notes\n    - ", "- Notes\n\n    - ", "- Notes\n  and examples\n    - ",
                       "- Notes\nmore details\n    - ", "1. Notes\n\t\n\t2. ",
                       "- Notes\n\n  - See\n        ", "- Notes\n  more\n  - See\n        ",
                       "- #123 Login fails\nMore details\n\n    - ", "-\n    - ",
                       "- Notes\n-\n    ", "- Notes\n-  \n    ", "1. Notes\n2.\n    ",
                       "-\n  <!-- local -->\n    ", "-  <!-- local -->\n      ",
                       "-  <!-- local -->  \n\n      ", "Notes\n-  <!-- local -->  \n\n      ",
                       "Notes\n-<!-- local -->  \n      ", "Notes\n-<!-- local -->\t\n    ",
                       "Notes\n<!-- local -->--\n   ", "Notes\n<!-- local\n-->--\n   ",
                       "See <!-- local\n--> ",
                       "Notes\n*  \n      ", "Notes\n+  \n      ", "Notes\n1.  \n       "):
            probe(index, document.replace(marker, prefix + link), None)
        probe(index, document.replace(marker, f"-\n  <!-- {link} -->"), diagnostic)
        for fence in ("~~~", "```"):
            example = f"- Notes\n\n    {fence}md\n        {link}\n    {fence}"
            probe(index, document.replace(marker, example), diagnostic)
            probe(index, document.replace(marker, example + "\n    - " + link), None)

    check_list_links(without_topic + "\n\n@link@", "@link@", '[`Topic` ](templates/topic.md "Example")',
                     "templates/topic.md")

    for prefix in ("- Notes\n-\n    ", "-\n  <!-- local -->\n    ", "Notes\n*  \n      ",
                   "Notes\n-  <!-- local -->  \n\n      ", "Notes\n-<!-- local -->  \n      "):
        probe(index, index.read_text() + f'\n\n{prefix}[Old](bugs/moved.md "Report")\n',
              "invalid Markdown target bugs/moved.md")

    for prefix in ("- <!-- local -->  ", "Notes\n-<!-- local -->  ", "Notes\n<!-- local -->--"):
        probe(index, index.read_text() + f'\n\n{prefix}\n\n      [Old](bugs/moved.md "Report")\n', None)

    for comment in ("<!-- local -->", "<!-- local\n-->"):
        probe(index, index.read_text() + f'\n\nNotes\n{comment}--\n      [Old](bugs/moved.md "Report")\n', None)

    # A new page with only one incoming link must be visible to both checkers.
    page = vault / "how-to/visibility.md"
    page.write_text("# Visibility\n")
    saved = index.read_text()
    for comment in ("<!-- local -->", "<!-- local\n-->"):
        hidden = saved + f'\n{comment}[Hidden](how-to/visibility.md "Example")\n'
        reject_change(index, hidden, "unreachable pages", check_navigation, root)
        probe(index, hidden, "Missing index entry: how-to/visibility.md")
        index.write_text(saved + f'\n{comment}[Old](bugs/moved.md "Report")\n'
                         + f'\nSee {comment} [Visible](how-to/visibility.md "Current")\n')
        check_navigation(root)
        check("hidden stale link and visible inline link")
        index.write_text(saved)
    for label in ("` ` ", "`` \t ``", " "):
        hidden = saved + f'\n[{label}](how-to/visibility.md "Current")\n'
        reject_change(index, hidden, "unreachable pages", check_navigation, root)
        probe(index, hidden, "Missing index entry: how-to/visibility.md")
    index.write_text(saved + '\n[`Visible` ](how-to/visibility.md "Current")\n')
    check_navigation(root)
    check("visible code label")
    index.write_text(saved)
    page.unlink()
    probe(index, "---\nstatus: draft\n", "unterminated frontmatter")

    first, middle, last = [vault / f"decisions/2026-01-01-{name}.md" for name in ("a", "b", "c")]

    def decision(successor=None, scope=None):
        state = "accepted"
        if successor:
            state = "replaced in part" if scope else "replaced"
        header = f'---\ntitle: "Access #1"\ndate: 2026-01-01\ntags: [access]\nstatus: "{state}" # recorded\n'
        if successor:
            header += f"replaced_by: {successor.name}\n"
        if scope:
            header += f'replaced_part: "{scope}"\n'
        return (header + "---\n# Access\n## Context\nRole limits.\n## Decision\nPermit reads.\n"
                "## Alternatives\nDeny reads.\n## Consequences\nTest permissions.\n")

    first.write_text(decision(middle, "Writes #1"))
    middle.write_text(decision(last))
    last.write_text(decision())
    with index.open("a") as out:
        for path in (first, middle, last):
            out.write(f"\n[Access](decisions/{path.name})\n")
    principles = vault / "principles"
    catalog = principles / "_overview.md"
    defaults = {p: p.read_text() for p in principles.glob("*.md") if p != catalog}
    inherited = "status: active\nsource: template"
    if len(defaults) != 9 or any(inherited not in text.split("---\n")[1] for text in defaults.values()):
        raise AssertionError(f"{kind}: expected nine inherited active principles")
    original = catalog.read_text()
    rule = principles / "regression-evidence.md"

    def catalog_status(status, origin="local"):
        return re.sub(r"(?m)^(\| .*?\(regression-evidence\.md\).*?\| )active \| template \|$",
                      rf"\g<1>{status} | {origin} |", original)

    probe(catalog, catalog_status("draft", "template"), "mismatched principles catalog")
    probe(rule, defaults[rule].replace("source: template", ""), "expected dated user approval")
    revised = defaults[rule].replace("## Scope\n", "## Scope\n\nLocal exception.\n")
    probe(rule, revised, "unchanged default")
    probe(rule, defaults[rule].replace("status: active", "status: draft"), "unchanged default")
    local_rule = revised.replace("source: template", "source: user 2026-01-01")
    probe(rule, local_rule, "mismatched principles catalog")
    catalog.write_text(catalog_status("active"))
    probe(rule, local_rule, None)
    check("stock rule over local exception", "mismatched principles catalog")
    catalog.write_text(original)
    copied = principles / "another-rule.md"
    copied.write_text(defaults[rule])
    probe(catalog, original + "\n| [Local](another-rule.md) | Local | active | template |\n", "unchanged default")
    copied.unlink()

    # An existing project may keep the earlier drafts and its own adoption history.
    for path, text in defaults.items():
        path.write_text(text.replace(inherited, "status: draft"))
    legacy = (original.replace("| Status | Origin |", "| Status |")
              .replace("|---|---|---|---|", "|---|---|---|")
              .replace("| active | template |", "| draft |"))
    catalog.write_text(legacy)
    check("local drafts")
    catalog.write_text(re.sub(r"(?m)^(\| .*?\(regression-evidence\.md\).*?\| )draft \|$",
                              r"\g<1>active |", legacy))
    rule.write_text(local_rule)
    check("pre-inheritance catalog with local exception")
    probe(rule, defaults[rule], "mismatched principles catalog")
    for path, text in defaults.items():
        path.write_text(text)
    catalog.write_text(catalog_status("active"))

    rule.write_text(revised.replace("source: template", f"source: decisions/{first.name}")
                    + f"\n[Decision](../decisions/{first.name})\n")
    check("surviving scope with historical intermediate")
    probe(last, decision().replace('"accepted"', "accepted"), None)
    probe(first, decision(first), "cycle")
    probe(first, decision(middle, "Writes").replace(middle.name, f'" {middle.name}"'), "invalid replaced_by")
    probe(last, decision().replace('"accepted"', '"accepted "'), "invalid decision status")
    probe(rule, rule.read_text().replace(f"source: decisions/{first.name}", f'source: "decisions/{first.name} "'),
          "expected dated user approval")
    probe(first, decision(vault / "absent.md"), "invalid replaced_by")
    probe(last, decision().replace('"accepted"', "draft"), "invalid decision status")
    probe(last, decision(first), "cycle")
    probe(last, decision().replace('"accepted"', "proposed"), "proposed")
    for scope in ('" "', "null", "~", "NULL # unknown"):
        probe(first, decision(middle, "Writes").replace('"Writes"', scope), "replaced_part")
    probe(first, decision(middle, "The null label changed. Read access survives."), None)
    probe(first, decision(middle), "expected dated user approval")
    probe(rule, rule.read_text().replace(f"decisions/{first.name}\n", "user 2026-01-01\n"), None)

    exercise_adoptions((first, middle, last), rule, decision, check, probe)

    # Retirement requires unambiguous replacement guidance.
    rule.write_text(rule.read_text().replace("status: active", "status: outdated")
                    + "\n**Replacement** [Local guidance](../how-to/local.md)\n")
    catalog.write_text(catalog_status("outdated"))
    procedure = vault / "how-to/local.md"
    procedure.write_text("---\nstatus: active\n---\n# Local guidance\n")
    with index.open("a") as out:
        out.write("\n[Local guidance](how-to/local.md)\n")
    check("current replacement")
    exercise_roadmaps(vault, rule, check, probe)
    original_decision = last.read_text()
    # A registered page may own a user-approved clause as well as a task.
    registry = vault / "roadmaps/_overview.md"
    saved_registry = registry.read_text()
    row = f"| R4 | [Access](../decisions/{last.name}) | Access transition |"
    registry.write_text(saved_registry.replace("|---|---|---|", "|---|---|---|\n" + row))
    named = original_decision.replace("tags:", "adopted_by: user\nauthority_ref: G2\nclauses: access\ntags:")
    named = named.replace("## Decision", "## Decision\n### access\n**Authority** user | G2\n**Successor** current")
    old_rule = rule.read_text()
    uri = f"../decisions/{last.name}"
    rule.write_text(old_rule.replace("../how-to/local.md", uri))
    check("legacy retirement source after registration", warning="legacy inventory")
    probe(rule, old_rule.replace("../how-to/local.md", uri + "#progress"), "link the replacement guidance")
    probe(last, original_decision.replace("tags:", "adopted_by: user\nauthority_ref: G2\ntags:"),
          "link the replacement guidance")
    rule.write_text(old_rule)
    last.write_text(named)
    for suffix in ("", "#progress"):
        probe(rule, old_rule.replace("../how-to/local.md", uri + suffix), "link the replacement guidance")
    rule.write_text(old_rule.replace("../how-to/local.md", uri + "#access"))
    check("explicit grant on mixed-use decision", warning="mixed-use page")
    probe(last, named.replace("user", "coordinator"), "link the replacement guidance")
    rule.write_text(old_rule)
    registry.write_text(saved_registry)
    last.write_text(original_decision.replace("tags:", "adopted_by: coordinator\nauthority_ref: grant-23\ntags:"))
    probe(rule, rule.read_text().replace("../how-to/local.md", f"../decisions/{last.name}"),
          "link the replacement guidance")
    last.write_text(original_decision)

    # Warnings may support an approved replacement, but cannot carry the obligation.
    current = rule.read_text()
    for successor in ("../../AGENTS.md#hard-rules", "languages.md#checks", f"../decisions/{last.name}",
                      '<../how-to/local.md>', '../how-to/local.md "Current (local)"',
                      "<../how-to/local.md> 'Owner'", "../how-to/local.md (Owner)"):
        probe(rule, current.replace("../how-to/local.md", successor), None)
    probe(catalog, catalog.read_text().replace("[Player-facing localization](languages.md)", "[](languages.md)"),
          "expected principle")
    probe(rule, current.replace("[Local guidance]", "[`Local` ]"), None)
    for comment in ("<!-- local -->", "<!-- local\n-->"):
        hidden = current.replace("**Replacement**", comment + "**Replacement**")
        probe(rule, hidden, "link the replacement guidance")
        probe(rule, current.replace("**Replacement**", comment + "\n**Replacement**"), None)
    for padding in (" ", "   "):
        probe(rule, current + padding + '**Replacement** [Advice](../gotchas.md "Example")\n',
              "link the replacement guidance")
    topic = vault / "topics/local.md"
    topic.write_text("---\nstatus: draft\n---\n# Local topic\n")
    with index.open("a") as out:
        out.write('\n[Local topic](<topics/local.md> "Draft")\n')
    check("titled draft registration")
    for draft in ("../topics/local.md", "../architecture/state-and-authority.md",
                  "../how-to/architecture/work-as-an-architect.md#steps"):
        probe(rule, current.replace("../how-to/local.md", draft), "link the replacement guidance")
        link = f'[Draft](<{draft}> "Example")'
        probe(rule, current + "\n" + link + "\n", None)
        probe(rule, current.rstrip() + " " + link + "\n", "link the replacement guidance")
    probe(rule, current + '**Replacement** [Draft](../topics/local.md "Second")\n',
          "link the replacement guidance")
    warnings = ["gotchas.md"]
    if kind != "generalized":
        warnings.append(f"topics/{kind}/gotchas.md")
    for relative in warnings:
        warning = vault / relative
        original_page = warning.read_text()
        link = f"[Example](../{relative})"
        probe(rule, current + "\n" + link + "\n", None)
        probe(rule, current.rstrip() + " " + link + "\n", "link the replacement guidance")
        titled = f'[Warning](../{relative}#example "Warning")'
        probe(rule, current.rstrip() + " " + titled + "\n", "link the replacement guidance")
        probe(rule, current + "\n" + titled + "\n", None)
        for status in ("active", "draft"):
            warning.write_text(original_page.replace("status: active", f"status: {status}"))
            replacement = current.replace("../how-to/local.md", "../" + relative)
            probe(rule, replacement, "link the replacement guidance")
        warning.write_text(original_page)
        probe(warning, "# Local warnings\n\nAn older project format.\n", None)
    probe(rule, current.replace("../how-to/local.md", "../gotchas.md#shared-foundry-gotchas"),
          "link the replacement guidance")

    probe(procedure, "# Legacy local procedure\n", None)
    for header in ("---\nstatus : draft", "---  \nstatus: draft", "---\nstatus:\tactive\nstatus : draft"):
        probe(procedure, header + "\n---\n# Local guidance\n", "link the replacement guidance")
    for extra in ('[Warning](../gotchas.md "Unclosed)', '[Draft](../topics/local.md "Working copy")'):
        probe(rule, current.rstrip() + " " + extra + "\n", "link the replacement guidance")
    for status in ("draft", '"draft " # pending'):
        probe(procedure, f"---\nstatus: {status}\n---\n# Local guidance\n",
              "link the replacement guidance")
    probe(procedure, '---\nstatus: "outdated " # old\n---\n# Local guidance\n',
          "link the replacement guidance")
    probe(procedure, "---\nstatus: outdated\nstatus: active\n---\n# Local guidance\n",
          "link the replacement guidance")

    report = vault / "bugs/access.md"
    report.write_text("---\nstatus: open # local comment\n---\n# Access\n")
    old_index = index.read_text()
    index.write_text(old_index.replace("### Open bugs", "### Open bugs\n\n[Access](bugs/access.md)"))
    check("open report")
    titled = index.read_text().replace("[Access](bugs/access.md)", '[`Access`](bugs/access.md "Investigate")')
    probe(index, titled, None)
    probe(index, titled.replace("[`Access`]", "[`Access` ]"), None)
    probe(index, titled.replace("[`Access`]", "[]"), "Open bugs")
    check_list_links(index.read_text(), "[Access](bugs/access.md)", '[`Access` ](bugs/access.md "Example")',
                     "Open bugs")
    probe(index, old_index.replace("### Open bugs", "  ### Open bugs ###") + "\n[Access](bugs/access.md)\n",
          "Open bugs")
    probe(report, "---\nstatus: open\nstatus: fixed\n---\n", "duplicate bug status")
    probe(index, old_index.replace("### Open bugs", "### Reports\n[Access](bugs/access.md)"), None)
    probe(index, old_index + "\n[Access](bugs/access.md)\n", "Open bugs")
    index.write_text(old_index + "\n[History](bugs/access.md)\n")
    probe(report, report.read_text().replace("open", "fixed"), "move to bugs/fixed/")
    for status in ("fixed ", " open", "investigating ", " wontfix", "outdated "):
        probe(report, report.read_text().replace("open", f'"{status}"'), "whitespace inside quoted bug status")
    probe(report, report.read_text().replace("open", "under-review"), None)
    closed = report.rename(report.parent / "fixed" / report.name)
    index.write_text(old_index + "\n[History](bugs/fixed/access.md)\n")
    check("misplaced open report", "move open report to bugs/")
    under_open = old_index.replace("### Open bugs", "### Open bugs\n\n[Access](bugs/fixed/access.md)")
    probe(index, under_open, "move open report to bugs/")
    closed.write_text("# Legacy closure\n")
    probe(index, under_open, "bugs/fixed/ conflicts with Open bugs")
    closed.write_text("---\nstatus: wontfix\n---\n# Access\nHost limitation.\n")
    check("historical reference")
    probe(closed, closed.read_text().replace("wontfix", "outdated"), None)
    probe(closed, closed.read_text().replace("wontfix", "investigating"), "Open bugs")
    probe(index, under_open, "Open bugs")

    # Closing a report changes both the path to it and the base of its own links.
    feature = vault / "features/access.md"
    feature.write_text('# Access\n\n[Issue [B7]](../bugs/fixed/access.md#fix "Reproduction")\n')
    closed.write_text('---\nstatus: fixed\n---\n# Access\n\n## Fix\n\n[Case](<../../features/access.md> "Case")\n')
    with index.open("a") as out:
        out.write("\n[Access feature](features/access.md 'Case')\n")
    check("titled links after moving a report")
    probe(feature, feature.read_text().replace("bugs/fixed/", "bugs/"), "invalid Markdown target ../bugs/access.md")
    probe(closed, closed.read_text().replace("../../features/", "../features/"),
          "invalid Markdown target <../features/access.md>")
    examples = '[Old path](../bugs/access.md "Moved")'
    probe(feature, feature.read_text() + f'\n`{examples}`\n<!-- {examples} -->\n~~~md\n{examples}\n~~~\n', None)

    print(f"{kind}: note checks passed")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--commit", help="test the committed HEAD instead of trusted working inputs")
    args = parser.parse_args()
    if args.commit is not None:
        stage.require_pin(stage.ROOT, args.commit, "tools/stage_foundry.py", "tools/check-note-templates.py")
    exercise_navigation()
    with stage.temporary_directory() as temp:
        for variant in stage.KINDS:
            print(f"{variant}: source {args.commit or 'working tree'}", flush=True)
            exercise(stage.assemble(variant, args.commit, scratch=Path(temp)), variant)
