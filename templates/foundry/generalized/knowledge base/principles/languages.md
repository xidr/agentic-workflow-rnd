---
title: Working and player-facing languages
created: 2026-12-03
updated: 2026-12-03
tags: [principles, i18n]
status: active
source: AGENTS.md and topics/system/localization.md
---

# Working and player-facing languages

Speak English with the user unless the current prompt explicitly asks for another language. Write project instructions, agent role files, plans, knowledge-base notes, code comments and commit messages in English.

Put player-facing system strings in `lang/en.json` and `lang/ru.json` and keep their keys in step. Existing Foundry localization keys can be used where applicable. Compendium content follows the [compendium convention](compendium-identity-and-text.md).

Verify that new system strings resolve in both languages and pass the package’s language-key test (for example, `test/lang-keys.test.mjs`).

[Working-language decision](../decisions/2026-11-11-kb-setup-v4-workflow.md) · [Localization](../topics/system/localization.md)
