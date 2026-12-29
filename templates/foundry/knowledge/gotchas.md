# Gotchas

Non-obvious behavior and recurring mistakes worth remembering.

## Entry format

### Short descriptive title

- **Problem:** What can go wrong?
- **Cause:** Why does it happen?
- **Solution:** How can it be avoided or resolved?

## Rules

- Record verified, reusable findings
- Keep entries short and actionable
- Link to detailed notes when necessary
- Remove obsolete entries
- Track unresolved defects in bug records

## Foundry

### Foundry v14 templates bypass HTTP interception

- **Problem:** Worktree JavaScript may run against outdated templates.
- **Cause:** Foundry retrieves Handlebars templates through its socket
  and caches compiled partials.
- **Solution:** Register changed templates directly in the client.
  See [Test in Foundry](how-to/test-in-foundry.md#browser-local-overrides).
