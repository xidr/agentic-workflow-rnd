# Modify a template

Use this procedure when changing what a receiving project gets from the Foundry templates.

1. **Define the outcome.** State what should change for a fresh installation, an existing installation, or both.
2. **Find the owning file.** Locate the instruction, note, or role definition in the generalized base or the selected package variant. Trace the entry files, indexes, and procedures that refer to it. [Repository layout](../topics/repository-layout.md)
3. **Edit the template.** Update the owner and affected references. Write paths as they will appear in the receiving project. Use placeholders for values the receiving project supplies.
4. **Check the working inputs.** Follow [assembly verification](verify-a-knowledge-base-change.md#verify-the-assembled-commit). Test the base and each affected layout. Include both variants for a shared change. From the installed package’s `AGENTS.md`, check the affected filenames, links, headings, commands and roles.
5. **Check adoption when applicable.** If a file moved or a default changed, identify the old and new locations or behavior. Use a copy of a populated target to check that its local notes survive the proposed update. [Upgrade procedure](upgrade-a-project-knowledge-base.md)
6. **Verify the committed package.** After committing, [assemble from that revision](assemble-a-foundry-template.md) and repeat the [checks at the pin](verify-a-knowledge-base-change.md#verify-the-assembled-commit), including applicable adoption checks. Resolve differences before review.

Report the changed files, the installed behavior checked, and any migration step a receiving project needs.
