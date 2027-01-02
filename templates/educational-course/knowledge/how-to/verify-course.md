# Verify a course

Start with the approved acceptance criteria and identify the exact version under test. Choose the smallest set of checks that can demonstrate the intended result and detect likely regressions. The [mandatory review checkpoints](review-course.md#mandatory-checkpoints) apply independently of check selection.

## Choose the scope

| Change | Checks to consider |
|---|---|
| Local wording or formatting | Read the changed passage in context and inspect the affected output. Check changed page references. |
| Lesson or assessment | Follow the instructions, attempt the task, try a likely mistake and confirm the self-check leads to recovery or progression. |
| Curriculum or teaching approach | Trace required [objectives](../course/learning-objectives.md) through prerequisites, practice and assessment in the [curriculum](../course/curriculum.md). Check dependencies across lessons. |
| Resource or shared asset | Find all uses, [verify the resource](manage-resources.md#5-verification-and-maintenance) and check affected references in regenerated outputs. |
| Delivery or packaging | Check [package contents](build-course.md#assemble-and-check-the-package) and [walk through a session](deliver-course.md#walk-through-a-session) under the intended conditions. |

For recurring project-specific checks, use the optional verification document described in [course initialization](initialize-course.md#add-optional-documents-as-needed).

## Check the learner-facing result

At prototype completion, follow the representative lesson from setup to independent practice and self-check. Before release, check the complete edition against the promised deliverables. Include introductory instructions, required lessons, assessments, reference aids and the path to completion.

Where applicable, inspect printed pages at actual size, open digital documents on target readers, play media through the specified stopping point, try software on supported devices and rehearse instructor-led transitions. Test essential fallback paths under the failure they address. State which versions, devices or routes were sampled.

## Report the evidence

For each criterion, record the expected result, method, actual result, evidence location and limitations. Mark it **passed**, **failed**, **blocked** or **untested**. A blocked check has a known obstacle. An untested check has yet to be attempted. Split a partially checked claim into separate results.

- **Technical verification** establishes behavior under the checked conditions. Decoding a printed code from an image leaves live camera scanning and playback untested.
- **Expert or agent review** identifies likely problems or confirms a reviewer's judgment. Label simulated walkthroughs explicitly.
- **Learner validation** records what a real learner demonstrated and how much help they received. Follow the [feedback procedure](review-course.md#collect-learner-feedback).

State which acceptance criteria remain unmet or unverified and what would resolve each gap. If learner validation is pending, report that limitation. Require it before delivery only when the agreed criteria call for it.

After approved fixes, repeat affected checks against the new version and record the outcome alongside the [original finding](review-course.md#consolidate-and-resolve-findings).
