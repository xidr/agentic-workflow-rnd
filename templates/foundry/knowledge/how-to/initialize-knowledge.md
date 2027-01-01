# Initialize project knowledge

## 1. Discovery

- Inspect the repository, manifest and existing documentation
- Identify the project's purpose and supported Foundry versions
- Identify existing development and testing procedures
- Ask the user about missing information

## 2. Installation

- Compare the template with the target project's `AGENTS.md`, `.codex/agents/` and `knowledge/`
- Agree with the user on how to resolve conflicts before copying files
- Copy missing files and merge approved changes into existing files at the project root, including the hidden `.codex/agents/` directory
- Ensure `.worktrees/` is excluded in the project's `.gitignore`, preserving existing rules
- Review the diff and untracked files to confirm existing project instructions and knowledge are preserved

## 3. Configuration

- Fill in the project overview in [AGENTS.md](../../AGENTS.md)
- Complete the [environment reference](../reference/environment.md)
- Adapt the [principles](../principles.md) to the project
- For systems, retain `knowledge/system/` and complete the GM agreements
- For modules, retain `knowledge/module/`
- For systems coordinating module development, retain both folders
- Remove unused template folders and their references from AGENTS.md and the knowledge index
- Review workflows and agent configurations

## 4. Knowledge

- Create the [architecture overview](../architecture/overview.md)
- Document important subsystems
- Preserve relevant existing knowledge
- Record known gotchas and significant decisions
- Update the [knowledge index](../INDEX.md)

## 5. Verification

- Verify paths, commands and internal links
- Check documentation against the implementation
- Report missing information and unresolved questions

## Rules

- Agree on the initialization scope with the user
- Preserve existing documentation until migration is approved
- Avoid documenting every implementation detail
- Create notes only when they provide lasting value
