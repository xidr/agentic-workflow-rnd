"""Exercise the published maintainer checks in a disposable local repository."""

import os
from pathlib import Path
import subprocess
import sys
import tempfile


TOOL = Path(__file__).with_name("check-maintainer-knowledge.py")
ENV = {key: value for key, value in os.environ.items() if not key.startswith("GIT_")}
ENV.update(GIT_CONFIG_NOSYSTEM="1", GIT_CONFIG_GLOBAL=os.devnull, GIT_ALLOW_PROTOCOL="file")
AGENT = "AGENTS.md"
INDEX = "knowledge/INDEX.md"
REGISTER = "knowledge/decisions/INDEX.md"
GUIDE = "knowledge/guide with spaces.MD"
OLD = "knowledge/decisions/2026-02-28-original.md"
NEW = "knowledge/decisions/2026-02-28-current.md"
OTHER = "knowledge/decisions/2026-03-01-other.md"
TEMPLATE = "templates/guide.md"


def record(path, status, body):
    return (f'---\ntitle: "Case"\ndate: {Path(path).name[:10]}\nstatus: {status}\n---\n'
            f"# Case\n\n## Decision\n\n{body}\n\n## Related knowledge\n\n[Register](INDEX.md)\n")


def exercise(temp):
    repo = temp / "Checkout"
    repo.mkdir()
    outside = temp / "outside"
    outside.mkdir()
    (outside / "example.md").write_text("Private placeholder\n")

    def git(*args):
        return subprocess.check_output(["git", "-c", "user.name=Fixture", "-c", "user.email=fixture@example.invalid",
                                        "-c", "core.hooksPath=/dev/null", *args], cwd=repo, env=ENV, text=True).strip()

    git("init", "-q", "-b", "main")
    old = "[Old](2026-02-28-original.md)"
    new = "[New](2026-02-28-current.md)"
    other = "[Other](2026-03-01-other.md)"
    guide = '[Read](guide%20with%20spaces.MD#one-more-1 "Title")'
    docs = {
        AGENT: "[Notes](knowledge/INDEX.md)\n",
        INDEX: f"[Root](../AGENTS.md) [Decisions](decisions/INDEX.md) {guide}\n",
        REGISTER: f"{old} {new} {other}\n",
        OLD: record(OLD, "replaced in part", f"{new} and {other}"),
        NEW: record(NEW, '"accepted" # confirmed', old),
        OTHER: record(OTHER, "accepted", old),
        GUIDE: ("# One more!\n\n## One more\n\n[Jump](#one%2Dmore)\n\n[Folder](decisions/)\n"
                "[Package](../templates/guide.md#package-id)\n[Named](<guide with spaces.MD#one-more>)\n"
                f"[Server]({outside}/example.md) [External](https://example.invalid/x#q) [Host](//example.invalid/)\n"),
        TEMPLATE: "# Package `ID`\n[Ignored](absent.md)\n[Back](../knowledge/guide%20with%20spaces.MD)\n",
        "PLAN.md": "[Task](knowledge/guide%20with%20spaces.MD)\n",
        ".worktree/other/notes.md": "[Unavailable](absent.md)\n",
        "tools/markdown_routes.py": "raise SystemExit('candidate code ran')\n",
    }

    def put(path, text):
        target = repo / path
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(text, encoding="utf-8")
        git("add", "-f", "--", path)

    for path, body in docs.items():
        put(path, body)
    git("commit", "-qm", "Valid links")
    base = git("rev-parse", "HEAD")
    count = 0

    def check(error=None, *, pin=None, also="", env=ENV, monitor=False):
        nonlocal count
        cmd = [sys.executable, "-I", "-B"]
        if monitor:
            # Observe the exercised Python paths as well as a positive control.
            cmd.extend(["-c", PROBE, str(outside), str(repo / ".worktree")])
        cmd.extend([TOOL, "--commit", pin] if pin is not None else [TOOL, "--index"])
        index = repo / ".git/index"
        before = index.read_bytes()
        result = subprocess.run(cmd, cwd=repo, env=env, text=True, capture_output=True, timeout=15)
        if (index.read_bytes() != before or "Traceback" in result.stderr
                or (result.returncode != 0) != bool(error)
                or (error and (error not in result.stderr or also not in result.stderr))
                or (not error and f"PASS {pin or 'index'}:" not in result.stdout)):
            raise AssertionError((cmd, error, also, result))
        count += 1

    def case(path, body, error, **options):
        put(path, body)
        check(error, **options)
        put(path, docs[path])

    check(pin=base, monitor=True)
    check(monitor=True)
    check("full local commit", pin=base[:10])
    check("unredirected", env=ENV | {"GIT_INDEX_FILE": str(temp / "fake")})
    case(AGENT, "# No routes\n", "AGENTS.md: unreachable")
    case(INDEX, docs[INDEX].replace("[Root](../AGENTS.md)", ""), "knowledge/INDEX.md: unreachable", also=AGENT)
    for example in ("", "![Image](guide%20with%20spaces.MD)", "[](guide%20with%20spaces.MD)",
                    "`" + guide + "`", "    " + guide, "<!-- " + guide + " -->",
                    ">     " + guide, "-     " + guide, "1.     " + guide, "> -     " + guide,
                    "> ~~~md\n> " + guide + "\n> ~~~", "- ~~~\n  " + guide + "\n  ~~~",
                    "<pre>\n" + guide + "\n</pre>", "<code>" + guide + "</code>",
                    "[&nbsp;](guide%20with%20spaces.MD)", "here <!--\n" + guide + "\n-->", "```md\n" + guide + "\n```",
                    "~~~~\n" + guide + "\n~~~\n" + guide + "\n~~~~", "\\" + guide):
        # The task plan and an installed page also link to this guide. Neither may rescue it.
        case(INDEX, docs[INDEX].replace(guide, "\n" + example), "AGENTS.md: unreachable", also="knowledge/INDEX.md: unreachable")
    # Each quote consumes one optional separator before up to three spaces of indentation.
    for quote in (">", ">    >"):
        for indent in range(5):
            prefix = quote + " " * indent
            case(INDEX, docs[INDEX].replace(guide, "\n" + prefix + guide), None)
            fence = f"\n{prefix}~~~md\n{quote} {guide}\n{prefix}~~~"
            case(INDEX, docs[INDEX].replace(guide, fence), "unreachable")
        case(INDEX, docs[INDEX].replace(guide, "\n" + quote + "     " + guide), "unreachable")
    # A fence can open in a list inside a quote. Its closer inherits the item's indentation.
    for prefix, continuation in (("10. ", "    "), ("  * ", "    "), (">    - ", ">      "), ("> 10. ", ">     ")):
        example = f"\n{prefix}~~~md\n{continuation}{guide}\n{continuation}~~~\n"
        case(INDEX, docs[INDEX].replace(guide, example), "unreachable")
        case(INDEX, docs[INDEX].replace(guide, example + "\n" + guide), None)
    case(INDEX, docs[INDEX].replace(guide, "[`Guide`](guide%20with%20spaces.MD)"), None)
    case(INDEX, docs[INDEX] + "[x][ref]\n[ref]: missing.md\n", "use inline destinations")
    case(INDEX, docs[INDEX].replace(guide, "[]("), "unsupported inline link")
    case(INDEX, docs[INDEX].replace("#one-more-1", "#one-more-2"), "missing heading")
    case(TEMPLATE, "# Wrong\n", "missing heading")
    case(GUIDE, docs[GUIDE].replace("#package-id", "#package-code"), "missing heading")
    case(GUIDE, docs[GUIDE] + "\n[Unknown](#absent)\n```\n## Absent\n```\n", "missing heading")
    case(GUIDE, docs[GUIDE] + "\n[Unknown](#hidden)\n<!--\n## Hidden\n-->\n", "missing heading")
    case(GUIDE, docs[GUIDE] + "\n[Missing](gone.md)\n", "missing or excluded")
    case(GUIDE, docs[GUIDE] + "\n[Outside](%2e%2e/../x.md)\n", "invalid relative link")
    case(GUIDE, docs[GUIDE] + "\n[Other](../.worktree/other/notes.md)\n", "missing or excluded", monitor=True)
    case(GUIDE, docs[GUIDE] + "\n[Task](../PLAN.md)\n", "missing or excluded")
    case(GUIDE, docs[GUIDE].replace("decisions/", "missing/"), "missing or excluded")
    case(REGISTER, docs[REGISTER].replace(new, "<!-- " + new + " -->"), "missing direct decision", also=NEW)
    case(REGISTER, docs[REGISTER].replace(other, "`" + other + "`"), "missing direct decision", also=OTHER)
    case(OLD, record(OLD, "replaced", new), None)
    case(OLD, record(OLD, "proposed", "Pending"), None)
    case(REGISTER, docs[REGISTER].replace(new, "\n>     " + new + "\n"), "missing direct decision", also=NEW)
    case(OLD, record(OLD, "replaced", ">     " + new), "possible successor")
    case(OLD, record(OLD, "replaced", old), "possible successor")
    case(OLD, record(OLD, "replaced", "<!-- " + new + " -->\n## Other\n" + new), "possible successor")
    case(OLD, record(OLD, "replaced", "  ## Evidence\n" + new), "possible successor")
    put(OLD, record(OLD, "replaced", new))
    case(NEW, record(NEW, "proposed", old), "possible successor")
    put(OLD, docs[OLD])
    for change, error in (("2026-02-29", "real YYYY"), ("2026-03-01", "real YYYY"),
                          ("20260228", "real YYYY"), ("", "real YYYY")):
        case(OLD, docs[OLD].replace("date: 2026-02-28", "date: " + change), error)
    for status in ("", "replaced in parts", "Accepted", "null", "accepted\nstatus: proposed", "' accepted '"):
        case(OLD, record(OLD, status, new), "duplicate field" if "\n" in status else "recognized status")
    case(OLD, docs[OLD].replace("title: \"Case\"", "title: # todo"), "expected a title")
    case(OLD, docs[OLD].split("---\n")[-1], "filename and frontmatter")
    bad = OLD.replace("original", "Mixed_Case")
    put(bad, docs[OLD])
    case(REGISTER, docs[REGISTER] + "[Bad](2026-02-28-Mixed_Case.md)\n", "dated decision filename")
    git("update-index", "--force-remove", "--", bad)

    # A cycle and a downstream note need one visible incoming edge.
    put("knowledge/a.md", "[B](b.md) [Child](c.md)\n")
    put("knowledge/b.md", "[A](a.md)\n")
    put("knowledge/c.md", "# Child\n")
    check("knowledge/a.md", also="knowledge/c.md")
    put(INDEX, docs[INDEX] + "[Overview](a.md)\n")
    check()
    redirect = repo / "alias.md"
    redirect.symlink_to(outside / "example.md")
    git("add", "alias.md")
    check("regular Markdown", monitor=True)
    git("update-index", "--force-remove", "--", "alias.md")

    # A path reserved with add -N is missing from the next commit. An empty staged file is real.
    reserved = repo / "reserved.md"
    reserved.write_text("# Unstaged\n")
    git("add", "-N", "--", reserved)
    put(AGENT, docs[AGENT] + "[New](reserved.md)\n")
    check("missing or excluded", also="reserved.md")
    git("commit", "-qm", "Intent only")
    check("missing or excluded", also="reserved.md", pin=git("rev-parse", "HEAD"))
    put("reserved.md", "")
    check()
    git("commit", "-qm", "Stage an empty file")
    check(pin=git("rev-parse", "HEAD"))
    docs[AGENT] += "[New](reserved.md)\n"

    # A repair in the checkout cannot rescue bad staged or committed content.
    put(AGENT, "[Lost](missing.md)\n")
    (repo / AGENT).write_text(docs[AGENT])
    check("missing or excluded")
    git("commit", "-qm", "Missing target")
    broken = git("rev-parse", "HEAD")
    put(AGENT, docs[AGENT])
    git("replace", broken, base)
    check("missing or excluded", pin=broken)
    check(pin=base)
    check()
    # A missing non-Markdown object should fail even when the path exists in the index.
    put("linked.txt", "Unique target\n")
    put(AGENT, docs[AGENT] + "[Text](linked.txt)\n")
    check()
    oid = git("rev-parse", ":linked.txt")
    (repo / ".git/objects" / oid[:2] / oid[2:]).unlink()
    check("FAIL")
    print(f"PASS {count} maintainer navigation and decision checks")


PROBE = """
import os, runpy, sys
blocked = sys.argv[1:3]
def inspect(path):
    if isinstance(path, int):
        return
    name = os.path.abspath(os.fsdecode(path))
    if any(name == p or name.startswith(p + os.sep) for p in blocked):
        raise AssertionError("outside access " + name)
def wrap(original):
    def checked(path, *args, **kwargs):
        inspect(path)
        return original(path, *args, **kwargs)
    return checked
for field in ('stat', 'lstat', 'readlink'):
    setattr(os, field, wrap(getattr(os, field)))
def audit(event, args):
    if event in ('open', 'os.scandir', 'os.listdir') and args[0] is not None:
        inspect(args[0])
    if event.startswith("socket."):
        raise AssertionError(event)
sys.addaudithook(audit)
for target in blocked:
    for call in (os.stat, open):
        try:
            call(target)
        except AssertionError:
            continue
        raise AssertionError("monitor missed control")
sys.argv = sys.argv[3:]
runpy.run_path(sys.argv[0], run_name="__main__")
"""


if __name__ == "__main__":
    with tempfile.TemporaryDirectory(dir="/tmp") as scratch:
        exercise(Path(scratch))
