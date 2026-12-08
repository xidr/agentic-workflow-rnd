# Modify a template

Use this procedure when changing what a receiving project gets from the Foundry templates.

1. **Define the outcome.** State what should change for a fresh installation, an existing installation, or both.
2. **Find the owning file.** Locate the instruction, note, or role definition in the generalized base, the selected package variant or the shared module handbook. Trace the entry files, indexes, and procedures that refer to it. [Repository layout](../topics/repository-layout.md)
3. **Edit the template.** Update the owner and affected references. Write paths as they will appear in the receiving project. Use placeholders for values the receiving project supplies.
4. **Try a fresh installation.** Use [Assemble a Foundry template](assemble-a-foundry-template.md) to check the affected package kind. For shared changes, check the base alone, both package variants and the handbook if it includes the changed page. Follow the changed route from the installed package’s `AGENTS.md` or the handbook’s `INDEX.md`. Verify the affected filenames, links, heading anchors, or role configuration.
5. **Check adoption when applicable.** If a file moved or a default changed, identify the old and new locations or behavior. Use a copy of a populated target to check that its local notes survive the proposed update. [Upgrade procedure](upgrade-a-project-knowledge-base.md)

Report the changed files, the installed behavior checked, and any migration step a receiving project needs.
