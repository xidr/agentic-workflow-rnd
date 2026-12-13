"""Exercise the trusted Foundry authoring check in disposable package copies."""

from datetime import date
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
from urllib.parse import unquote

FOUNDRY = Path(__file__).resolve().parents[1] / "templates" / "foundry"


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


def visible_prose(name, body):
    """Exclude hidden comments and examples from headings and evidence."""
    lines = []
    fence = None
    for line in body.splitlines():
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
    # Tabs are blank for content checks but cannot supply a literal space in a heading or marker.
    return re.sub(r"<!--.*?(?:-->|\Z)", "\t", "\n".join(lines), flags=re.S)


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

        body = visible_prose(name, text[header.end():])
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


def check_gotchas(vault, kind):
    """Check only the supplied pages, before any project-specific notes are added."""
    def body(path):
        text = path.read_text(encoding="utf-8")
        text = re.sub(r"\A---\n.*?^---\n", "", text, count=1, flags=re.M | re.S)
        return visible_prose(path, text)

    def route(source, target):
        text = re.sub(r"(?<!`)(`+)(?!`).*?(?<!`)\1(?!`)", "", body(source))
        links = re.findall(r"(?<!!)\[(?=[^\]\n]*[^\]\s])[^\]\n]+\]\(([^()\s]+)\)", text)
        if target not in links or not (source.parent / unquote(target)).is_file():
            raise AssertionError(f"{source}: expected direct link to {target}")

    def entries(path):
        count = 0
        for line in body(path).splitlines():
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

    route(vault.parent / "AGENTS.md", "knowledge%20base/INDEX.md")
    route(vault / "INDEX.md", "gotchas.md")
    entries(vault / "gotchas.md")
    if kind != "generalized":
        area = vault / "topics" / kind
        route(vault / "INDEX.md", f"topics/{kind}/_overview.md")
        route(area / "_overview.md", "gotchas.md")
        route(area / "_overview.md", "../../gotchas.md")
        entries(area / "gotchas.md")
        route(area / "gotchas.md", "../../gotchas.md")


def exercise_gotchas(vault, kind):
    check_gotchas(vault, kind)
    area = vault if kind == "generalized" else vault / "topics" / kind
    page = area / "gotchas.md"
    owner = area / ("INDEX.md" if kind == "generalized" else "_overview.md")

    def reject(path, text, expected):
        original = path.read_text()
        try:
            path.write_text(text)
            check_gotchas(vault, kind)
        except AssertionError as error:
            if expected not in str(error) or str(path) not in str(error):
                raise
        else:
            raise AssertionError(f"{path}: accepted malformed gotchas or navigation")
        finally:
            path.write_text(original)

    example = "- **Stale value.** Reload the record."
    for hidden in ("", f"<!-- {example} -->", f"```md\n{example}\n```"):
        reject(page, "# Warnings\n" + hidden, "missing gotchas")
    for malformed in ("- No title", "- ** Padded** Check it.", "- **No check.** <!-- hidden -->"):
        reject(page, example + "\n" + malformed, "expected a bold symptom")
    other = "INDEX.md" if kind == "generalized" else "../../gotchas.md"
    wrong = owner.read_text().replace("](gotchas.md)", f"]({other})")
    reject(owner, wrong + "\n``[Warnings](gotchas.md)``", "expected direct link to gotchas.md")


def exercise(root, kind):
    shutil.copytree(FOUNDRY / "generalized", root, ignore=shutil.ignore_patterns("SETUP.md"))
    vault = root / "knowledge base"
    index = vault / "INDEX.md"
    if kind == "generalized":
        exercise_procedure_format(vault)
    else:
        shutil.copytree(FOUNDRY / kind, root, dirs_exist_ok=True, ignore=shutil.ignore_patterns("SETUP.md"))
        with index.open("a") as out:
            out.write(f"\n## Package guide\n\n[Guide](topics/{kind}/_overview.md)\n")

    exercise_gotchas(vault, kind)
    guide = (vault / "how-to/write-notes.md").read_text()
    script = guide.split("python3 - <<'CHECK'\n")[1].split("\nCHECK\n")[0]

    def check(label, error=None):
        result = subprocess.run([sys.executable, "-I", "-"], cwd=root, input=script,
                                capture_output=True, text=True)
        passed = result.returncode == 0
        if passed != (error is None) or (error and error not in result.stderr) or "Traceback" in result.stderr:
            raise AssertionError(f"{kind}, {label}: expected {error or 'success'}, got {result.stderr}")

    def probe(path, text, error):
        original = path.read_text()
        path.write_text(text)
        check(path.name, error)
        path.write_text(original)

    check("fresh package")
    for name in ("decision", "how-to", "principle", "reference", "topic"):
        header = (vault / f"templates/{name}.md").read_text().split("---\n")[1]
        default = "proposed" if name == "decision" else "draft"
        if not re.search(rf"^status: {default}(?: +#.*)?$", header, re.M) or re.search(r"^verified:", header, re.M):
            raise AssertionError(f"{kind}: check {name} defaults")
    if "\n## Fix\n" not in (vault / "templates/bug.md").read_text():
        raise AssertionError(f"{kind}: check links to templates/bug.md#fix")
    probe(vault / "templates/feature.md", "", "empty note template")
    probe(index, index.read_text().replace("[Topic](templates/topic.md)", "Topic"), "templates/topic.md")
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
    probe(first, decision(middle, " "), "replaced_part")
    probe(first, decision(middle), "expected dated user approval")
    probe(rule, rule.read_text().replace(f"decisions/{first.name}\n", "user 2026-01-01\n"), None)

    # Retirement requires unambiguous replacement guidance.
    rule.write_text(rule.read_text().replace("status: active", "status: outdated")
                    + "\n**Replacement** [Local guidance](../how-to/local.md)\n")
    catalog.write_text(catalog_status("outdated"))
    procedure = vault / "how-to/local.md"
    procedure.write_text("---\nstatus: active\n---\n# Local guidance\n")
    with index.open("a") as out:
        out.write("\n[Local guidance](how-to/local.md)\n")
    check("current replacement")

    # Warnings may support an approved replacement, but cannot carry the obligation.
    current = rule.read_text()
    for successor in ("../../AGENTS.md#hard-rules", "languages.md#checks", f"../decisions/{last.name}"):
        probe(rule, current.replace("../how-to/local.md", successor), None)
    warnings = ["gotchas.md"]
    if kind != "generalized":
        warnings.append(f"topics/{kind}/gotchas.md")
    for relative in warnings:
        warning = vault / relative
        original_page = warning.read_text()
        link = f"[Example](../{relative})"
        probe(rule, current + "\n" + link + "\n", None)
        probe(rule, current.rstrip() + " " + link + "\n", "link the replacement guidance")
        for status in ("active", "draft"):
            warning.write_text(original_page.replace("status: active", f"status: {status}"))
            replacement = current.replace("../how-to/local.md", "../" + relative)
            probe(rule, replacement, "link the replacement guidance")
        warning.write_text(original_page)
        probe(warning, "# Local warnings\n\nAn older project format.\n", None)
    probe(rule, current.replace("../how-to/local.md", "../gotchas.md#shared-foundry-gotchas"),
          "link the replacement guidance")

    probe(procedure, "# Legacy local procedure\n", None)
    for status in ("draft", '"draft " # pending'):
        probe(procedure, f"---\nstatus: {status}\n---\n# Local guidance\n",
              "link the replacement guidance")
    nested = "../how-to/architecture/work-as-an-architect.md#steps"
    probe(rule, rule.read_text().replace("../how-to/local.md", nested), "link the replacement guidance")
    probe(procedure, '---\nstatus: "outdated " # old\n---\n# Local guidance\n',
          "link the replacement guidance")
    probe(procedure, "---\nstatus: outdated\nstatus: active\n---\n# Local guidance\n",
          "link the replacement guidance")

    report = vault / "bugs/access.md"
    report.write_text("---\nstatus: open # local comment\n---\n# Access\n")
    old_index = index.read_text()
    index.write_text(old_index.replace("### Open bugs", "### Open bugs\n\n[Access](bugs/access.md)"))
    check("open report")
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
    probe(index, under_open, "remove resolved report from Open bugs")
    closed.write_text("---\nstatus: wontfix\n---\n# Access\nHost limitation.\n")
    check("historical reference")
    probe(closed, closed.read_text().replace("wontfix", "outdated"), None)
    probe(closed, closed.read_text().replace("wontfix", "investigating"), "Open bugs")
    probe(index, under_open, "Open bugs")
    print(f"{kind}: note checks passed")


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as temp:
        for variant in ("generalized", "system", "module"):
            exercise(Path(temp) / variant, variant)
