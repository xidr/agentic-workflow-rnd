# Manage course resources

Keep shared descriptions, locations and verification evidence in the [resource registry](../resources/registry.yaml). Store local files in [assets](../../assets/). Keep the instructions for each use in the [lesson](../templates/lesson.md).

## 1. Discovery

Start with a [learning objective](../course/learning-objectives.md) and a specific gap in the lesson. Check existing resources before seeking or creating another. Identify the original creator, edition and source. Keep exploratory notes in [research](../research/) when they will inform future choices.

## 2. Evaluation

Inspect the actual material, including the surrounding context of any excerpt. If access is unavailable, record the limitation and leave the item unselected.

- **Relevance and efficiency** — What does the learner gain? Can a shorter excerpt or existing example do the same job?
- **Accuracy and consistency** — Check the demonstration against the intended result. Identify differences in terminology, notation or technique that need explanation.
- **Suitability and accessibility** — Compare prerequisites, language, pace, captions and readability with the [learner profile](../course/learner-profile.md).
- **Availability** — Check the intended device, connectivity, account requirements and alternatives if access fails.
- **Usage rights** — Record the basis and conditions for each intended use, including attribution. Check linking, copying, editing and distribution separately. If permission for a use is unclear, resolve it or choose an alternative before that use.

## 3. Selection

Choose the smallest set that covers the need. Add one entry per resource to the YAML list. The commented examples are fictional. Replace the empty list with a single populated list when adding the first entry.

| Field | Meaning |
|---|---|
| `id` | Stable, unique string for a resource or segment |
| `title`, `type`, `author`, `language` | Display title, format, credited creator and language |
| `source` | Original URL, bibliographic reference or internal provenance, including version when relevant |
| `local_path` | Optional path from the project root to an available local copy |
| `description`, `purpose` | What the resource contains and why it belongs in the course |
| `rights` | Applicable permission or license, evidence reference, restrictions and credit requirements |
| `status` | `selected` after evaluation, `integrated` when referenced, `verified` after intended checks pass, or `retired` when withdrawn |
| `verification` | Last check date in `checked_on` (quoted YYYY-MM-DD or null before testing) and `findings` covering checks, results and gaps |
| `segments` | Optional list of useful excerpts within the resource |

Use short lowercase IDs with hyphens. Keep them unique across both resources and segments. Preserve IDs through file moves and lesson reordering. Give distinct replacements new IDs and never recycle retired IDs.

Each segment inherits its parent resource. Give it an `id`, a `description` and either a time range or a `location` such as a chapter or page range. For timed media, use numeric `start_seconds` inclusive and `end_seconds` exclusive from the beginning of the recording. Add `limitations` when necessary.

## 4. Integration

Reference the whole resource or an individual segment by ID in the lesson's author notes. Explain when to use it, what to notice and what to do afterwards. For example, the registry sample supports two uses of the same clip.

| Lesson use | Segment ID | Learner instruction |
|---|---|---|
| First attempt | `clip-change-input` | Before practising, watch which cell changes automatically. Pause and try changing one expense. |
| Troubleshooting | `clip-change-input` | If your total stays fixed, replay the change. Check whether your total cell contains a formula and try again. |

Derive printed references, links, codes and software mappings from the registry where practical. Include required credits in the delivered materials. Provide an alternative route when loss of access would block progress.

## 5. Verification and maintenance

- [ ] Parse the YAML and check unique IDs. Resolve each lesson reference to exactly one active resource or segment.
- [ ] Check local paths and original links where used. Confirm segments match the intended edition. For timed clips, check that start is nonnegative, end follows start and the range fits the recording.
- [ ] Follow each intended access route from the delivered lesson. Check the content, stopping point, return to practice, attribution and any fallback.
- [ ] Record the date, results and remaining gaps. Keep partially tested items at `integrated` until all intended checks pass.

When access, content or rights change, find affected lessons by resource and segment IDs. Reassess suitability, update references and regenerate affected outputs. Reset affected verification status, retain previous findings as context and repeat the relevant checks. Retire superseded entries after migrating active uses.
