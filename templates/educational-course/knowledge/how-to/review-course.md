# Coordinate a course review

The coordinating agent chooses the scope, explains the choice and assigns one fresh instance of the [general reviewer](../../.codex/agents/reviewer.toml) per selected perspective. Keep the material under review at the same revision throughout the initial assessments.

## Choose the review mode

| Mode | Independent instances | When to use |
|---|---|---|
| Focused | 1 | One concern, such as whether an offline link works |
| Targeted | 2–4 | Several concerns, such as the accuracy, teaching value and readability of a new exercise |
| Comprehensive | 5 | All perspectives at a mandatory checkpoint or when the scope warrants it |

## Mandatory checkpoints

Both checkpoints require separate comprehensive reviews under any workflow.

- **At prototype completion**, review the representative lesson, its practice and self-check, and the intended delivery path before proceeding to full production.
- **Before release**, review the complete course in its intended distribution format, including supporting materials and access paths. The prototype review cannot substitute for this review.

Collect all five completed assessments before passing either checkpoint. Record the reviewed version, coverage and unresolved concerns. Report blocked or missing assessments and complete them before proceeding.

## Select perspectives

| Perspective | Question to assign |
|---|---|
| [Subject matter](../review/subject-matter.md) | Are the claims, examples and demonstrations accurate? |
| [Educational](../review/educational.md) | Do the sequence, practice and assessments support the intended outcomes? |
| [Learner experience](../review/learner-experience.md) | Can the intended learner follow the instructions and recover from mistakes? |
| [Editorial](../review/editorial.md) | Are language, notation, layout and navigation consistent and clear? |
| [Technical](../review/technical.md) | Do the files, references and delivery mechanisms work together? |

## Brief and run the reviewers

1. Identify the absolute checkout path, branch, HEAD, relevant uncommitted materials and exact deliverable version. Supply each instance with its assigned perspective guide and review question only, alongside the permitted materials below.
2. Give each reviewer the relevant approved plan, scope, criteria and verification evidence, subject to the learner walkthrough exception below. Include only context needed for the assignment.
3. Start fresh contexts without inherited discussion. Run assignments in parallel when possible. If capacity is limited, run the remaining assignments in subsequent groups. Never combine perspectives in one instance to meet a checkpoint.
4. Keep initial assessments independent. Ask each reviewer for evidence, affected location, learner impact, proposed correction and unverified areas. Request an explicit result even when no issues are found.

### Learner walkthrough exception

The coordinator checks the planned scope and selects the starting materials. Beyond checkout identification and the walkthrough instructions, give the reviewer only the learner profile, learner-facing materials, intended starting point and available equipment and resources. Exclude author notes, internal plans, teaching rationale, earlier findings, verification results and expected answers. Use a learner-visible copy if editable sources contain hidden guidance.

Ask the reviewer to attempt the task in order and record the first obstacle, likely next action and any assistance needed. Collect the initial report before sharing internal context for diagnosis. Label the result as a simulation.

## Collect learner feedback

When an actual learner is available, agree on a task and the help normally available. Use the same edition and starting conditions recorded for the review. Let the learner try the task before offering a hint. Record what they attempted, where they paused, what they did next and any assistance they received.

Ask what they expected at the difficult step and how they decided they were finished. Separate their account from observed actions and your interpretation. Record whether they completed the task independently, with help or only in part. Omit unnecessary personal details.

After a correction, repeat the affected task when practical. Record what changed and whether prior practice or additional help could explain the result. Limit conclusions to the learners and conditions observed.

## Classify findings

Assign severity by the consequence for the learner. Record uncertainty about the evidence separately.

| Severity | Consequence |
|---|---|
| Critical | Following the material creates a serious safety risk or teaches a fundamentally incorrect procedure. |
| Major | A learner cannot achieve a required objective or complete an essential activity. |
| Minor | An avoidable difficulty causes confusion or extra work, but the learner can recover. |
| Suggestion | A possible improvement has no demonstrated defect. |

## Consolidate and resolve findings

1. Merge duplicates while preserving locations, perspectives and evidence sources. Check disagreements against the reviewed version. Keep missing evidence visible as a limitation.
2. Present open findings in severity order. Explain the impact and propose a correction or a way to obtain missing evidence. Flag critical risks immediately.
3. Apply approved changes to the authoritative source. Mark findings as awaiting verification until the affected materials have been regenerated where necessary.
4. [Repeat the relevant checks](verify-course.md) and obtain fresh reviews from affected perspectives. Close a finding with the corrected version and evidence. Reopen it if the problem recurs. For deferred or declined changes, record the decision, rationale and remaining impact.
5. Summarize outstanding risks and checkpoint coverage. Keep routine corrections in the task record. For significant findings or learner observations, copy the [review template](../templates/review.md) into [reviews](../reviews/).
