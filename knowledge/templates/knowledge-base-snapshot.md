# Knowledge-base snapshot template

Use the following structure to render a named source into one Markdown file. State the directory against which every recorded path is relative. Include the complete body of each in-scope note, including frontmatter, code fences, and relative links. For each body, use an enclosing fence longer than any backtick run in that body. State whether each source file ends with a newline if exact reconstruction matters.

~~~~~md
# <Project> knowledge-base snapshot

- Source project and base directory: <project and path>
- Source revision or capture date: <revision and any uncommitted changes, or date for an unversioned source>
- Included scope: <directories and entry files>
- Exclusions: <intentional omissions>

## Empty directories

- `<relative directory>/`

## Files

### `<relative file path>`

````md
<complete original note body>
````
~~~~~

Before sharing, compare the path list and captured bodies with the source. Check an internal link after restoring its source and destination at their recorded paths. For an existing target, use the [upgrade procedure](../how-to/upgrade-a-project-knowledge-base.md).
