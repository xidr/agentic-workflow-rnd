---
title: Set Claude Code's auto-compact window
created: 2026-11-03
updated: 2026-11-18
verified: 2026-11-03
tags: [claude-code, usage, context, settings]
status: active
source: chat 2026-11-03; checked against the Claude Code 2.1.296 binary on the host
---

# Set Claude Code's auto-compact window

**TL;DR:** The window is `autoCompactWindow` in `~/.claude/settings.json` **on the host** (`~/.claude/settings.json`; user home in `~/SERVER.md`), in tokens from 100000 to 1000000, or `"auto"`. The GM chose **300000** for all models on 2026-11-03, and on 2026-11-11 **200000 for Sonnet** (the `Builder`), keeping 300000 for Opus (the planner) and everything else. Change it with a `python3` one-liner (the host has no `jq`); the desktop app's settings and `/autocompact` can't do it from a Code-tab session.

## Why the app can't change it

- Code-tab sessions for this repo run Claude Code on the Foundry host over SSH. That Claude Code reads its settings from the host's `~/.claude/settings.json`, which the desktop app doesn't read or write.
- `/autocompact` opens an interactive terminal dialog, and the Code tab doesn't support those. It works in a `claude` terminal on the host, where it saves a per-model value (see below).

## Set it

Keep the file's other keys (`theme`, `model`) and change only this one:

```bash
python3 -c 'import json,os; p=os.path.expanduser("~/.claude/settings.json"); s=json.load(open(p)); s["autoCompactWindow"]=300000; open(p+".tmp","w").write(json.dumps(s,indent=2)+"\n"); os.replace(p+".tmp",p); print(open(p).read())'
```

Sonnet's own value (the commands write a temporary file and replace the original only once it is written; both were run on a copy of the host file on 2026-11-18 and kept every key):

```bash
python3 -c 'import json,os; p=os.path.expanduser("~/.claude/settings.json"); s=json.load(open(p)); s.setdefault("modelSettings",{}).setdefault("claude-sonnet-5-5",{})["autoCompactWindow"]=200000; open(p+".tmp","w").write(json.dumps(s,indent=2)+"\n"); os.replace(p+".tmp",p); print(open(p).read())'
```

Current file (2026-11-11; the file before this change is `settings.json.bak-2026-11-11` beside it):

```json
{
  "theme": "dark",
  "model": "sonnet",
  "autoCompactWindow": 300000,
  "modelSettings": {
    "claude-sonnet-5-5": {
      "autoCompactWindow": 200000
    }
  }
}
```

Opus has no entry of its own: it takes the top-level 300000. Not verified on 2026-11-11: that `claude-sonnet-5-5` is the key the app's Sonnet sessions match (the name is in the 2.1.296 binary), and Sonnet 5.5's own context limit. A Sonnet session that compacts near 200k confirms it; one that runs past it means the key is wrong.

- **Values:** an integer from 100000 to 1000000, or `"auto"` (the window tuned for the model; 1M for Opus).
- **Top level applies to every model.** For a single model, use `modelSettings` keyed by the canonical model name, which replaces the top-level value for that model within the same file:
  ```json
  { "modelSettings": { "<canonical model name>": { "autoCompactWindow": 300000 } } }
  ```
  The canonical name also matches its dated, `[1m]`, Bedrock and Vertex spellings. `/autocompact` saves here.
- **The environment variable wins:** if `CLAUDE_CODE_AUTO_COMPACT_WINDOW` is set, it overrides the setting. Not set on the host as of 2026-11-03.
- **When it applies:** a new or resumed session is sure to pick it up. Whether a running session does was not checked.
- Subagent definitions can also set `autoCompactWindow`, but it can only lower the window they inherit.

## Choosing the size

- Every turn sends the whole conversation again. Cached tokens are cheaper but still count toward usage limits, so a session near the cap costs roughly in proportion to the cap on each turn.
- A smaller window compacts sooner. Each compaction is an extra model call, and its summary drops detail, so a very small window (100k) compacts several times during a big task in this repo (pack JSON, build output, book extracts).
- Tasks here pass 200k quickly. 200k was tried and the GM raised it to 300k: fewer compactions keep a long task easier to follow, at about 1.5× the per-turn cost of 200k and far below 1M.
- **Per model since 2026-11-11** ([2026-11-11-opus-plans-sonnet-builds-opus-reviews](../decisions/2026-11-11-opus-plans-sonnet-builds-opus-reviews.md)): Sonnet builds from a committed `PLAN.md` in small committed steps, so a compaction loses little and 200k is cheaper per turn. Since 2026-11-18 Sonnet runs as the `Builder` subagent, not as a switched main session ([claude-code-settings](../topics/claude-code-settings.md)); TODO: unverified whether a subagent takes the per-model window or its parent's. Opus plans in plan mode, where the plan and the GM's answers exist only in the conversation until approval, so it keeps 300k. If Sonnet sessions become hard to follow again, as at 200k before, raise it back.

## What makes a small window safe

- Lasting facts go into this knowledge base, so a compaction or a fresh session loses little; agents re-read only the notes they need.
- Start a new session per unrelated task; the GM does this.
- Bug and feature notes are filled in at commit time ([commit-and-test](commit-and-test.md)), so a long task that compacts before its commit has only the summary as its record. Writing the note early and updating it during the task closes that gap (suggested, not yet in `CLAUDE.md`).
- Large reads fill the window fastest: search instead of reading whole files, and keep build output short.
- Opus uses more of the usage limits per token than Sonnet. The host default is Sonnet; use Opus for hard design or debugging work.

## Related

- [commit-and-test](commit-and-test.md)
