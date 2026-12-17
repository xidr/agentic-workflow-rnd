---
title: Writing and reading knowledge-base notes
created: 2026-11-11
updated: 2026-12-17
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
3. Register the note and verify the reader’s route. For a delegated architecture page, return the required links to the assigning coordinator for registration.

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
├── roadmaps/         # initiative records and registry in _overview.md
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
- Register each Markdown note with a visible link in the [index](../INDEX.md) or an area’s `_overview.md`. Exempt the index itself and files under `templates/`, `archive/` and `bugs/fixed/` from this general rule. Register the overview itself the same way, following the chain back to the index. Cross-references from ordinary notes do not count. Add a task and descriptive link to the matching table, or follow the local list format. Keep alphabetical sections alphabetical. Use topic overviews for their subfolders, the [architecture overview](../architecture/_overview.md) for subjects, [level indexes](../architecture/_overview.md#diagrams) for diagrams and the [principles overview](../principles/_overview.md) for rules. Keep gotchas alphabetical within their headings.
- Update the existing note that owns the subject. Follow the specific lifecycle for [decisions](#decision-records), [principles](../principles/_overview.md#adopt-or-revise-a-principle) and [feature and bug records](#when-to-write-what).
- **Example.** Record a shared interface in [Component boundaries](../architecture/component-boundaries.md), its rationale in the decision record and a test outcome in the feature record. Link the records so each fact has one owner.
- Keep every note, including retired records. Never delete one. Use `outdated` where the note type supports it and link the replacement when available. Move a retired area to `archive/<area>/`.
- **Decisions are replaced by a new record.** Preserve the original reasoning. Update the earlier record’s [replacement history](#follow-replacements-by-clause) when a later decision replaces it. Fixing a typo or a broken link is fine. Link the successor from the index and describe the scope of any partial replacement.
- Installed files may be served to clients. Summarize requests and decisions by role, date and channel. Exclude secrets (including passwords, keys and tokens), personal and account identifiers, private quotes and material the project lacks permission to distribute. Follow the [live evidence precautions](run-live-foundry-checks/run-live-foundry-checks.md#if-it-goes-wrong) for captures and traces.
- **Ask before** large restructures (moving or renaming many files).

### Decision records

Use [the decision template](../templates/decision.md). Keep `title`, `date`, `status` and `tags` in frontmatter and the four headings in order. Start as `proposed` with blank adoption fields. Keep unresolved details explicit.

1. Establish [who can decide](coordinate-an-assignment.md#who-can-decide). Follow the [design and independent challenge steps](coordinate-an-assignment.md#resolve-a-contract-gap) for a contract gap. Keep protected edits subject to [user approval](../../AGENTS.md#knowledge-base).
2. Mark an evidenced adoption `accepted`. Set `adopted_by` to `user`, `coordinator` for a delegated technical choice, or `mixed` for both. In `authority_ref`, give a safe reference to the dated approval or mandate. Under Decision identify the reviewed revision, covered clauses, callers, exclusions, exceptions, rationale, review evidence and who may replace each part. Separate decisions where scopes can change independently.
3. Link the owning contract and register the decision in the [index](../INDEX.md). [Verify the committed route](coordinate-an-assignment.md#verify-the-committed-record) and compare the exact terms with the evidence. A technical adoption can settle the design within a mandate. It grants no permissions, waives no review and supplies no evidence of delivery.

#### Follow replacements by clause

Preserve the original reasoning. Use only adopted successors. Never create cycles or assign overlapping scopes to different successors. For a single full replacement set `status: replaced` and `replaced_by: YYYY-MM-DD-new-record.md` relative to the original. For a partial replacement use `status: replaced in part`, set `replaced_by` to the first successor and describe the first change in `replaced_part`.

For mixed authority or partial changes, list every scope once in frontmatter, for example `clauses: storage access`. Use stable lowercase identifiers starting with a letter, with digits and hyphens allowed. Reserve level-three headings under Decision for these IDs. Under Decision give each its own heading, authority and outcome on separate lines. For example, after replacing storage alone, keep these fields in the original frontmatter and both clauses under Decision.

```yaml
status: replaced in part
adopted_by: mixed
authority_ref: task 17 and approval 42
clauses: storage access
replaced_by: 2026-12-16-storage.md
replaced_part: Storage format under task 17.
```

```markdown
### storage

Store the ID on the item.

**Authority** coordinator | task 17, design grant

**Successor** [Change storage](2026-12-16-storage.md)

### access

Only owners may read the ID.

**Authority** user | approval 42

**Successor** current
```

- Keep the scope and terms under each heading. Replace `current` with one link to the successor filename when that clause changes. Use the same ID in a successor covering multiple clauses. A single-scope successor covers just one linked clause. A successor taking over several clauses must name each ID. A whole-record link still covers all the successor's clauses if it is split later. Preserve the original user authority across that split. Trace every branch, including intermediate records. Check for overlapping wording even when the IDs differ. A user clause requires a fresh user grant for its replacement.
- Keep the first `replaced_by` and its meaning through later changes. Mark the original `replaced` only when every clause has a successor. Retain the first `replaced_part` description for history. Link each successor from the index and identify changed and surviving terms there. Give readers following only the first link an explicit handover before relying on the result.
- Preserve legacy formats and known obligations. Before extending an old record, verify its scope and authority against the approved inventory. Add a mapping only with evidence, retaining the existing link and history. Hold disputed changes until resolved.

### When to write what

- **Principle.** Follow [adoption and revision](../principles/_overview.md#adopt-or-revise-a-principle) and the [principle template](../templates/principle.md). New project rules start as drafts. Reserve `source: template` for the [unchanged defaults](../principles/_overview.md#inherited-defaults). Give each rule one file with a brief rationale, scope, observable checks and references. Link to it from workflows and architecture notes wherever it governs a step. Keep procedural steps, implementation evidence and dated reasoning in their owning notes.
- **Gotcha.** For a recurring trap, [record a gotcha](#record-a-gotcha) where affected readers will find it.
- **Decision:** you chose between real alternatives → `decisions/` from [the decision template](../templates/decision.md).
- **Roadmap.** [Choose and maintain an initiative record](manage-a-roadmap.md). Register the existing owner in the [roadmap overview](../roadmaps/_overview.md) or start from the [roadmap template](../templates/roadmap.md). Keep progress separate from approvals and contracts.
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

Keep known results and open checks in the [surviving record](manage-a-roadmap.md#retire-a-plan-without-losing-work) before removing `PLAN.md`. Cite the tested revision and distinguish automated outcomes from [live observations](run-live-foundry-checks/run-live-foundry-checks.md#check-it-worked). Use that table once per tested build when runtime behavior matters. Tie each observation to its actual setup. A contradictory observation is Fail. Give each required but unrun case a Pending row with its intended setup, reason and next action.

After candidate freeze, keep subsequent observations, review results and the next required action in the [surviving report](deploy-to-live.md#record-the-outcome) outside the candidate. Leave its status and contents unchanged. Updating a project note, changing a status or moving a report later needs a separately authorized and reviewed change.

- **Features.** Start as `proposed`. Record the outcome of the request as `accepted` or `rejected`. Use `done` for the implemented scope. Report acceptance against each agreed criterion, merge, deployment and runtime results separately. If a required check fails or remains pending, identify the affected behavior as unverified.
- **Fixes.** Preserve unsuccessful attempts under Tried and failed. Follow [Verify a fix](commit-and-test.md#verify-a-fix) and record both observations in Fix or the surviving report after freeze, including the live-only case. A reproduced defect still has a failing behavior result. Record the two outcomes separately. Keep the report open if required evidence is missing or the case still fails. Use `fixed` only after successful verification.
- **Other resolutions.** For `wontfix` or `outdated`, record the reason under Resolution and omit unused fix prompts.
- **Unfamiliar or missing status.** Preserve the report and compare its meaning with the project's approved workflow. Review [Pending notices](#check-it-worked) before relying on the status for adoption or closure.
- **Closing a report.** [Transfer any active checkpoint](manage-a-roadmap.md#retire-a-plan-without-losing-work) first. Move it to `bugs/fixed/` and remove the open report’s index entry. Repair links from other notes and adjust links inside the moved report for the extra directory level. Retain historical references and record recurring lessons as gotchas.

### How to read

- Read only the notes the task needs, starting at `INDEX.md` and an area's `_overview.md`.
- Search before concluding that something isn't recorded: `rg -n -i "keyword" "knowledge base/"` (this covers `bugs/fixed/` and `archive/`).
- Check which record owns the subject, its approval status and any explicit replacement before comparing dates. A newer proposal cannot override an accepted decision. Establish shipped behavior from evidence at the stated revision. If sources still conflict, [resolve findings](coordinate-an-assignment.md#resolve-findings) and hold the disputed claim. Escalate unresolved authority or intent with a recommendation.
- Read `outdated` and `replaced` records for history. For `replaced in part`, use the successor for the affected part.
- A note describes the state on its date: check a path, branch, version or setting before relying on it.

## Check it worked

TODO: unverified in this project. Record the checked revision, outcome and remaining gaps.

Confirm the real package root independently from the assignment and work from that directory on a stable copy. Check each component before opening this guide or any entry file. If a path may be redirected, obtain the checker from a separate trusted copy of the intended revision. Review the code and use a trusted Python 3 interpreter in isolated mode as shown. Stop and recheck if files change during the run.

The checker uses the package directory as its boundary. It inspects the vault, the four entry files and an optional root plan. It rejects symlinks in the vault or along a checked path, even if the destination is internal. It skips a linked optional plan with a review notice. An explicit Markdown link to it still fails. Unrelated paths such as IDE links are outside the inventory. Keep local exceptions pending review. Use relative links within the package. External web links are never fetched.

A zero exit status means the structural checks passed. It checks relative Markdown targets, index coverage, template presence and navigation, standard bug locations, decision history, principle registration and roadmap structure. It reads simple top-level frontmatter fields as used in the templates, including quoted status values and trailing comments. It does not validate arbitrary YAML. If an older index lacks an Open bugs section, it checks for a direct index entry instead.

Read standard error even on success. A **Pending bug status** notice identifies a missing or unfamiliar state. Hold dependent adoption or closure until the owner confirms the meaning against an approved rule. Other work can continue. Keep stricter local checks. A notice alone leaves the exit code at zero. Independent errors still fail the check.

This applies to Markdown reports directly in `bugs/` and `bugs/fixed/`. Reserve `_overview.md` for navigation in either folder. Check its links as usual. Preserve local names and reconcile conflicting uses before adopting these conventions. Never infer a state from the folder or silently rewrite an older record.

A link from Open bugs to `bugs/fixed/` fails even when the status is unclear. Confirm the meaning before changing either the listing or the report. Resolve duplicate status fields with the owner. Never choose between them by position.

The checker follows registration links starting at `INDEX.md`. It visits each reachable overview once. Drafts and retained decisions in the regular layout need a route. Material under `archive/`, `bugs/fixed/` or `templates/` cannot register other notes. The checker still validates links in those directories. Keep the required direct index entries for the supplied templates, open reports and decision successors, and the prescribed principle and roadmap tables.

The checker reads single-line Markdown links with plain or angle-bracketed destinations and optional titles. After moving a report, check both the links to it and the relative links inside it. In decision fields, unquoted `null` and `~` count as missing values. Confirm the surviving scope of a partial replacement with the owner.

Treat each **unknown provenance** or **legacy** notice as pending comparison. Check local plans, checkpoint formats, IDs and dependencies under their own conventions. Reconcile all resume routes before continuing. This check has no approved baseline. Compare the records, registrations, sources, inherited hashes and checker itself with the prior approved revision. Identify additions, edits, removals and reclassifications regardless of dates. Require adoption fields on new adoptions. Unchanged legacy decisions can document existing obligations. For any new protected action, independently verify user approval for the exact wording, exceptions and surviving clauses against the trusted source and current restrictions. Hold disputed work.

For a retired principle, put only links to current local guidance on each `**Replacement**` line. The checker examines every successor. Drafts, advisory gotchas, roadmaps and task records cannot carry the obligation. Check the registry, local aliases and mixed-use notes manually. For either an active source or retirement link on a mixed-use decision page cite only an explicitly named, surviving user clause by its fragment. Verify that grant separately. Progress and unscoped links on that page cannot carry the obligation. For an existing unscoped legacy source on an active or retired rule, preserve the original obligation pending comparison with the approved inventory. The warning cannot authorize a new citation. Registration neither withdraws approval nor gives progress updates any authority. Ordinary references to drafts are fine. Put examples on a separate line. The checker recognizes `gotchas.md` at the knowledge root and in `topics/system/` and `topics/module/`. Review renamed warnings by hand. Confirm approval and coverage for every replacement, including a legacy procedure without a status.

The check requires a matching template origin in the project catalog and compares each inherited principle’s path and text with the supplied defaults. If a comparison fails, check the installed template revision and follow [adoption and revision](../principles/_overview.md#adopt-or-revise-a-principle) for local changes. Keep the original comparison values. Confirm that copied prompts were replaced, local approval covers the stated scope and evidence supports each result. Follow changed section links from the installed entry point to check their headings. Except for clause IDs in protected citations, check fragments by hand. The checker skips fenced examples, four-space code blocks and inline code. Check deeply nested project lists by hand.

```bash
python3 -I - <<'CHECK'
from datetime import date
from hashlib import sha256
from pathlib import Path
import os
import re
import stat
import sys
from urllib.parse import unquote, urlsplit

# Work from the independently verified package root, on a stable tree.
repo = Path.cwd()
vault = repo / "knowledge base"

def file_kind(path):
    """Call only for a direct child of a checked directory."""
    try:
        info = path.lstat()
    except FileNotFoundError:
        return "missing"
    except OSError:
        return "inaccessible"
    if stat.S_ISLNK(info.st_mode) or getattr(info, "st_file_attributes", 0) & stat.FILE_ATTRIBUTE_REPARSE_POINT:
        return "symlink"
    if stat.S_ISDIR(info.st_mode):
        return "directory"
    return "file" if stat.S_ISREG(info.st_mode) else "special file"

def stop(path, reason):
    raise SystemExit(f"{path.relative_to(repo)}: {reason}")

def document_target(parent, path):
    """Check each component before descent, even one followed by '..'."""
    if not path or path.startswith("/") or "\\" in path or "\0" in path:
        return None
    parts = path.split("/")
    for i, part in enumerate(parts):
        if part in {"", "."}:
            continue
        if part == "..":
            if parent == repo:
                return None
            parent = parent.parent
            continue
        if re.match(r"[a-zA-Z]:", part) or part.lower().startswith("file:"):
            return None
        parent = parent / part
        kind = file_kind(parent)
        if kind == "symlink":
            errors.append(f"{parent.relative_to(repo)}: review symlink before using this path")
        if i == len(parts) - 1:
            return parent if kind == "file" and os.access(parent, os.R_OK) else None
        if kind != "directory":
            return None
    return None

def inventory():
    kind = file_kind(vault)
    if kind != "directory":
        stop(vault, f"expected a real directory, found {kind}")
    pending = [vault]
    while pending:
        folder = pending.pop()
        try:
            children = sorted(folder.iterdir())
        except OSError:
            stop(folder, "cannot enumerate directory")
        for child in children:
            kind = file_kind(child)
            if kind in {"symlink", "inaccessible", "missing"}:
                stop(child, f"review {kind} entry before checking the vault")
            if child.name.lower().endswith(".md"):
                if kind != "file":
                    stop(child, f"expected a regular document, found {kind}")
                yield child
            elif kind == "directory":
                pending.append(child)

notes = set(inventory())
entry_files = ("AGENTS.md", "CODEX.md", "CODEX_PLANNER.md", "CODEX_ARCHITECT.md")
templates = {"topic.md", "how-to.md", "reference.md", "feature.md", "decision.md", "bug.md", "principle.md", "roadmap.md"}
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
note_fields = {}
note_lines = {}
decisions = {}
authorities = {}
successors = {}
bugs = {}
open_statuses = {"open", "investigating"}
closed_statuses = {"fixed", "wontfix", "outdated"}
index = vault / "INDEX.md"

def needs_registration(note):
    parts = note.relative_to(vault).parts
    return parts[0] not in {"templates", "archive"} and parts[:2] != ("bugs", "fixed")

required_notes = {note for note in notes if needs_registration(note)}
routes = {note: set() for note in required_notes if note.name == "_overview.md"}
routes[index] = set()
main_links = routes[index]
open_reports = set()
has_open_section = False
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

def markdown_path(raw):
    """None skips non-document references. An empty path signals an invalid target."""
    try:
        url = urlsplit(raw.strip("<>"))
        if url.scheme:
            return "" if url.scheme == "file" or len(url.scheme) == 1 else None
        path = unquote(url.path, errors="strict")
    except ValueError:
        return ""
    if url.netloc or path.startswith(("/", "\\")) or re.match(r"(?i)(?:[a-z]|file):", path):
        return ""
    return path if path.lower().endswith(".md") else None

def note_links(line):
    if "](" not in line:
        return
    for link in inline_link.finditer(line):
        escapes, image, label, raw = link.groups()
        if len(escapes) % 2 and not image:
            continue
        navigable = bool(label.strip()) and (not image or len(escapes) % 2 == 1)
        yield link[0], raw, markdown_path(raw), navigable

def clause_history(src, fields, lines, first):
    """Return original authorities and outgoing edges by clause. Empty ID means one scope."""
    location = src.relative_to(repo)
    status = fields.get("status", "")
    party = fields.get("adopted_by", "")
    reference = fields.get("authority_ref", "").strip()
    ids = fields.get("clauses", "").split()
    if status == "proposed":
        if party or reference:
            errors.append(f"{location}: proposed decision cannot claim adopted_by or authority_ref")
        return {}, {}
    if not {"adopted_by", "authority_ref", "clauses"}.intersection(fields):
        print(f"{location}: unknown provenance, compare with the approved inventory", file=sys.stderr)
        return {"": "unknown"}, {"": first} if first else {}
    if party not in {"user", "coordinator", "mixed"} or not reference:
        errors.append(f"{location}: expected adopted_by and authority_ref for adoption")
    if not ids:
        if party == "mixed" or status == "replaced in part" or "clauses" in fields:
            errors.append(f"{location}: missing clause IDs")
        if any(line.startswith(("**Authority**", "**Successor**")) for _, line in lines):
            errors.append(f"{location}: clause history requires clause IDs")
        return {"": party}, {"": first} if first else {}

    # Every named scope needs exactly one authority and one current or replaced outcome.
    owners, changes = {}, {}
    sections = {}
    clause = None
    recording = False
    for _, line in lines:
        if line.startswith("## "):
            recording = line == "## Decision"
            clause = None
        elif recording and line.startswith("### "):
            clause = line[4:].strip()
            if clause in sections:
                errors.append(f"{location}: duplicate clause {clause}")
            sections[clause] = []
        elif line.startswith(("**Authority**", "**Successor**")):
            if clause is None:
                errors.append(f"{location}: unassigned clause history")
            else:
                sections[clause].append(line.strip())
    if (set(ids) != sections.keys() or len(ids) != len(sections)
            or not all(re.fullmatch(r"[a-z][a-z0-9-]*", key) for key in ids)):
        errors.append(f"{location}: missing, duplicate or invalid clause IDs")
    for key, entries in sections.items():
        owner = re.fullmatch(r"\*\*Authority\*\* (user|coordinator) \| \S.*", entries[0]) if entries else None
        if not owner or len(entries) != 2 or not entries[1].startswith("**Successor** "):
            errors.append(f"{location}: expected one authority and successor per clause {key}")
            continue
        owners[key] = owner[1]
        outcome = entries[1][len("**Successor** "):]
        if outcome != "current":
            link = inline_link.fullmatch(outcome)
            if not link or link[1] or link[2] or not link[3].strip() or not re.fullmatch(r"[^/#?<>]+\.md", link[4]):
                errors.append(f"{location}: invalid successor for clause {key}")
            else:
                target = document_target(src.parent, markdown_path(link[4]))
                if target is None or target.parent != src.parent:
                    errors.append(f"{location}: invalid successor for clause {key}")
                else:
                    changes[key] = target
    expected = {"user", "coordinator"} if party == "mixed" else {party}
    if set(owners.values()) != expected:
        errors.append(f"{location}: clause authorities disagree with adopted_by")
    if first and first not in changes.values():
        errors.append(f"{location}: replaced_by must preserve the first clause successor")
    state = "accepted" if not changes else "replaced" if len(changes) == len(ids) else "replaced in part"
    if status != state:
        errors.append(f"{location}: clause coverage requires status {state}")
    return owners, changes

for required in (index, catalog, vault / "roadmaps/_overview.md"):
    if required not in notes:
        stop(required, "missing required document")
for src in sorted(notes | {repo / name for name in entry_files}):
    kind = file_kind(src)
    if kind != "file":
        stop(src, f"expected a regular document, found {kind}")
    try:
        document = body = src.read_text(encoding="utf-8")
    except (OSError, UnicodeError):
        stop(src, "cannot read UTF-8 document")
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
    if src.parent in {vault / "bugs", vault / "bugs/fixed"} and src.name != "_overview.md":
        if duplicate_status:
            errors.append(f"{location}: duplicate bug status")
        bugs[src] = [field_value(value) for key, value in metadata if key == "status"] or [""]
    lines = list(prose(body, first_line))
    note_fields[src] = fields
    note_lines[src] = lines
    if src.parent == vault / "roadmaps" and src.name != "_overview.md" and len(metadata) != len(fields):
        errors.append(f"{location}: duplicate roadmap field")
    if src.parent == vault / "templates" and src.name in templates and not any(line.strip() for _, line in lines):
        errors.append(f"{location}: empty note template")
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
            target = document_target(src.parent, path) if path is not None else None
            if retiring:
                targets.append((number, raw, target if navigable else None))
            if path is None:
                continue
            if target is None:
                errors.append(f"{location}:{number}: invalid Markdown target {raw}")
            elif src in routes and navigable:
                routes[src].add(target)
                if src == catalog:
                    catalog_links[number, markup] = target
                if src == index and open_level:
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
    decisions[src] = status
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
    first = None
    if status.startswith("replaced"):
        target = document_target(src.parent, replacement)
        if target not in notes or target.parent != src.parent:
            errors.append(f"{location}: invalid replaced_by path {replacement!r}")
        else:
            first = target
    elif replacement:
        errors.append(f"{location}: replaced_by needs a replacement status")
    branched = status == "replaced" and fields.get("clauses")
    if not branched and bool(scope) != (status == "replaced in part"):
        errors.append(f"{location}: replaced_part must describe a partial replacement")
    authorities[src], successors[src] = clause_history(src, fields, lines, first)
    headings = [line[3:] for _, line in lines if line.startswith("## ") and line[3:] in decision_headings]
    if headings != decision_headings:
        errors.append(f"{location}: expected {decision_headings}")
    if any(re.match(r"^(Date|Status):", line) for _, line in lines):
        errors.append(f"{location}: decision date and status belong in frontmatter")

# Validate roadmap registrations and task records.
roadmaps = vault / "roadmaps"
registry = roadmaps / "_overview.md"
work_id = r"[A-Za-z0-9][A-Za-z0-9._-]*"
initiatives = {}

def project_table(src, heading, header):
    """Read the plain, one-line rows in the designated section only."""
    active = found = columns = divider = False
    for number, line in note_lines.get(src, []):
        line = line.strip()
        if line.startswith("## "):
            active = line == "## " + heading
            if active and found:
                errors.append(f"{src}:{number}: duplicate {heading}")
            found |= active
        elif active and line.startswith("|"):
            cells = [v.strip() for v in re.split(r"(?<!\\)\|", line)[1:-1]]
            if not line.endswith("|") or len(cells) != len(header) or not all(cells):
                errors.append(f"{src}:{number}: invalid {heading} row")
            elif not columns and cells == header:
                columns = True
            elif columns and not divider and all(re.fullmatch(r":?-{3,}:?", c) for c in cells):
                divider = True
            elif divider:
                yield number, cells
            else:
                errors.append(f"{src}:{number}: invalid {heading} table")
    if not divider:
        errors.append(f"{src}: missing {heading} table")

for number, (key, link, _) in project_table(registry, "Initiatives", ["ID", "Initiative", "Purpose"]):
    refs = [path for markup, _, path, visible in note_links(link) if markup == link and path and visible]
    target = document_target(roadmaps, refs[0]) if refs else None
    if not re.fullmatch(work_id, key) or target not in notes or target == registry:
        errors.append(f"{registry.relative_to(repo)}:{number}: invalid initiative ID or link")
    elif key in initiatives.values() or target in initiatives:
        errors.append(f"{registry.relative_to(repo)}:{number}: duplicate initiative ID or owner")
    else:
        initiatives[target] = key
        invalid_replacements.add(target)

# Registered owners elsewhere retain their own format, IDs and statuses.
for src in sorted(path for path in notes if path.parent == roadmaps):
    if src == registry:
        continue
    fields = note_fields.get(src, {})
    header = ["ID", "Work and check", "Requires", "Result", "Evidence"]
    if src in initiatives and "initiative" not in fields and not any(
            [cell.strip() for cell in line.strip().strip("|").split("|")] == header
            for _, line in note_lines.get(src, [])):
        print(f"{src}: verify legacy roadmap format and grant against the approved inventory", file=sys.stderr)
        continue
    if src not in initiatives or fields.get("initiative") != initiatives[src]:
        errors.append(f"{src}: expected matching initiative registration")
    state = fields.get("status")
    if state not in {"draft", "active", "paused", "complete", "cancelled"}:
        errors.append(f"{src}: invalid roadmap status")
    needs, results = {}, {}
    for number, (key, _, required, result, evidence) in project_table(src, "Work", header):
        if not re.fullmatch(work_id, key) or key in needs:
            errors.append(f"{src}:{number}: invalid or duplicate work ID {key}")
        if result not in {"pending", "passed", "failed", "transferred"}:
            errors.append(f"{src}:{number}: invalid work result")
        if result != "pending" and evidence == "-":
            errors.append(f"{src}:{number}: missing result evidence")
        if state == "complete" and result not in {"passed", "transferred"}:
            errors.append(f"{src}:{number}: incomplete work on complete roadmap")
        needs[key] = set() if required == "-" else set(required.split())
        results[key] = result
    if not needs:
        errors.append(f"{src}: missing work IDs")
    for key, dependencies in needs.items():
        for other in dependencies:
            if other not in needs:
                errors.append(f"{src}: {key} has missing prerequisite {other}")
            elif results[key] == "passed" and results[other] != "passed":
                errors.append(f"{src}: {key} passed with unmet prerequisite {other}")
    # Repeatedly remove ready nodes. Only mandatory dependencies form edges.
    while needs:
        ready = {k for k, deps in needs.items() if not deps.intersection(needs)}
        if not ready:
            errors.append(f"{src}: required dependency cycle among {sorted(needs)}")
            break
        for key in ready:
            del needs[key]

plan = repo / "PLAN.md"
plan_kind = file_kind(plan)
if plan_kind == "symlink":
    print("PLAN.md: review linked legacy plan separately", file=sys.stderr)
elif plan_kind == "file":
    try:
        note_lines[plan] = list(prose(plan.read_text(encoding="utf-8"), 1))
    except UnicodeError:
        print("PLAN.md: review legacy encoding and checkpoints separately", file=sys.stderr)
    except OSError:
        stop(plan, "cannot read plan")
elif plan_kind != "missing":
    stop(plan, f"expected a regular document, found {plan_kind}")
active_checkpoints = {}
for src, lines in note_lines.items():
    checkpoints = []
    for i, (number, line) in enumerate(lines):
        heading = re.fullmatch(r" {0,3}##[ \t]+(Resume here|Pending handover)(?:[ \t]+#+)?[ \t]*", line)
        if heading:
            invalid_replacements.add(src)
            assignment = lines[i+1][1] if i+1 < len(lines) else ""
            match = re.fullmatch(r"\*\*Assignment\*\* +(" + work_id + r") *", assignment)
            if not match:
                prose_label = re.match(r"\s*\*\*Assignment\*\* *(?:" + work_id + r" *)?[—–:,-] +\S", assignment)
                if assignment.lstrip().startswith("**Assignment**") and not prose_label:
                    errors.append(f"{src}:{number}: expected assignment ID after checkpoint heading")
                else:
                    print(f"{src}:{number}: reconcile legacy checkpoint separately", file=sys.stderr)
            else:
                checkpoints.append(match[1])
                if heading[1] == "Resume here":
                    if match[1] in active_checkpoints:
                        errors.append(f"{src}:{number}: duplicate resume checkpoint for {match[1]} "
                                      f"also in {active_checkpoints[match[1]]}")
                    active_checkpoints[match[1]] = src
    if src == plan and len(checkpoints) > 1:
        errors.append(f"{src}: duplicate resume checkpoint")
    if src != plan:
        continue
    if not checkpoints:
        print("PLAN.md: reconcile legacy plan and checkpoints separately", file=sys.stderr)
        continue
    ids = set()
    batch_done = None
    for number, line in lines:
        item = re.match(r"^( *)- \[([ xX])\] +([^ ]+)", line)
        if not item:
            continue
        indent, tick, key = item.groups()
        if not re.fullmatch(work_id, key) or key in ids:
            errors.append(f"{src}:{number}: invalid or duplicate plan ID")
        ids.add(key)
        if not indent:
            batch_done = tick != " "
        elif batch_done is None or (batch_done and tick == " "):
            errors.append(f"{src}:{number}: step lacks a batch or remains open in a checked batch")
    if not ids:
        errors.append(f"{src}: missing plan checkboxes")

# Follow named scopes through single-scope intermediates, including converging branches.
incoming = {}
for changes in successors.values():
    for key, target in changes.items():
        while key and target is not None:
            seen = incoming.setdefault(target, set())
            if key in seen:
                break
            seen.add(key)
            target = successors.get(target, {}).get("")
for target, keys in incoming.items():
    if len(keys) > 1 and not keys.issubset(authorities.get(target, {})):
        errors.append(f"{target.relative_to(repo)}: name all transferred clauses in {target.name}")

# Follow full and partial replacements, including historical intermediate records.
for src, changes in successors.items():
    location = src.relative_to(repo)
    for key, target in changes.items():
        if target not in decisions or decisions[target] == "proposed":
            errors.append(f"{location}: missing or proposed successor {target.name}")
            continue
        parties = authorities[target]
        owner = authorities[src][key]
        adopter = parties.get(key, parties.get(""))
        if not key and parties and "" not in parties:
            # A whole-record successor can acquire named scopes later.
            adopter = "user" if set(parties.values()) == {"user"} else "coordinator"
        if owner == "unknown":
            continue  # Coverage and grants are pending the legacy comparison.
        if adopter in {None, "unknown"}:
            errors.append(f"{location}: no adopted successor for clause {key} in {target.name}")
        elif owner == "user" and adopter != "user":
            errors.append(f"{location}: coordinator cannot replace user clause {key} in {target.name}")
        if target not in main_links:
            errors.append(f"{location}: link clause successor {target.name} from INDEX.md")

# Traverse all edges even when two branches converge.
visited = set()
for start in successors:
    stack = [(start, False)]
    active = set()
    while stack:
        current, leaving = stack.pop()
        if leaving:
            active.remove(current)
            visited.add(current)
        elif current in active:
            errors.append(f"{current.relative_to(repo)}: decision replacement cycle")
        elif current not in visited:
            active.add(current)
            stack.append((current, True))
            stack.extend((target, False) for target in successors.get(current, {}).values())

def current_grant(target, fragment):
    if decisions.get(target) not in {"accepted", "replaced in part"}:
        return False
    if target in invalid_replacements:
        # Registration cannot withdraw an independently approved clause.
        print(f"{target}: verify the original grant on this mixed-use page", file=sys.stderr)
    parties = authorities[target]
    if "" in parties:
        if target in invalid_replacements:
            if fragment or parties[""] != "unknown":
                return False
            print(f"{target}: reconcile existing unscoped source against the legacy inventory", file=sys.stderr)
        return parties[""] in {"user", "unknown"}  # Unknown always carries a comparison warning.
    return parties.get(fragment) == "user" and fragment not in successors[target]

def replacement(target, raw):
    fragment = unquote(urlsplit(raw.strip("<>")).fragment)
    if target in invalid_replacements:
        # Use the same named-clause and legacy comparison rules as active principles.
        return current_grant(target, fragment)
    if target in rules:
        return rules[target][0].get("status") == "active"
    if target.parent == repo:
        return target.name in entry_files
    if target not in notes or target == catalog:
        return False
    path = target.relative_to(vault)
    if path.parts[0] == "decisions":
        return current_grant(target, fragment)
    return path.parts[0] not in {"templates", "archive", "roadmaps", "features", "bugs"}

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
            if target is None or not replacement(target, raw):
                errors.append(f"{location}:{number}: link the replacement guidance to a current local source, exclude coordinator-only decisions and check {raw}")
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
    path, _, clause = source.partition("#")
    if not direct and (not re.fullmatch(r"decisions/[^/]+\.md", path)
                       or not current_grant(document_target(vault, path), clause)):
        errors.append(f"{location}: expected dated user approval or a current user clause, exclude coordinator-only decisions")

# Only the index and overviews reached through it can register another note.
reached = {index}
pending = [index]
while pending:
    for target in routes[pending.pop()]:
        if target in required_notes and target not in reached:
            reached.add(target)
            if target in routes:
                pending.append(target)
for note in sorted(required_notes - reached):
    errors.append(f"Missing index entry: {note.relative_to(vault)}")
for name in sorted(templates):
    template = vault / "templates" / name
    if template not in notes:
        errors.append(f"Missing note template: {name}")
    elif template not in main_links:
        errors.append(f"INDEX.md: missing link to templates/{name}")

def bug_state(report, status):
    # An approved alias must belong to exactly one set.
    if status != status.strip() and status.strip() in open_statuses | closed_statuses:
        errors.append(f"{report.relative_to(repo)}: remove whitespace inside quoted bug status")
    is_open = status in open_statuses
    is_closed = status in closed_statuses
    if status.strip() and is_open != is_closed:
        return "open" if is_open else "closed"
    detail = "missing" if not status.strip() else "unresolved"
    if re.fullmatch(r"[a-zA-Z0-9][a-zA-Z0-9_.-]{0,47}", status):
        detail += f" '{status}'"
    print(f"{report.relative_to(repo)}: Pending bug status ({detail}), "
          "confirm local meaning before adoption or closure", file=sys.stderr)


for report, statuses in bugs.items():
    path = report.relative_to(repo)
    in_fixed = report.parent == vault / "bugs/fixed"
    # Check every value, but never choose a state from duplicate fields.
    states = [bug_state(report, value) for value in statuses]
    state = states[0] if len(states) == 1 else None
    if state == "open":
        if in_fixed:
            errors.append(f"{path}: move open report to bugs/ and update its links")
        # A legacy index without a dedicated section can still list open reports directly.
        if report not in (open_reports if has_open_section else main_links):
            errors.append(f"{path}: list under Open bugs")
    elif state == "closed":
        if not in_fixed:
            errors.append(f"{path}: move to bugs/fixed/")
        if report in open_reports:
            errors.append(f"{path}: remove resolved report from Open bugs")
    elif in_fixed and report in open_reports:
        errors.append(f"{path}: bugs/fixed/ conflicts with Open bugs, confirm the status before editing")
if errors:
    raise SystemExit("\n".join(errors))
CHECK
```

## If it goes wrong

For a missing index entry, start at the index and find the first missing link in the route to that area. Restoring one overview link can reconnect several subjects. Keep archived notes and resolved reports available for search. Check any other diagnostic against the owning note. For an outside dependency or symlink, leave the original in place and agree on a package-local route or an explicit local exception before adoption. If local approval or history is unclear, stop and ask the user before replacing evidence or changing a rule. Repeat the check and open the repaired route from the index.

### Related

[Check and commit a package change](commit-and-test.md)
