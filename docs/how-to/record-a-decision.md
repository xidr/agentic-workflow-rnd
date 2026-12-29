# Record a maintainer decision

Use a decision record when a future maintainer may need to know why a choice was made.

## Create a record

1. Check the [decision index](../decisions/INDEX.md) for related choices.
2. Copy the [decision template](../templates/decision.md) to `docs/decisions/YYYY-MM-DD-short-title.md`.
3. Give the record a descriptive heading. Use the date in the filename and set the author to `human` or `ai` according to who wrote the record.
4. Explain the problem, the choice, the reasoning and the consequences. Omit **Alternatives considered** and **Related links** when irrelevant.
5. Add the question, record link, status and author to the index. Check the links in both files.

## Update the status

- Start with `proposed` while the choice is under consideration.
- Change it to `accepted` or `rejected` when the maintainer decides. Link to evidence of the decision when available.
- When a new accepted decision replaces an accepted one, mark the older record `superseded`. Add a bullet below its author using the replacement's title and filename, for example `- **Superseded by:** [New decision](YYYY-MM-DD-new-decision.md)`.

Update the index whenever the record's status changes.
