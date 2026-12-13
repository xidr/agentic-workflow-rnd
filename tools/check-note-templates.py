"""Exercise the trusted Foundry authoring check in disposable package copies."""

from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile

FOUNDRY = Path(__file__).resolve().parents[1] / "templates" / "foundry"


def exercise(root, kind):
    shutil.copytree(FOUNDRY / "generalized", root, ignore=shutil.ignore_patterns("SETUP.md"))
    vault = root / "knowledge base"
    index = vault / "INDEX.md"
    if kind != "generalized":
        shutil.copytree(FOUNDRY / kind, root, dirs_exist_ok=True, ignore=shutil.ignore_patterns("SETUP.md"))
        with index.open("a") as out:
            out.write(f"\n## Package guide\n\n[Guide](topics/{kind}/_overview.md)\n")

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
    for name in ("decision", "how-to", "reference", "topic"):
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
    rule = vault / "principles/regression-evidence.md"
    catalog = vault / "principles/_overview.md"
    catalog.write_text(re.sub(r"(?m)^(\| .*?\(regression-evidence\.md\).*?\| )draft \|$", r"\1active |",
                              catalog.read_text()))
    rule.write_text(rule.read_text().replace("status: draft", f"status: active\nsource: decisions/{first.name}")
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
    catalog.write_text(catalog.read_text().replace("| active |", "| outdated |"))
    procedure = vault / "how-to/local.md"
    procedure.write_text("---\nstatus: active\n---\n# Local guidance\n")
    with index.open("a") as out:
        out.write("\n[Local guidance](how-to/local.md)\n")
    check("current replacement")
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
