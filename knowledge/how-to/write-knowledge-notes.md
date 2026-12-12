# Write a maintainer knowledge note

Use this procedure when a maintainer needs to find or repeat something about this repository. For instructions that will ship to a receiving project, follow [Modify a template](modify-a-template.md).

1. **Start with the reader’s question.** Name the question or task in terms a reader can recognize without the original conversation. Start at the [knowledge index](../INDEX.md) and search for the same subject under other names. Extend the note that already owns the answer when one exists.
2. **Choose the home.** A repeatable procedure goes in `knowledge/how-to/`. An explanation of how the repository works goes in `knowledge/topics/`. A reusable starting document goes in `knowledge/templates/`. Record a newly accepted standing rule in the single [principles note](../principles.md).
3. **Write the answer.** Give the note a descriptive title and a lowercase, hyphenated filename. Lead with the answer or first action. For a procedure, state what the reader needs, what to do and how to recognize success. Link to the note that owns any shared rule. Use relative Markdown links for repository files.
4. **Make it discoverable.** Add a task-based entry to the index or link the note from its owning topic. After moving or renaming a file or heading, find its incoming links and update their paths or fragments.
5. **Read it from the beginning.** Start at the index and try the task using only the note and its links. Supply any missing context and cut details that do not help the reader decide or act. For a procedure, exercise the changed steps where possible and record what you checked. [Verification guide](verify-a-knowledge-base-change.md)
