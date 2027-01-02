# Build and package a course

Use the [delivery choices](../course/delivery.md) to identify what each audience should receive. For repeatable production, keep project-specific commands, manual export steps and expected results in `knowledge/course/build.md`. Link it from the [index](../INDEX.md) when created.

## Identify authoritative inputs

| Location | Responsibility |
|---|---|
| [Course sources](../../course/) | Editable lessons, assessments and shared references |
| [Assets](../../assets/) | Media and other source files used by the course |
| [Resource registry](../resources/registry.yaml) | Shared resource IDs, origins, locations and segment boundaries |
| [Output](../../output/) | Generated deliverables and assembled distribution packages |

For an existing course, record actual locations and which inputs produce each output. If an exported file is the only known copy, preserve it and flag the missing source. Identify what can be regenerated before replacing any files.

## Document the production steps

For each deliverable, record the source revision or edition, input paths, required tools and relevant versions, fonts, dependencies and export settings. Include the working directory, ordered commands or manual actions, destination and expected result. Document how authorized maintainers access any required credentials without copying secrets into the instructions.

1. Check that required inputs are available and [resource references](manage-resources.md) resolve to the intended edition.
2. Generate shared references from the registry where practical. For instance, use one segment ID to produce both a workbook code and the companion player's start and stop times. Check manually produced references against the same entry.
3. Produce the deliverables in dependency order in a fresh output location. Keep source files and previous releases intact. Record any manual processing needed to reproduce the result.
4. Inspect representative outputs for missing media, layout changes, incorrect references and author-only notes. Fix the source and rebuild every affected deliverable.
5. Repeat the documented process from the recorded inputs in a separate location. Compare file lists, content, layout and behavior. Investigate differences that could change the learner's experience.

## Assemble and check the package

- [ ] Select the files for each audience explicitly. Keep instructor notes and answer keys separate where appropriate.
- [ ] Include required media, credits, license notices and setup instructions. Confirm redistribution rights for each bundled asset. Explain any external dependencies.
- [ ] Match the editions of related documents, media and software. Preserve relative paths and filenames used by the materials.
- [ ] Exclude private learner records, credentials, signing keys, internal reviews and build tools.
- [ ] Open a fresh copy outside the source tree. Follow the setup instructions and [walk through a session](deliver-course.md#walk-through-a-session) without relying on development files. Disconnect from the network for any promised offline route.
- [ ] Record the package version, checks performed and remaining limitations. Identify what existing learners need to replace when receiving an update.
