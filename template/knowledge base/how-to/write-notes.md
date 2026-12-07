---
title: Writing and reading knowledge-base notes
created: 2026-11-11
updated: 2026-12-03
verified: 2026-11-21
tags: [knowledge-base, process]
status: active
source: moved out of AGENTS.md on 2026-11-11 (KB setup v4 upgrade); rewritten for KB setup v11 on 2026-11-18 and migrated to v13 on 2026-11-21
---

# Writing and reading knowledge-base notes

Start from the template for the note type. Register it in the main index or the relevant area overview. Keep conclusions, preserve decision history and link to the note that owns the current guidance.

## Layout

```
knowledge base/
├── INDEX.md          # map of the notes (start here)
├── gotchas.md        # non-obvious traps, under fixed headings
├── architecture/    # dependency map, responsibilities and implementation index
├── architecture-legacy/ # revision-pinned implementation views and their diagrams
├── principles/       # accepted project principles, indexed in _overview.md
├── topics/<area>/    # how an area is shaped and why: _overview.md + one note per subject
├── how-to/           # procedures someone will repeat
├── reference/        # lookup material: paths, ids, specs, conventions, rule extracts
├── decisions/        # YYYY-MM-DD-short-title.md, never rewritten
├── features/         # one record per feature built
├── bugs/             # open bug reports: <short-title>.md
│   └── fixed/        # fixed, wontfix and outdated reports; not indexed, found by search
├── archive/<area>/   # retired areas (dark-heresy/, workflow/); not kept up to date
└── templates/        # topic.md, how-to.md, reference.md, feature.md, decision.md, bug.md
```

There is no `inbox/`: file a note where it belongs. An area that retires moves whole to `archive/<area>/`, created then.

## Rules

- **One idea per file**, lowercase-kebab-case names; decisions start with their date. **Start from the template for the note type** and fill in its frontmatter.
- **Conclusions, not transcripts.** Link to code rather than paraphrasing it; write what a newcomer couldn't learn from five minutes with the code: why it's shaped this way, what depends on it, what is half-finished.
- **Links** use Markdown with a descriptive label and a path relative to the file containing the link. From `INDEX.md`, use `[Write notes](how-to/write-notes.md)`. From a topic subfolder, use `[Write notes](../../how-to/write-notes.md)`. Keep the `.md` extension and any section fragment.
- **Size:** topic notes under ~60 lines. When an area outgrows one file it becomes `topics/<area>/` with an `_overview.md` that links the rest. Reference notes may be longer.
- **Register every note**, alphabetically within its section. Use `INDEX.md` entries of the form `- [Title](path.md): summary. Read when: …`. Register each topic subfolder's notes in its own `_overview.md`, architecture notes in the [architecture overview](../architecture/_overview.md), baseline diagrams and subject notes in the [legacy architecture overview](../architecture-legacy/_overview.md), and principles in the [principles overview](../principles/_overview.md). Keep gotchas alphabetical within their headings.
- **Update, don't duplicate.** Edit the existing note and change `updated`. `verified:` changes only after a real check against the code.
- **Mounted eligibility example.** Update the ongoing contract and code owners in [Component boundaries](../architecture/component-boundaries.md#mounted-attack-eligibility), revision-specific observations in the [mounted pilot feature record](../features/rt-mounted-eligibility-pilot.md), and caller checks in the [attack caller parity record](../features/rt-attack-caller-parity.md#caller-and-return-map). Read accepted pilot scope in the [mounted eligibility decision](../decisions/2026-12-02-mounted-eligibility-pilot.md#decision). Link to those entries from the [architecture index](../architecture/_overview.md#task-index).
- **Never delete a note.** Set `status: outdated` and link the replacement, or move a retired area to `archive/<area>/`.
- **Decisions are replaced by a new record.** Preserve the original reasoning. Change the earlier record’s frontmatter when a later decision replaces it. Fixing a typo or a broken link is fine. Link the successor from the index and describe the scope of any partial replacement.
- **No secrets** (passwords, keys, tokens, personal IDs) and no rule-book text: Foundry serves these files to anyone who knows the path, and `master` is pushed to GitHub.
- **Ask before** large restructures (moving or renaming many files).

## Decision records

Use [the decision template](../templates/decision.md) for choices evidenced in discussion, code, docs or git history. Keep the date and status in YAML frontmatter with `title` and `tags`. Write `Context`, `Decision`, `Alternatives` and `Consequences` as headings. Record what the evidence supports and mark missing evidence `TODO: unknown`.

- Use `proposed` while the choice is open and `accepted` once it is adopted.
- For a full replacement, set `status: replaced` and `replaced_by: "YYYY-MM-DD-new-record.md"`. The value is the file path relative to the earlier decision.
- For a partial replacement, set `status: replaced in part` and add `replaced_by` and `replaced_part`. Describe exactly which part changed.
- In the index, link the replacement, say what changed for a partial replacement and mark fully replaced records for historical reading.

## When to write what

- **Principle.** Use the [reference template](../templates/reference.md) for a standing project rule the user has accepted. Give it one file with its scope, observable checks and sources. Link to it from workflows and architecture notes wherever it governs a step. Keep procedural steps, implementation evidence and dated reasoning in their owning notes.
- **Gotcha:** something surprised you, cost over ~15 minutes, or code looks wrong but is intentional → one bullet in [gotchas](../gotchas.md) under the right heading, linking the full story.
- **Decision:** you chose between real alternatives → `decisions/` from [the decision template](../templates/decision.md).
- **Feature:** behaviour added (not a one-line tweak) → `features/` from [the feature template](../templates/feature.md): the request in **Request**, the user's choices in **Decided**, what was built in **Behaviour**, what it deliberately doesn't do in **Out of scope**, then **Implementation** with "Checked in Foundry: yes / no" (passing tests don't show that anyone saw it work) and `status: done`.
- **Bug:** found → `bugs/` from [the bug template](../templates/bug.md), listed under *Open bugs* in the index. Fixing it starts with a failing test ([commit-and-test](commit-and-test.md)); in the same commit, record what didn't work under **Tried and failed**, complete **Fix** (cause, commit, test added), set `status: fixed`, move the file to `bugs/fixed/`, remove its index entry, and add the lesson to [gotchas](../gotchas.md) if it generalizes.
- **How-to** ([template](../templates/how-to.md)): a procedure someone will repeat, where a command line is not enough (several steps, an order that matters, a way to break something). Link it from the matching line in the entry files' Commands. A procedure you haven't seen work is marked `TODO: unverified`.
- **Reference** ([template](../templates/reference.md)): lookup material that would bloat a topic note: paths, ids, formats, naming and text conventions, rule extracts, external limits.
- **Topic** ([template](../templates/topic.md)): how an area is shaped and why, what depends on it, what is half-finished.

## How to read

- Read only the notes the task needs, starting at `INDEX.md` and an area's `_overview.md`.
- Search before concluding that something isn't recorded: `rg -n -i "keyword" "knowledge base/"` (this covers `bugs/fixed/` and `archive/`).
- Trust the note with the newer date, and tell the user when two notes contradict each other.
- Read `outdated` and `replaced` records for history. For `replaced in part`, use the successor for the affected part.
- A note describes the state on its date: check a path, branch, version or setting before relying on it.

## Check it worked

From the worktree root. Each block prints nothing, except where noted.

```bash
# The shared sections are identical in the three entry files
shared() { awk '/^## /{keep = ($0 == "## What this is" || $0 == "## Commands" || $0 == "## Hard rules" || $0 == "## Knowledge base")} keep' "$1"; }
diff <(shared CLAUDE.md) <(shared GEMINI.md)
diff <(shared CLAUDE.md) <(shared AGENTS.md)

# The three reviewers share one checklist
check() { awk '/^## /{keep = ($0 == "## What to check")} keep' "$1"; }
diff <(check .claude/agents/Reviewer.md) <(check .agents/agents/reviewer.md)
diff <(check .claude/agents/Reviewer.md) <(check .cursor/agents/reviewer.md)
```

Run the following check for relative Markdown targets, index coverage, templates and decision structure. It skips the historical [workflow snapshot](../archive/workflow/claude-md-2026-11-11-single-model.md), whose links are examples from when the file lived at the repository root. Fenced examples, inline code and Foundry dice are outside the link check.

```bash
python3 - <<'CHECK'
from datetime import date
from pathlib import Path
import re
from urllib.parse import unquote, urlsplit

vault = Path("knowledge base").resolve()
repo = vault.parent
notes = set(vault.rglob("*.md"))
entry_files = ("AGENTS.md", "CLAUDE.md", "GEMINI.md", "CODEX.md", "GROK.md")
snapshot = vault / "archive/workflow/claude-md-2026-11-11-single-model.md"
templates = {"topic.md", "how-to.md", "reference.md", "feature.md", "decision.md", "bug.md"}
decision_headings = ["Context", "Decision", "Alternatives", "Consequences"]
indexed = set()
errors = []

def prose(document, first_line):
    document = re.sub(r"<!--.*?(?:-->|\Z)", lambda comment: "\n" * comment[0].count("\n"), document, flags=re.S)
    fence = None
    for number, line in enumerate(document.splitlines(), first_line):
        marker = re.match(r"^ {0,3}(`{3,}|~{3,})(.*)$", line)
        if marker:
            ticks, tail = marker.groups()
            if fence is None:
                fence = ticks
            elif ticks.startswith(fence) and not tail.strip():
                fence = None
            continue
        if fence is None:
            yield number, re.sub(r"(?<![\\`])(`+)(?!`).*?(?<!`)\1(?!`)", "", line)

for src in sorted((notes - {snapshot}) | {repo / name for name in entry_files}):
    body = src.read_text()
    location = src.relative_to(repo)
    if body.startswith("---\n"):
        _, header, body = body.split("---\n", 2)
    else:
        header = ""
    first_line = header.count("\n") + 3 if header else 1
    lines = list(prose(body, first_line))
    indexing = src == vault / "INDEX.md" or src.name == "_overview.md"
    for number, line in lines:
        for raw in re.findall(r"\]\((<[^>]+>|[^()\s]+)\)", line):
            url = urlsplit(raw.strip("<>"))
            if url.scheme or url.netloc or not url.path.endswith(".md"):
                continue
            target = (src.parent / unquote(url.path)).resolve()
            if url.path.startswith("/") or not target.is_file():
                errors.append(f"{location}:{number}: invalid Markdown target {raw}")
            elif indexing:
                indexed.add(target)
        if re.search(r"(?<!\\)\[\[(?!\s*\d+d\d)[^\[\]]+\]\]", line):
            errors.append(f"{location}:{number}: use a relative Markdown link")

    if src.parent.name != "decisions":
        continue
    metadata = re.findall(r"^([a-z_]+):[ \t]*([^\n]*)$", header, flags=re.M)
    fields = {key: value.strip().strip("\"'") for key, value in metadata}
    if len(metadata) != len(fields) or not all(fields.get(key) for key in ("title", "date", "status", "tags")):
        errors.append(f"{location}: missing or duplicate decision fields")
    try:
        decision_date = date.fromisoformat(fields.get("date", "")).isoformat()
    except ValueError:
        decision_date = ""
    if not decision_date or not src.name.startswith(f"{decision_date}-"):
        errors.append(f"{location}: decision date must match the filename")
    status = fields.get("status", "")
    replacement = fields.get("replaced_by", "")
    scope = fields.get("replaced_part", "")
    if status not in {"proposed", "accepted", "replaced", "replaced in part"}:
        errors.append(f"{location}: invalid decision status {status}")
    if status.startswith("replaced"):
        target = (src.parent / replacement).resolve()
        if Path(replacement).is_absolute() or target not in notes or target.parent.name != "decisions":
            errors.append(f"{location}: invalid replaced_by path {replacement!r}")
    elif replacement:
        errors.append(f"{location}: replaced_by needs a replacement status")
    if bool(scope) != (status == "replaced in part"):
        errors.append(f"{location}: replaced_part must describe a partial replacement")
    headings = [line[3:] for _, line in lines if line.startswith("## ") and line[3:] in decision_headings]
    if headings != decision_headings:
        errors.append(f"{location}: expected {decision_headings}")
    if any(re.match(r"^(Date|Status):", line) for _, line in lines):
        errors.append(f"{location}: decision date and status belong in frontmatter")

for note in sorted(notes - indexed - {vault / "INDEX.md"}):
    parts = note.relative_to(vault).parts
    if parts[0] not in {"templates", "archive"} and parts[:2] != ("bugs", "fixed"):
        errors.append(f"Missing index entry: {note.relative_to(vault)}")
if {p.name for p in (vault / "templates").glob("*.md")} != templates:
    errors.append("Expected the six note templates")
if errors:
    raise SystemExit("\n".join(errors))
CHECK
```

## Related

- [commit-and-test](commit-and-test.md)
- [2026-11-18-kb-and-workflow-setup](../decisions/2026-11-18-kb-and-workflow-setup.md)
