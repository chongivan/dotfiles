---
name: mem
description: >
  save or load project context for AI session continuity — run at session end to save, session start to load
---

# mem

Converted from Antigravity global workflow `mem.md`. Follow these instructions when the user invokes /mem or asks for this workflow. Ignore Antigravity-only markers such as `// turbo-all` when running outside Antigravity.


// turbo-all

## Overview

This workflow manages a project memory file (`docs/00_mem.md`) that gives AI assistants full project context at the start of a new session. It always does both: **read** the existing memory, then **update** it with the current state.

## Step 1 — Find the memory file

1. Locate `docs/00_mem.md` in the current workspace
2. If it doesn't exist, create it with the template from Step 4
3. If it exists, read it fully — this is your project context

## Step 2 — Gather current state

Collect the following from the codebase (not from memory — actually check):

1. **Git status:** `git log --oneline -5` for recent commits
2. **Phase table:** Read `docs/01_phases/phase-*.md` to get current feature progress
3. **Active work:** Check `git status --short` and `git diff --stat` for uncommitted changes
4. **Test status:** Run the test suite (e.g., `npx vitest run`) and note pass/fail count
5. **Key config:** Check `wrangler.jsonc` or equivalent for deployment targets, DB IDs, etc.

## Step 3 — Update the memory file

Rewrite `docs/00_mem.md` using the template below. Rules:

- **Current state only** — write what is TRUE NOW, not what happened in the past
- **Bullet points only** — no prose, no narratives, no "we decided to..."
- **Facts over opinions** — no analysis, no recommendations
- **Under 150 lines** — if longer, you're writing too much
- **Timestamps only on decisions** — one `Last updated` date at top, dates on key decisions only
- **Don't duplicate docs** — reference phase/plan docs instead of restating their content
- **No secrets** — never include API keys, tokens, passwords, or database contents
- **Last Session is a rolling recap** — overwrite (not append) the `## Last Session` section each time. Max 8 bullet points. Action-oriented ("did X" not "discussed X"). This tells the next AI what happened this session.

## Step 4 — Memory file template

```markdown
# Project Memory
**Last updated:** YYYY-MM-DD

## Stack
- [runtime/framework]
- [database/storage]
- [key dependencies]

## Project Structure
- [brief layout of key directories]

## Current State
- [phase progress — e.g., "Phase 1: 4/6 features done"]
- [deployment target — e.g., "deployed to xxx.workers.dev"]
- [DB info — e.g., "curio-db (ID: xxx)"]
- [test status — e.g., "106 tests, all passing"]

## Last Session (YYYY-MM-DD)
- [action-oriented summary of what was done, max 8 bullets]
- [e.g., "removed vision section from landing page"]
- [e.g., "tested 7 color variants, selected Honey Wheat #edd9a3"]

## Active Work
- [what's in progress or was just completed]
- [uncommitted changes if any]

## Key Decisions
- [decision] (YYYY-MM-DD)
- [decision] (YYYY-MM-DD)

## Known Issues / WIP
- [blockers, bugs, incomplete tasks]

## User Preferences
- [coding style preferences]
- [naming conventions]
- [workflow preferences]
```

## Step 5 — Confirm to user

After updating, present a brief summary:

```
✅ Memory updated — docs/00_mem.md

[2-3 line summary of what changed or current state highlights]
```

If this is the start of a session (memory was loaded but nothing new to save), just confirm:

```
✅ Memory loaded — docs/00_mem.md

[2-3 line summary of current project state]
```
