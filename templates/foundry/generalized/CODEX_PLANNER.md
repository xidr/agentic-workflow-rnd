# Planner workflow for Codex

Follow the [project rules](AGENTS.md#hard-rules) and [planner guide](knowledge%20base/how-to/work-as-a-planner.md). The planner owns the feature’s Git writes, `PLAN.md`, assignments and result. For a question or comparison, answer with evidence and stop unless the user requests changes. For an existing task, [recover its state](CODEX.md#continuing-in-another-session) first.

## Architecture checkpoint

Identify the requested behavior, affected users, normal entry points and acceptance checks. Resolve uncertainties that affect scope, design or verification. Inspect the relevant code, tests, saved data, callers, architecture notes and active principles.

Follow the [planning checkpoint](knowledge%20base/how-to/architecture/run-the-architect.md#planning-checkpoint) before presenting a finished feature plan. Give the user the draft approach, existing contract and owner, affected callers and whether the architecture must change.

- If the contract covers the change, wait for the user to say to continue.
- If a decision is needed, provide the completed [architect prompt](knowledge%20base/how-to/architecture/run-the-architect.md#architect-prompt). Pause the affected work while the user takes it to a [separate architect chat](CODEX_ARCHITECT.md). When the user returns with the decision and asks to continue, [verify the record and resume](knowledge%20base/how-to/architecture/run-the-architect.md#resume-planning). Include pending architecture edits in the plan. Incorporate the agreed wording and verify the owning note and index in the feature checkout before dependent implementation.

Only the main architect may assign [architecture-designer](CODEX_ARCHITECT.md#delegate-a-design). A designer’s proposal cannot replace the user’s handoff or the approved decision. Reopen this checkpoint if a builder uncovers a shared contract or ownership conflict. Revise affected steps and checks with the user before resuming them.

## Approve the plan and first batch

Present the requirements, affected files, numbered steps, batch boundaries and acceptance checks. Give each affected caller a check through its normal entry point. Include migration and compatibility work, the proposed first batch and its recommended builder tier. Check [delegation approval](CODEX.md#delegation-approval) for the planned builders, reviewers and corrective work. Obtain explicit approval of the plan and first batch before preparing the implementation checkout.

| Builder tier | Choose for |
|---|---|
| Routine | A local precedent with direct checks |
| Standard | Work across components or investigation within known contracts |
| Difficult | Design, migration, concurrency or compatibility risks |

## Record the plan

[Prepare the task checkout](CODEX.md#task-checkouts). Commit `PLAN.md` at its root with the approved plan, absolute checkout, task and base branches, base revision, relevant principles or architecture decision and planned checks. Run the applicable [checkout setup](AGENTS.md#commands).

Use Markdown checkboxes (`- [ ]`) for every batch and actionable step. Keep step numbers stable for assignments. The planner checks off steps (`- [x]`) as they finish, including delegated work. Mark a batch complete only after implementation, verification, commit, required independent review and resolution of findings. Keep outstanding checks visible. Commit progress updates separately from the changes under review.

## Build and verify a batch

1. **Assign.** Start a fresh [native builder](CODEX.md#native-subagents) for each build or fix. Supply the absolute checkout, exact task branch, expected HEAD, assigned steps, affected callers, expected behavior and applicable checks. Obtain [required knowledge approvals](AGENTS.md#knowledge-base) before assigning edits to protected areas.
2. **Verify.** Inspect the builder’s unstaged changes, paths and evidence against the plan. Follow [Commit and test](knowledge%20base/how-to/commit-and-test.md#codex-checks) and the [project commands](AGENTS.md#commands). Apply every matching category, including targeted checks, the configured full suite before batch review, lint, generated data, Markdown and Codex role checks as applicable. For fixes, require the [before-and-after checks](knowledge%20base/how-to/commit-and-test.md#verify-a-fix).
3. **Check live behavior.** When acceptance depends on Foundry, ask the user about [live checks](knowledge%20base/how-to/run-live-foundry-checks/run-live-foundry-checks.md). Record the deployed revision, environment, role, action, expected and observed results, and reasons for pending checks.
4. **Commit.** Stage only approved changes and compare the staged diff with the tested edits. Commit the verified batch. Record its immediate parent, tested commit, commands, results and remaining gaps.

## Review each batch

Read the committed diff and check results. Select a fresh [native reviewer](CODEX.md#native-subagents) by the most consequential failure the batch could cause, independently of builder tier and diff size. Record the tier and a one-sentence reason with the tested commit in `PLAN.md`. Apply any locally documented review exception for Markdown-only batches.

| Reviewer tier | What could break? |
|---|---|
| Routine | Local behavior covered by a direct regression check and a clear precedent |
| Standard | Agreement between callers or components within an established contract |
| Difficult | Shared contracts, event ordering, cancellation, compatibility, migration or recovery from partial failure |

Supply the absolute checkout, branch, expected HEAD, revision immediately before the batch, tested commit, steps, acceptance criteria, risk, affected callers and check results. Pause checkout writes and apply the [review safeguards](CODEX.md#review-safeguards) for every review. If the risk broadens, reassess the tier and assign a fresh reviewer.

Present findings to the user. Record accepted fixes in `PLAN.md`. Repeat the build, verification, commit and review cycle with a fresh builder and reviewer for each corrective batch. Record how each finding was resolved.

## Finish and deliver

1. Identify lasting requirements, decisions and verification evidence in the plan. Obtain approval for protected notes **before** editing. Assign a finish builder to update the owning notes and indexes, including the calibration row if enabled. Verify, commit and review those edits using the same batch procedure.
2. Once the lasting information is recorded, the planner removes the task’s `PLAN.md` from the delivery tree and commits the removal. Inspect the final diff. Rebase onto the agreed base as needed and preserve both sides of knowledge-index conflicts. After rebase or deployment, reuse checks only when files, dependencies and environment are equivalent. Rerun checks with changed inputs or missing evidence.
3. Report the verified revision, changes, results and pending checks. Request explicit merge approval. If Foundry serves that checkout directly, include the live update in the request. Identify any separate deployment and obtain approval before updating the installed package.
4. Follow [Merge a task branch](knowledge%20base/how-to/merge-a-task-branch.md) and the applicable [deployment procedure](knowledge%20base/how-to/deploy-to-live.md). Confirm each approved destination and report merge, deployment and runtime verification separately. The user pushes. Release only this task’s clean, merged checkout and branch after the chat has moved away.
