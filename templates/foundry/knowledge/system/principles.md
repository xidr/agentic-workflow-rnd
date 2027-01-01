# System principles

- **Warn, don't block** — Allow soft game-rule exceptions. Warn before confirmation and persist a visible marker on the result.
- **Strict safeguards** — Enforce technical requirements, permissions, idempotency and data integrity.
- **Rules authority** — Follow designated rulebooks and GM decisions. Clarify ambiguous or conflicting interpretations.
- **Ruleset separation** — Preserve supported rulesets and isolate house rules from standard behavior.
- **Localization** — Externalize user-facing text and keep supported translations synchronized.

## Trusted players

Apply only when explicitly agreed with the GM.

- Assume players and installed modules are trusted.
- Protect against accidental misuse, duplicate actions and stale state.
- Avoid anti-cheat measures against deliberate manipulation
  through macros or developer tools.
- Preserve permissions and GM-only operations.
