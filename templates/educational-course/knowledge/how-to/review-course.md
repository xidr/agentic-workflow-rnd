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
| Subject matter | Are the claims, examples and demonstrations accurate? |
| Educational | Do the sequence, practice and assessments support the intended outcomes? |
| Learner experience | Can the intended learner follow the instructions and recover from mistakes? |
| Editorial | Are language, notation, layout and navigation consistent and clear? |
| Technical | Do the files, references and delivery mechanisms work together? |

## Brief and run the reviewers

1. Identify the absolute checkout path, branch, HEAD, relevant uncommitted materials and exact deliverable version. Assign one perspective and its review question to each instance.
2. Give each reviewer the relevant approved plan, scope, criteria and verification evidence, subject to the learner walkthrough exception below. Include only context needed for the assignment.
3. Start fresh contexts without inherited discussion. Run assignments in parallel when possible. If capacity is limited, run the remaining assignments in subsequent groups. Never combine perspectives in one instance to meet a checkpoint.
4. Keep initial assessments independent. Ask each reviewer for evidence, affected location, learner impact, proposed correction and unverified areas. Request an explicit result even when no issues are found.

### Learner walkthrough exception

The coordinator checks the planned scope and selects the starting materials. Beyond checkout identification and the walkthrough instructions, give the reviewer only the learner profile, learner-facing materials, intended starting point and available equipment and resources. Exclude author notes, internal plans, teaching rationale, earlier findings, verification results and expected answers. Use a learner-visible copy if editable sources contain hidden guidance.

Ask the reviewer to attempt the task in order and record the first obstacle, likely next action and any assistance needed. Collect the initial report before sharing internal context for diagnosis. Label the result as a simulation.

## Consolidate and follow up

Combine duplicate reports while retaining their evidence and perspectives. Investigate disagreements against the reviewed version. Report findings and limitations to the user and propose corrections. After approved fixes, verify the changes and request fresh reviews from the affected perspectives. Record what remains unresolved and distinguish actual learner feedback from reviewer predictions.
