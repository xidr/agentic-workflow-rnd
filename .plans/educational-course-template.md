# Educational Course template

Use the General workflow on `feature/educational-course-template`. Build a standalone template under `templates/educational-course/`. Keep the guitar project read-only. Leave Foundry and repository-wide guidance unchanged. Exclude generation software, technology selection and specialist agents.

Discovery confirmed the agreed architecture and reusable repository conventions. The user approved the plan, preparation and Batches 1 through 5, the revised review architecture and Batches 6A through 6C. Obtain approval for subsequent batches.

## Batches

- [x] 1. Foundation (6 documents)
  - [x] Create the agreed directory structure with .gitkeep in empty directories.
  - [x] Write AGENTS.md and the question-based knowledge index.
  - [x] Reuse general principles and write the eight educational principles.
  - [x] Adapt Fasty and General and define the general reviewer's responsibilities.
  - [x] Verify and independently review the batch.
- [x] 2. Course definition (7 documents)
  - [x] Write overview, learner profile, learning objectives, teaching approach, curriculum and delivery with prompts and placeholders.
  - [x] Document new course initialization, existing course adoption, assumptions and uncertainties.
  - [x] Explain when to add build, glossary and verification documents.
  - [x] Check boundaries and review the batch.
- [x] 3. Educational content development (5 documents)
  - [x] Cover the eight lifecycle stages, research, curriculum, assessment, hierarchy, scheduling and prototyping in develop-course.md.
  - [x] Cover six lesson components and activity design in create-lesson.md.
  - [x] Create lesson, research and decision templates.
  - [x] Verify and review the batch.
- [x] 4. Resource management (2 documents)
  - [x] Design registry.yaml with stable resource and segment IDs and commented examples.
  - [x] Document discovery, evaluation, selection, integration, verification, attribution, rights and availability in manage-resources.md.
  - [x] Check YAML and example references and review the batch.
- [x] 5. Delivery and production (2 documents)
  - [x] Write deliver-course.md covering selection, integration, six mechanisms, roles, dependencies, accessibility and fallbacks.
  - [x] Write build-course.md covering authoritative sources, generated files, reproducibility and distribution.
  - [x] Verify and review the batch.
- [x] 6A. Reviewer infrastructure (2 documents)
  - [x] Create .codex/agents/reviewer.toml and update AGENTS.md and the General workflow.
  - [x] Define assignments, restricted learner context, parallel execution and three modes in review-course.md.
  - [x] Require comprehensive reviews at prototype completion and before release.
  - [x] Verify and independently review the batch.
- [x] 6B. Review perspectives (5 documents)
  - [x] Write subject-matter.md, educational.md, learner-experience.md, editorial.md and technical.md in knowledge/review/.
  - [x] Define independent learner simulation procedures.
  - [x] Verify and independently review the batch.
- [x] 6C. Findings and verification (2 documents)
  - [x] Cover severity, resolution and actual learner feedback.
  - [x] Write verify-course.md and the review template. Complete cross-references and index updates.
  - [x] Verify and independently review the batch.
- [ ] 7. Integration and validation
  - [ ] Check inventory, links, terminology, document boundaries, duplication, conflicts and Foundry remnants.
  - [ ] Walk through new course setup and read-only adoption of the guitar course.
  - [ ] Obtain fresh independent review of the entire template, report findings and propose corrections.
  - [ ] Verify acceptance criteria and summarize results.

## Acceptance criteria

- [ ] All 31 documents and tracked empty directories are present. Optional files are described and created on demand.
- [ ] The template stands alone and all internal links resolve.
- [ ] Eight educational principles and six distinct course documents guide design.
- [ ] Course, module, lesson and activity structure is independent of scheduling. Assessment, feedback and recovery are covered.
- [ ] Valid YAML centralizes metadata. Resources, segments and lesson usage are distinct. Evaluation and verification are documented.
- [ ] Initialization supports new and existing courses. Guidance covers eight development stages and six delivery mechanisms.
- [ ] Build, review and verification have separate responsibilities. Both workflows preserve repository conventions.
- [ ] Instructions are concise, actionable and consistent without redundant or Foundry-specific content.
- [ ] One reviewer definition supports independent instances per perspective, with all five mandatory at prototype completion and before release.
- [ ] The guitar walkthrough leaves no major template gaps unresolved.

## Execution and completion

For each approved batch, implement and verify, then brief an independent reviewer with absolute checkout, branch, HEAD, plan and scope. Report findings, propose fixes, apply approved fixes and recheck. Update this plan and commit each batch. Seek approval before changing the plan.

At completion check for workflow changes on master, verify criteria and preserve lasting findings. Remove only this task plan and commit its removal on the branch. Propose a fast-forward merge. Obtain explicit approval for merging, pushing and post-merge cleanup.
