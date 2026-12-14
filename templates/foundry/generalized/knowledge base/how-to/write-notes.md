---
title: Writing and reading knowledge-base notes
created: 2026-11-11
updated: 2026-12-13
tags: [procedure, knowledge-base, process]
status: draft
source: Foundry generalized template, AGENTS.md knowledge base rules and note templates at the installed revision
---

# Writing and reading knowledge-base notes

## When to use

Use this guide to find, create or update a knowledge note. For an inquiry, follow [How to read](#how-to-read) and report what you found without editing.

## Steps

1. Check [edit permissions](../../AGENTS.md#knowledge-base) before changing a protected note. Search for the existing owner.
2. Choose a [note template](../INDEX.md#note-templates) for a new record. Follow the [rules](#rules) and [guidance for the record type](#when-to-write-what).
3. Register the note and verify the reader’s route. For a delegated architecture page, return the required links to the architect for registration.

### Layout

```
knowledge base/
├── INDEX.md          # map of the notes (start here)
├── gotchas.md        # Foundry behavior shared by systems and modules
├── architecture/     # dependency map, responsibilities and implementation index
├── principles/       # project rules and adoption status in _overview.md
├── topics/           # individual notes or <area>/_overview.md and its subjects
├── how-to/           # procedures someone will repeat
├── reference/        # lookup material: paths, ids, specs, conventions, rule extracts
├── decisions/        # YYYY-MM-DD-short-title.md, preserve the reasoning
├── features/         # requests, agreed behavior and results
├── bugs/             # open bug reports: <short-title>.md
│   └── fixed/        # fixed, wontfix and outdated reports; not indexed, found by search
├── archive/<area>/   # retired material for historical lookup
└── templates/        # starter files for each note type
```

There is no `inbox/`: file a note where it belongs. An area that retires moves whole to `archive/<area>/`, created then.

### Rules

- Give each note one subject and a lowercase-kebab-case filename. Copy the template to its destination. Fill the applicable fields and replace prompts with findings or explicit gaps. Remove unused optional prompts.
- Quote YAML text when a colon or number sign could introduce a mapping or comment. Use `YYYY-MM-DD` dates. Set `created` on creation and change `updated` on edits where the note uses these fields. Decisions use their own [dated format](#decision-records).
- Start topics, references and procedures as `draft`. Mark them `active` when ready for project use. Add `verified` only after checking the relevant claim against the named source or running the procedure. Record the date and identify the revision or edition checked. If the claim changes, recheck it or remove the stale date and identify the remaining gap.
- **Conclusions, not transcripts.** Link to code rather than paraphrasing it; write what a newcomer couldn't learn from five minutes with the code: why it's shaped this way, what depends on it, what is half-finished.
- **Links** use Markdown with a descriptive label and a path relative to the file containing the link. From `INDEX.md`, use `[Write notes](how-to/write-notes.md)`. From a topic subfolder, use `[Write notes](../../how-to/write-notes.md)`. Keep the `.md` extension and any section fragment.
- **Size:** topic notes under ~60 lines. When an area outgrows one file it becomes `topics/<area>/` with an `_overview.md` that links the rest. Reference notes may be longer.
- Register each note in the [index](../INDEX.md) or an area overview. Add a task and descriptive link to the matching table, or follow the local list format. Keep alphabetical sections alphabetical. Use topic overviews for their subfolders, the [architecture overview](../architecture/_overview.md) for subjects, [level indexes](../architecture/_overview.md#diagrams) for diagrams and the [principles overview](../principles/_overview.md) for rules. Keep gotchas alphabetical within their headings.
- Update the existing note that owns the subject. Follow the specific lifecycle for [decisions](#decision-records), [principles](../principles/_overview.md#adopt-or-revise-a-principle) and [feature and bug records](#when-to-write-what).
- **Example.** Record a shared interface in [Component boundaries](../architecture/component-boundaries.md), its rationale in the decision record and a test outcome in the feature record. Link the records so each fact has one owner.
- Keep every note, including retired records. Never delete one. Use `outdated` where the note type supports it and link the replacement when available. Move a retired area to `archive/<area>/`.
- **Decisions are replaced by a new record.** Preserve the original reasoning. Change the earlier record’s frontmatter when a later decision replaces it. Fixing a typo or a broken link is fine. Link the successor from the index and describe the scope of any partial replacement.
- Installed files may be served to clients. Summarize requests and decisions by role, date and channel. Exclude secrets (including passwords, keys and tokens), personal and account identifiers, private quotes and material the project lacks permission to distribute. Follow the [live evidence precautions](run-live-foundry-checks/run-live-foundry-checks.md#if-it-goes-wrong) for captures and traces.
- **Ask before** large restructures (moving or renaming many files).

### Decision records

Use [the decision template](../templates/decision.md) for choices evidenced in discussion, code, docs or git history. Keep the date and status in YAML frontmatter with `title` and `tags`. Write `Context`, `Decision`, `Alternatives` and `Consequences` as headings. Record what the evidence supports and mark missing evidence `TODO: unknown`.

- Use `proposed` while the choice is open. Mark it `accepted` only when adoption is evidenced. In Decision, state what the evidence establishes, when, the applicable scope and any exceptions. Adoption alone says nothing about delivery.
- Only an adopted successor can replace a decision. Trace later replacements to the current choice. Never point back to the same decision or form a cycle.
- For a full replacement, set `status: replaced` and `replaced_by: "YYYY-MM-DD-new-record.md"`. The value is the file path relative to the earlier decision.
- For a partial replacement, set `status: replaced in part` and add `replaced_by` and `replaced_part`. Describe what changed and what still applies. Check that principles citing the earlier decision rely only on its surviving scope.
- In the index, link the replacement, say what changed for a partial replacement and mark fully replaced records for historical reading.

### When to write what

- **Principle.** Follow [adoption and revision](../principles/_overview.md#adopt-or-revise-a-principle) and the [principle template](../templates/principle.md). New project rules start as drafts. Reserve `source: template` for the [unchanged defaults](../principles/_overview.md#inherited-defaults). Give each rule one file with a brief rationale, scope, observable checks and references. Link to it from workflows and architecture notes wherever it governs a step. Keep procedural steps, implementation evidence and dated reasoning in their owning notes.
- **Gotcha.** For a recurring trap, [record a gotcha](#record-a-gotcha) where affected readers will find it.
- **Decision:** you chose between real alternatives → `decisions/` from [the decision template](../templates/decision.md).
- **Feature.** Use the [feature template](../templates/feature.md) for a substantial request. Capture the agreement and observable acceptance criteria before describing the implementation. Follow [feature and bug evidence](#feature-and-bug-evidence).
- **Bug.** When edits are authorized, start a [bug report](../templates/bug.md) at the first symptom. Register it in the [index](../INDEX.md) under Open bugs or the local reports section while `open` or `investigating`. Follow [verification and resolution](#feature-and-bug-evidence).
- **How-to.** For a repeated task where order, decisions or recovery matter, follow [writing a procedure](#write-a-procedure).
- **Reference** ([template](../templates/reference.md)): lookup material that would bloat a topic note: paths, ids, formats, naming and text conventions, rule extracts, external limits.
- **Topic.** Use the [topic template](../templates/topic.md) to help the next reader find their way into an area. Refer to [the owning notes](architecture/author-architecture-notes.md#choose-the-owning-note) for details of shared contracts.

### Record a gotcha

Use [shared gotchas](../gotchas.md) for traps that affect both systems and modules. For package-specific findings, use the gotchas page in the installed package guide or the local topic that owns the behavior.

- Write one bullet per trap. Start with a bold symptom, name any version or condition that matters and give a practical check with an observable result. Link to the procedure or rule that owns the details.
- An active page is ready to consult. Warnings supplied by the template are advisory. For each locally confirmed finding, link the supporting bug, feature or test with the revision checked. Label pending observations. A procedure link alone provides no evidence of a local result.
- On upgrade, keep local examples, statuses and evidence at their existing paths. Identify incoming warnings as inherited when mixing them into local notes. Avoid a page-wide verification date for mixed findings.

### Write a procedure

1. Check for an existing owner. Obtain [approval](../../AGENTS.md#knowledge-base) before editing a procedure. Start a new one from the [how-to template](../templates/how-to.md).
2. Match the title to the action heading. Include `procedure` and the subject in `tags`. Name the origin and applicable version or revision in `source`. For shared instructions, identify the installed guidance they follow. Origin alone establishes neither approval nor execution.
3. Keep the four template headings in order. Use descriptive subheadings for branches, tables and handoffs. Preserve linked headings when revising a guide. List prerequisites, actions, an observable check and recovery steps. Link to the project's commands and any rule that governs a step.
4. Register the task where readers start. Link from [Commands](../../AGENTS.md#commands) when a row uses this procedure.
5. Keep `TODO: unverified` until a first check. Then identify the steps exercised, revision, outcome and remaining gaps. Link to the owning evidence. A link check alone cannot establish runtime behavior. Date `verified` only for the scope actually checked, following the [rules](#rules).

Keep existing project formats, approval history and evidence on upgrade. Leave unknown creation dates unset. Check with the user before replacing local instructions.

### Feature and bug evidence

Keep lasting results in the record before removing `PLAN.md`. Cite the tested revision and distinguish automated outcomes from [live observations](run-live-foundry-checks/run-live-foundry-checks.md#check-it-worked). Use that table once per tested build when runtime behavior matters. Record a contradictory observation as Fail and an unavailable check as Pending with a reason.

- **Features.** Start as `proposed`. Record the outcome of the request as `accepted` or `rejected`. Use `done` for the implemented scope. Report acceptance against each agreed criterion, merge, deployment and runtime results separately. If a required check fails or remains pending, identify the affected behavior as unverified.
- **Fixes.** Preserve unsuccessful attempts under Tried and failed. Follow [Verify a fix](commit-and-test.md#verify-a-fix) and record both observations in Fix, including the live-only case. Keep the report open if required evidence is missing or the case still fails. Use `fixed` only after successful verification.
- **Other resolutions.** For `wontfix` or `outdated`, record the reason under Resolution and omit unused fix prompts.
- **Closing a report.** Move it to `bugs/fixed/` and remove the open report’s index entry. Repair links from other notes and adjust links inside the moved report for the extra directory level. Retain historical references and record recurring lessons as gotchas.

### How to read

- Read only the notes the task needs, starting at `INDEX.md` and an area's `_overview.md`.
- Search before concluding that something isn't recorded: `rg -n -i "keyword" "knowledge base/"` (this covers `bugs/fixed/` and `archive/`).
- Check which record owns the subject, its approval status and any explicit replacement before comparing dates. A newer proposal cannot override an accepted decision. Establish shipped behavior from evidence at the stated revision. If sources still conflict, show the user the discrepancy and resolve it before relying on the disputed claim.
- Read `outdated` and `replaced` records for history. For `replaced in part`, use the successor for the affected part.
- A note describes the state on its date: check a path, branch, version or setting before relying on it.

## Check it worked

TODO: unverified in this project. Record the checked revision, outcome and remaining gaps.

Run this check from the project root with Python 3. A zero exit status means the structural checks passed. It checks relative Markdown targets, index coverage, template presence and navigation, standard bug locations, decision history and principle registration. It reads simple top-level frontmatter fields as used in the templates, including quoted status values and trailing comments. It does not validate arbitrary YAML. If an older index lacks an Open bugs section, it checks for a direct index entry instead.

The checker reads single-line Markdown links with plain or angle-bracketed destinations and optional titles. After moving a report, check both the links to it and the relative links inside it. In decision fields, unquoted `null` and `~` count as missing values. Confirm the surviving scope of a partial replacement with the owner.

For a retired principle, put only links to current local guidance on each `**Replacement**` line. The checker examines every successor. Draft notes and advisory gotchas cannot carry the obligation. Ordinary references to drafts are fine. Put examples on a separate line. The checker recognizes `gotchas.md` at the knowledge root and in `topics/system/` and `topics/module/`. Review renamed warnings by hand. Confirm approval and coverage for every replacement, including a legacy procedure without a status.

The check requires a matching template origin in the project catalog and compares each inherited principle’s path and text with the supplied defaults. If a comparison fails, check the installed template revision and follow [adoption and revision](../principles/_overview.md#adopt-or-revise-a-principle) for local changes. Keep the original comparison values. Confirm that copied prompts were replaced, local approval covers the stated scope and evidence supports each result. Follow changed section links from the installed entry point to check their headings. The checker skips fragments, fenced examples, four-space code blocks and inline code. Check deeply nested project lists by hand.

```bash
python3 - <<'CHECK'
from datetime import date
from hashlib import sha256
from pathlib import Path
import re
from urllib.parse import unquote, urlsplit

vault = Path("knowledge base").resolve()
repo = vault.parent
notes = set(vault.rglob("*.md"))
entry_files = ("AGENTS.md", "CODEX.md", "CODEX_PLANNER.md", "CODEX_ARCHITECT.md")
templates = {"topic.md", "how-to.md", "reference.md", "feature.md", "decision.md", "bug.md", "principle.md"}
decision_headings = ["Context", "Decision", "Alternatives", "Consequences"]
principles = vault / "principles"
catalog = principles / "_overview.md"
# Unchanged Foundry defaults, keyed by path relative to principles/.
template_hashes = {
    "architecture-first.md": "3d38522648fea8afe2c6cdd57d8785736cab2c25cbce3ec62a558b940f125490",
    "authorized-writes-and-safe-retries.md": "6697cba196ee7f0b3214b7f8ee1464f169fc38e381b718b197f14d83d4cd39d0",
    "information-visibility.md": "edaa710c201595662a40705c64401efae01fabeddae24fa92946070eabecf531",
    "languages.md": "52426b4a4b71d7b33c7a1050e4679614b4c73f8b1d65b769c2c2cfd54ed0b7ed",
    "public-module-api.md": "2047ad9eac33c599cdafb6056eef6533059b85389a10efcdd7eee7cc32a37cad",
    "refactor-pilot-and-caller-verification.md": "2f4d83a4b132fd13f33f7ff116be5918531abef5766dad8acdeba499e933921d",
    "regression-evidence.md": "ce72346be4a2225751381903983d4ae75e94aef9c12fcea7a0bbe62ea8e4320a",
    "reuse-existing-owners.md": "2ec78187cfacfe27d1ea8c459fab7390753f656732dc137c9f16de5b97e2e8fd",
    "saved-data-compatibility.md": "144d9c8b63d1d2ba8f13009ac6f35ec4c0407d8376037283f07e7772ee3a7055",
}
registrations = {}
catalog_links = {}
rules = {}
replacement_links = {}
# Only the three supplied paths are known to be advisory. Review local names separately.
invalid_replacements = {
    vault / "gotchas.md",
    vault / "topics/system/gotchas.md",
    vault / "topics/module/gotchas.md",
}
decisions = {}
successors = {}
bugs = {}
open_statuses = {"open", "investigating"}
closed_statuses = {"fixed", "wontfix", "outdated"}
index = vault / "INDEX.md"
main_links = set()
open_reports = set()
has_open_section = False
indexed = set()
errors = []

def visible_label(span):
    # A code label may have padding before the closing bracket.
    width = len(span[1])
    if span[0][width:-width].strip() and span.string[span.end():].lstrip(" \t").startswith("]("):
        return "code"
    return ""

def prose(document, first_line):
    fence = None
    margins = [0]
    empty_item = paragraph = False
    block_comment = inline_comment = False
    for number, raw in enumerate(document.splitlines(), first_line):
        # A block owns its entire closing line, even when it spans several lines.
        if block_comment:
            block_comment = "-->" not in raw
            continue
        if fence is not None:
            # A fence inside a list ends with its item or a matching closing fence.
            expanded = raw.expandtabs(4)
            content = expanded.lstrip(" ")
            indent = len(expanded) - len(content)
            if not content or indent >= margins[-1]:
                if indent < margins[-1] + 4 and content.startswith(fence) and not content.rstrip().strip(fence[0]):
                    fence = None
                continue
            fence = None

        if inline_comment:
            _, closed, raw = raw.partition("-->")
            if not closed:
                continue
            inline_comment = False
        elif raw.lstrip(" \t").startswith("<!--"):
            start = len(raw.partition("<!--")[0].expandtabs(4))
            while start < margins[-1]:
                margins.pop()
            if start < margins[-1] + 4:
                block_comment = "-->" not in raw
                empty_item = paragraph = False
                continue

        # Preserve text after an inline comment and the original list marker padding.
        marked = re.sub(r"<!--.*?-->", "\0", raw)
        if "<!--" in marked:
            marked = marked.partition("<!--")[0] + "\0"
            inline_comment = True
        before, comment, _ = marked.partition("\0")
        line = marked.replace("\0", "")
        expanded = line.expandtabs(4)
        content = expanded.lstrip(" ")
        indent = len(expanded) - len(content)
        if not content:
            if empty_item and (not comment or len(before.expandtabs(4)) < margins[-1]):
                margins.pop()
            empty_item = False
            paragraph = False
            continue
        empty_item = False

        # Removing a comment must not create whitespace after a list marker.
        item = re.match(r"(?:[-+*]|\d{1,9}[.)])( +|$)", content)
        column = len(before.expandtabs(4)) - indent if comment else None
        if item and column == item.start(1):
            item = None
        # A bare marker cannot interrupt a paragraph at the same margin.
        bare = item and item.end() == len(content) and not comment
        if bare and paragraph and indent >= margins[-1]:
            item = None
        divider = re.fullmatch(r"(?:\* *){3,}|(?:- *){3,}|(?:_ *){3,}", content)
        # A lone dash can underline a paragraph only within its current list item.
        underline = paragraph and not comment and re.fullmatch(r"(?:-+|=+) *", content)
        if item and indent < margins[-1]:
            underline = False
        if not paragraph or item or divider or underline or re.match(r"#{1,6}(?: |$)|[|>]|`{3}|~{3}", content):
            while indent < margins[-1]:
                margins.pop()

        # Indented code starts a block. It cannot interrupt a paragraph.
        if indent >= margins[-1] + 4:
            if not paragraph:
                continue
        else:
            if item and not divider and not underline:
                empty_item = bare
                spaces = 1 if empty_item else len(item[1])
                # Spaces after a comment do not contribute to the marker's padding.
                if column is not None and item.start(1) < column < item.end():
                    spaces = column - item.start(1)
                margins.append(indent + item.start(1) + (spaces if 1 <= spaces <= 4 else 1))
                if spaces > 4:
                    paragraph = False
                    continue
                content = content[item.end():]
            marker = re.match(r"(`{3,}|~{3,})(.*)", content)
            if marker and (marker[1][0] != "`" or "`" not in marker[2]):
                fence = marker[1]
                paragraph = False
                continue
            paragraph = bool(content) and not (divider or underline or re.match(r"#{1,6}(?: |$)|[|>]", content))
        yield number, re.sub(r"(?<![\\`])(`+)(?!`).*?(?<!`)\1(?!`)", visible_label, line)

def field_value(raw):
    # Match the entire quoted scalar before discarding a trailing YAML comment.
    text = raw.strip()
    quoted = re.fullmatch(r"""(?:"((?:[^"\\]|\\.)*)"|'((?:[^']|'')*)')(?:\s+#.*)?""", text)
    if quoted:
        return quoted[1] or quoted[2] or ""
    plain = re.split(r"(?:^|\s)#", text, maxsplit=1)[0].strip()
    return "" if plain.lower() in {"null", "~"} else plain

# Share the single-line link format across references, registrations and retirements.
inline_link = re.compile(
    r'(\\*)(!?)\[((?:[^\[\]\\]|\\.|\[[^\[\]]*\])*)\]\([ \t]*'
    r'(<[^<>]+>|(?:[^<>()\s\\]|\\.|\([^()]*\))+)'
    r"""(?:[ \t]+(?:"(?:[^"\\]|\\.)*"|'(?:[^'\\]|\\.)*'|\((?:[^()\\]|\\.)*\)))?[ \t]*\)"""
)

def note_links(line):
    if "](" not in line:
        return
    for link in inline_link.finditer(line):
        escapes, image, label, raw = link.groups()
        if len(escapes) % 2 and not image:
            continue
        url = urlsplit(raw.strip("<>"))
        path = unquote(url.path)
        local = not url.scheme and not url.netloc and path.endswith(".md")
        navigable = bool(label.strip()) and (not image or len(escapes) % 2 == 1)
        yield link[0], raw, path if local else None, navigable

for src in sorted(notes | {repo / name for name in entry_files}):
    document = body = src.read_text(encoding="utf-8")
    location = src.relative_to(repo)
    header = ""
    first_line = 1
    if re.match(r"---[ \t]*\n", body):
        block = re.match(r"---[ \t]*\n(.*?)^---[ \t]*(?:\n|\Z)", body, re.M | re.S)
        if not block:
            errors.append(f"{location}: unterminated frontmatter")
            continue
        header = block[1]
        first_line = block[0].count("\n") + 1
        body = body[block.end():]
    metadata = re.findall(r"^([a-z_]+)[ \t]*:[ \t]*(.*)$", header, re.M)
    fields = {key: field_value(value) for key, value in metadata}
    status = fields.get("status", "")
    duplicate_status = sum(key == "status" for key, _ in metadata) > 1
    if duplicate_status or status.strip() in {"draft", "outdated", "replaced"}:
        invalid_replacements.add(src)
    if src.parent in {vault / "bugs", vault / "bugs/fixed"}:
        if duplicate_status:
            errors.append(f"{location}: duplicate bug status")
        if status != status.strip() and status.strip() in open_statuses | closed_statuses:
            errors.append(f"{location}: remove whitespace inside quoted bug status")
        bugs[src] = status
    lines = list(prose(body, first_line))
    if src.parent == vault / "templates" and src.name in templates and not any(line.strip() for _, line in lines):
        errors.append(f"{location}: empty note template")
    indexing = src == index or src.name == "_overview.md"
    open_level = 0
    for number, line in lines:
        if src == index:
            heading = re.fullmatch(r" {0,3}(#{1,6})[ \t]+(.+?)(?:[ \t]+#+)?[ \t]*", line)
            if heading and len(heading[1]) <= open_level:
                open_level = 0
            if heading and heading[2].casefold() == "open bugs":
                has_open_section = True
                open_level = len(heading[1])
        retiring = (principles in src.parents and status == "outdated"
                    and re.match(r" {0,3}\*\*Replacement\*\*", line))
        targets = []
        for markup, raw, path, navigable in note_links(line):
            target = (src.parent / path).resolve() if path else None
            if retiring:
                targets.append((number, raw, target if navigable else None))
            if target is None:
                continue
            if path.startswith("/") or not target.is_file():
                errors.append(f"{location}:{number}: invalid Markdown target {raw}")
            elif indexing and navigable:
                indexed.add(target)
                if src == catalog:
                    catalog_links[number, markup] = target
                if src == index:
                    main_links.add(target)
                    if open_level:
                        open_reports.add(target)
        if retiring:
            if not targets or "](" in inline_link.sub("", line):
                errors.append(f"{location}:{number}: link the replacement guidance with inline Markdown links")
            replacement_links.setdefault(src, []).extend(targets)
        if re.search(r"(?<!\\)\[\[(?!\s*\d+d\d)[^\[\]]+\]\]", line):
            errors.append(f"{location}:{number}: use a relative Markdown link")

    if src == catalog:
        for number, line in lines:
            row = re.fullmatch(
                r"\|\s*((?:[^|\\]|\\.)+?)\s*\|\s*[^|\s][^|]*\|\s*(\w+)\s*\|"
                r"(?:\s*(template|local)\s*\|)?", line.strip())
            if not row or (number, row[1]) not in catalog_links:
                if line.lstrip().startswith("|") and "](" in line:
                    errors.append(f"{location}:{number}: expected principle, applicability, status and optional origin")
                continue
            target = catalog_links[number, row[1]]
            if target not in notes or principles not in target.parents or target == catalog:
                errors.append(f"{location}:{number}: expected a local principle")
                continue
            if target in registrations:
                errors.append(f"{location}:{number}: duplicate principle")
            # Older catalogs predate inheritance. Their entries stay local.
            registrations[target] = (row[2], row[3] or "local")
        continue
    if principles not in src.parents and src.parent != vault / "decisions":
        continue
    if principles in src.parents:
        if len(metadata) != len(fields) or not all(fields.get(key, "").strip() for key in ("title", "status", "tags", "updated")):
            errors.append(f"{location}: missing or duplicate principle fields")
        if fields.get("source") == "template":
            digest = sha256(document.encode()).hexdigest()
            if status != "active" or template_hashes.get(src.relative_to(principles).as_posix()) != digest:
                errors.append(f"{location}: template source requires an unchanged default at its supplied path")
        rules[src] = fields, lines
        continue
    decisions[src.relative_to(vault).as_posix()] = status
    if len(metadata) != len(fields) or not all(fields.get(key, "").strip() for key in ("title", "date", "status", "tags")):
        errors.append(f"{location}: missing or duplicate decision fields")
    try:
        decision_date = date.fromisoformat(fields.get("date", "")).isoformat()
    except ValueError:
        decision_date = ""
    if not decision_date or not src.name.startswith(f"{decision_date}-"):
        errors.append(f"{location}: decision date must match the filename")
    replacement = fields.get("replaced_by", "")
    scope = fields.get("replaced_part", "").strip()
    if status not in {"proposed", "accepted", "replaced", "replaced in part"}:
        errors.append(f"{location}: invalid decision status {status}")
    if status.startswith("replaced"):
        target = (src.parent / replacement).resolve()
        if Path(replacement).is_absolute() or target not in notes or target.parent != src.parent:
            errors.append(f"{location}: invalid replaced_by path {replacement!r}")
        else:
            successors[src] = target
    elif replacement:
        errors.append(f"{location}: replaced_by needs a replacement status")
    if bool(scope) != (status == "replaced in part"):
        errors.append(f"{location}: replaced_part must describe a partial replacement")
    headings = [line[3:] for _, line in lines if line.startswith("## ") and line[3:] in decision_headings]
    if headings != decision_headings:
        errors.append(f"{location}: expected {decision_headings}")
    if any(re.match(r"^(Date|Status):", line) for _, line in lines):
        errors.append(f"{location}: decision date and status belong in frontmatter")

# Follow full and partial replacements, including historical intermediate records.
visited = set()
for start in successors:
    path = set()
    current = start
    while current in successors and current not in visited:
        if current in path:
            errors.append(f"{current.relative_to(repo)}: decision replacement cycle")
            break
        path.add(current)
        current = successors[current]
    if current not in visited and decisions.get(current.relative_to(vault).as_posix()) == "proposed":
        errors.append(f"{start.relative_to(repo)}: proposed successor {current.name}")
    visited.update(path)

accepted = {"accepted", "replaced in part"}
def replacement(target):
    if target in invalid_replacements:
        return False
    if target in rules:
        return rules[target][0].get("status") == "active"
    if target.parent == repo:
        return target.name in entry_files
    if target not in notes or target == catalog:
        return False
    path = target.relative_to(vault)
    if path.parts[0] == "decisions":
        return decisions.get(path.as_posix()) in accepted
    return path.parts[0] not in {"templates", "archive"}

for src, (fields, lines) in rules.items():
    location = src.relative_to(repo)
    status = fields.get("status", "")
    if status not in {"draft", "active", "outdated"}:
        errors.append(f"{location}: invalid principle status")
    origin = "template" if fields.get("source") == "template" else "local"
    if registrations.get(src) != (status, origin):
        errors.append(f"{location}: missing or mismatched principles catalog status or origin")
    if status == "outdated":
        targets = replacement_links.get(src, [])
        if not targets:
            errors.append(f"{location}: link the replacement guidance")
        for number, raw, target in targets:
            if target is None or not replacement(target):
                errors.append(f"{location}:{number}: link the replacement guidance to a current local note, check {raw}")
    else:
        expected = ["Rule", "Rationale", "Scope", "Checks", "References"]
        sections = []
        for _, line in lines:
            if line.startswith("## "):
                sections.append((line[3:], []))
            elif sections and line.strip():
                sections[-1][1].append(line)
        if [name for name, _ in sections] != expected or any(not content for _, content in sections):
            errors.append(f"{location}: expected principle sections {expected} with content")
    source = fields.get("source", "")
    if status != "active" or source == "template":
        continue
    try:
        direct = source.startswith("user ") and date.fromisoformat(source[5:]).isoformat() == source[5:]
    except ValueError:
        direct = False
    if not direct and decisions.get(source) not in accepted:
        errors.append(f"{location}: expected dated user approval or an accepted local decision")

for note in sorted(notes - indexed - {vault / "INDEX.md"}):
    parts = note.relative_to(vault).parts
    if parts[0] not in {"templates", "archive"} and parts[:2] != ("bugs", "fixed"):
        errors.append(f"Missing index entry: {note.relative_to(vault)}")
for name in sorted(templates):
    template = vault / "templates" / name
    if not template.is_file():
        errors.append(f"Missing note template: {name}")
    elif template not in main_links:
        errors.append(f"INDEX.md: missing link to templates/{name}")

# A legacy index without a dedicated section can still list open reports directly.
for report, status in bugs.items():
    resolved = report.parent == vault / "bugs/fixed"
    if status in open_statuses:
        if resolved:
            errors.append(f"{report.relative_to(repo)}: move open report to bugs/")
        if report not in (open_reports if has_open_section else main_links):
            errors.append(f"{report.relative_to(repo)}: list under Open bugs")
    elif status in closed_statuses and not resolved:
        errors.append(f"{report.relative_to(repo)}: move to bugs/fixed/")
    if resolved and report in open_reports:
        errors.append(f"{report.relative_to(repo)}: remove resolved report from Open bugs")
if errors:
    raise SystemExit("\n".join(errors))
CHECK
```

## If it goes wrong

Use the reported path to check the link, index entry or status against the owning note. If local approval or history is unclear, stop and ask the user before replacing evidence or changing a rule. Repeat the check and open the repaired route from the index.

### Related

[Check and commit a package change](commit-and-test.md)
