# Write a maintainer knowledge note

Use this procedure when a maintainer needs to find or repeat something about this repository. For instructions that will ship to a receiving project, follow [Modify a template](modify-a-template.md).

1. **Start with the reader’s question.** Name the question or task in terms a reader can recognize without the original conversation. Start at the [knowledge index](../INDEX.md) and search for the same subject under other names. Extend the note that already owns the answer when one exists.
2. **Choose the home.** A repeatable procedure goes in `knowledge/how-to/`. An explanation of how the repository works goes in `knowledge/topics/`. A reusable starting document goes in `knowledge/templates/`. Record a newly accepted standing rule in the single [principles note](../principles.md). For a significant choice, [record a maintainer decision](#record-a-maintainer-decision).
3. **Write the answer.** Give the note a descriptive title and a lowercase, hyphenated filename. Lead with the answer or first action. For a procedure, state what the reader needs, what to do and how to recognize success. Link to the note that owns any shared rule. Use relative Markdown links for repository files.
4. **Make it discoverable.** Add a task-based entry to the index or link the note from its owning topic. After moving or renaming a file or heading, find its incoming links and update their paths or fragments.
5. **Read it from the beginning.** Start at the index and try the task using only the note and its links. Supply any missing context and cut details that do not help the reader decide or act. For a procedure, exercise the changed steps where possible and record what you checked. [Verification guide](verify-a-knowledge-base-change.md)

## Record a maintainer decision

Record a choice when future maintainers will need its reasoning to assess a change, especially if it affects several projects, sets a lasting default or would be costly to reverse. Routine edits that follow an existing decision need no new record.

1. Search the [decision index](../decisions/INDEX.md) for prior choices. Copy the [decision template](../templates/decision.md) to `knowledge/decisions/YYYY-MM-DD-descriptive-title.md` using the same date as the front matter. Use the date of the original choice when documented, otherwise use the date you create the record. Link it from the decision index.
2. Describe the problem, scope, options, trade-offs and consequences. Cite evidence such as a source revision, observation or approval. Identify assumptions and gaps. Keep the status `proposed` until acceptance is confirmed, then mark it `accepted` and record when and how it was approved. For an older choice, distinguish evidence of adoption from any details of approval that are unknown.
3. Link the record to the applicable [principles](../principles.md) and procedures. Update affected instructions when the choice takes effect and link back to its reasoning. Keep each [rule or procedure in its own home](../principles.md#give-each-subject-one-authoritative-home).
4. When a new decision changes an accepted one, link to the earlier record from the new one. Once the successor is accepted, preserve the earlier reasoning and add a link to the successor in the earlier record’s Decision section. Set the earlier record’s status to `replaced` for a complete replacement or `replaced in part` for a limited change. State exactly what each successor replaces and what still applies.
5. Start at the decision index and follow the links from each affected record. Check that readers can identify the current choice for their case, its evidence and the instructions to follow.
