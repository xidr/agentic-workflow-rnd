# Write a maintainer knowledge note

Use this procedure when a maintainer needs to find or repeat something about this repository. For instructions that will ship to a receiving project, follow [Modify a template](modify-a-template.md).

1. **Start with the reader’s question.** Write down what the reader should be able to find or do. Start at the [knowledge index](../INDEX.md) and search for the same subject under other names. Extend the note that already owns the answer when one exists.
2. **Choose the home.** A repeatable procedure goes in `knowledge/how-to/`. An explanation of how the repository works goes in `knowledge/topics/`. A reusable starting document goes in `knowledge/templates/`. Record a newly accepted standing rule in the single [principles note](../principles.md).
3. **Write the answer.** Give the note a descriptive title and a lowercase, hyphenated filename. For a procedure, name the starting conditions, actions, and observable result. Link to the note that owns any shared rule. Use relative Markdown links for repository files.
4. **Make it discoverable.** Add a task-based entry to the index or link the note from its owning topic. After moving or renaming a file or heading, find its incoming links and update their paths or fragments.
5. **Read it from the beginning.** Open the index, follow the new route, and use the note to answer the original question. For a procedure, exercise the changed steps where possible and record what you checked. [Verification guide](verify-a-knowledge-base-change.md)
