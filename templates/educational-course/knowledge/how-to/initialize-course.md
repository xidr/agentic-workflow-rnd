# Initialize a course

Start with the [agent instructions](../../AGENTS.md). Inspect available materials before asking questions. Follow the selected workflow for approval of changes.

## Establish the starting point

**New course** — Identify the intended learner, a meaningful final performance and a feasible first session. Ask about constraints that would change those choices. Use the first session to test the proposed approach before planning full production.

**Existing course** — Walk through the learner's entry point and one representative lesson. Inventory editable sources, assets, generated deliverables, supporting tools and prior reviews. Trace a lesson to its source and any linked resources. Flag missing sources, conflicting versions and untested dependencies. Preserve existing paths and working materials unless migration is approved.

For either path, distinguish what the materials currently show from what the learner has demonstrated. Group outstanding questions by the decisions they affect.

## Populate the course documents

Replace bracketed prompts and example rows with project information. Remove irrelevant prompts. Link to existing authoritative material where it already answers a question.

1. Set the scope, exclusions, constraints and deliverable checks in the [overview](../course/overview.md).
2. Record the learner's starting skills, goals and circumstances in the [learner profile](../course/learner-profile.md).
3. Define a final performance and the intermediate skills and evidence it requires in [learning objectives](../course/learning-objectives.md).
4. Choose how to explain, demonstrate, practise and correct errors in the [teaching approach](../course/teaching-approach.md).
5. Map lessons and milestones to objective IDs in the [curriculum](../course/curriculum.md). Estimate pacing separately.
6. Describe access, presentation, distribution and fallback options in [delivery](../course/delivery.md).

## Handle uncertainty

Record an assumption or open question in the document that owns the topic. State which decision depends on it and how to check it. For example, owning a phone leaves the learner's ability to open a linked demonstration unverified. Ask them to try it before making that route essential.

When evidence arrives, replace the assumption with the finding and its source. Revisit affected choices. Ask the user about conflicts that change scope or block the next step. Continue independent work where possible.

## Add optional documents as needed

Create these files under `knowledge/course/` only when useful. Link each new document from the [index](../INDEX.md).

| File | When to add it | What to record |
|---|---|---|
| `build.md` | Deliverables require repeatable generation steps | Authoritative inputs, dependencies, commands, expected outputs and distribution package |
| `glossary.md` | Sources use conflicting terms or recurring notation needs explanation | Preferred terms, definitions, translations and notation conventions |
| `verification.md` | Checks require a specific setup or repeatable procedure | Target conditions, devices, commands, expected results and acceptance criteria |

## Check readiness

- [ ] The learner, scope, final performance and evidence of success are clear enough to guide the next task.
- [ ] A proposed or existing first session connects to an objective and is feasible with the available resources.
- [ ] Known gaps, assumptions and their impact on the next task are visible.
- [ ] The index points to the relevant documents and the proposed next step is clear.

Summarize the current state and propose a representative lesson to develop or the first issue to address in an existing course.
