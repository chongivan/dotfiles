---
name: ag-skill-workflow-create
description: 'Scaffold a new agent skill from a plain-language description. Creates it in the shared dotfiles skills repo (global) or the project .agents/skills folder (project), then links it so both Codex and Claude Code pick it up. Use when the user asks to create, scaffold or add a skill, or invokes /ag-skill-workflow-create.'
---

# ag-skill-workflow-create

Create a skill once, in the right place, so every harness sees it. Everything is a skill now: Antigravity workflows are retired, so there is no skill-vs-workflow choice.

## Where skills live

| Scope | Write here | Then run | Seen by |
|---|---|---|---|
| Global | `~/.dotfiles/agents/.agents/skills/<name>/SKILL.md` | `cd ~/.dotfiles && stow -R agents && bin/agents-sync --global` | Codex via `~/.agents/skills`, Claude Code via symlinks in `~/.claude/skills` |
| Project | `<repo>/.agents/skills/<name>/SKILL.md` | `~/.dotfiles/bin/agents-sync --project <repo>` | Codex natively, Claude Code via committed relative symlink in `<repo>/.claude/skills` |

Never write directly into `~/.codex/skills`, `~/.claude/skills`, `<repo>/.claude/skills` or `~/.gemini`. See `~/.dotfiles/README.md` for the full picture.

## Mandatory execution rules

Each `⛔ STOP` is one assistant turn: output the message, then yield. Do not batch gates, even when the answer seems obvious.

## Step 1 — Gather context

Ask, unless already given:

> What should this skill do? When would you use it, and should the agent pick it up automatically or only when you call it by name?

Extract purpose, trigger phrases, and whether it is global (useful in any project) or project-specific (depends on this repo's files or tooling).

## Step 2 — Confirm scope and name

Present:

```
📋 Scope: global  (reason: ...)   — or —   project: <repo>  (reason: ...)
📝 Name options (kebab-case, max 64 chars):
1. ...  2. ...  3. ...  4. ...  5. ...
Auto-activate: yes/no (reason)
```

⛔ **STOP — wait for scope, name, and auto-activation to be confirmed.**

## Step 3 — Research

Run at least 3 web searches on the skill's subject (`"<topic> best practices <year>"`, `"<topic> common mistakes"`, `"<topic> tools"`; add `"<topic> AI agent automation"` for coding topics). Summarize the findings in a few lines. No stop needed here.

## Step 4 — Write SKILL.md

Template:

```markdown
---
name: <name>
description: '<what it does and when to use it, with the trigger phrases a user would say. Single-quoted. No colon-space, hashes, tildes, percent signs, brackets or quotes inside.>'
---

# <Display name>

> One-line purpose.

## When to use
- ...

## Instructions
### Step 1 — ...
### Step 2 — ...

## Rules
1. ...
```

Rules for the file:

- `name` equals the folder name, lowercase, hyphens only.
- `description` is single-quoted and under 1024 characters. Put the main use case first. Add `disable-model-invocation: true` only for action-heavy skills the user must invoke by hand (Claude Code honors it; Codex ignores it).
- Keep SKILL.md under 5,000 words. Put scripts in `scripts/`, long reference material in `references/`, and point to them with paths relative to the skill folder.
- When referencing agent tools, name both variants, e.g. `WebSearch` (Claude Code) / web search (Codex).
- Reference secrets by file path, never by value.
- If the skill should also show up in Codex's UI with a custom label, add `agents/openai.yaml` with `interface.display_name` and `interface.short_description`. Optional.

Before writing, verify: scope confirmed, name confirmed, research done. Then write the file to the path from the table above. Never overwrite an existing skill without asking.

## Step 5 — Link and verify

Global:

```bash
cd ~/.dotfiles && stow -R agents && bin/agents-sync --global
head -3 ~/.agents/skills/<name>/SKILL.md
head -3 ~/.claude/skills/<name>/SKILL.md
```

Project:

```bash
~/.dotfiles/bin/agents-sync --project <repo>
ls -l <repo>/.claude/skills/<name>
```

Report:

```
✅ Created skill: <path>
Codex:       <path it reads>  ✅
Claude Code: <path it reads>  ✅  (visible in the next session)
Invoke with /<name> in Claude Code or $<name> in Codex.
```

For a global skill, offer to commit in `~/.dotfiles`. For a project skill, remind the user to commit both `.agents/skills/<name>` and the `.claude/skills/<name>` symlink.

## Rules

1. Always confirm scope and name before writing.
2. Always research before writing, even for simple skills.
3. Always write to the dotfiles repo or the project `.agents/skills`, never to a harness-private folder.
4. Always run `agents-sync` after writing; a skill only Codex can see is a bug.
5. Always single-quote `description`; malformed frontmatter loads with no description and never triggers.
