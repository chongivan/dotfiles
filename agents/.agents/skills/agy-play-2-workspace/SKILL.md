---
name: agy-play-2-workspace
description: >
  Promote the current playground/workspace to a new directory and open AG there
---

# agy-play-2-workspace

Converted from Antigravity global workflow `agy-play-2-workspace.md`. Follow these instructions when the user invokes /agy-play-2-workspace or asks for this workflow. Ignore Antigravity-only markers such as `// turbo-all` when running outside Antigravity.


## Instructions

When the user invokes `/agy-play-2-workspace`, promote the current AG workspace (typically a playground) to a permanent workspace directory of their choosing.

### Step 1 — Identify the current workspace

Read the current workspace path from the `user_information` metadata (the active workspace URI). Confirm it with the user:

> **Current workspace:** `<path>`
> **Target directory?** (e.g. `~/dev/iv/my_project`)

If the user provides a relative name (e.g. `yt_transcript`), resolve it under `~/dev/iv/` as a sensible default. Always confirm the resolved absolute path before proceeding.

### Step 2 — Validate

Before doing anything:

1. Confirm the **source** directory exists and has files in it
2. If the **target** directory already exists and is non-empty, **STOP and warn the user** — ask how to proceed (merge, overwrite, or abort)
3. If the target doesn't exist, that's fine — we'll create it

### Step 3 — Copy files

// turbo

```bash
mkdir -p "<TARGET_DIR>"
cp -a "<SOURCE_DIR>/." "<TARGET_DIR>/"
```

**Why `cp -a source/.`**: The `-a` flag preserves permissions, timestamps, symlinks, and the `/.` ensures hidden files (dotfiles like `.gitignore`, `.env`, `.agent/`) are included without nesting the source directory inside the target.

After the copy, verify the target has files:

// turbo

```bash
ls -la "<TARGET_DIR>/" | head -20
```

### Step 4 — Open AG in the new workspace

```bash
agy -r "<TARGET_DIR>"
```

- **`-r` / `--reuse-window`**: Repoints the CURRENT AG window to the new directory. The window reloads in-place.
- **Cwd**: Use the **current workspace path** (from `user_information`) as the working directory for the command. Never use the target path as Cwd.
- **SafeToAutoRun**: `false` — always ask permission.
- **WaitMsBeforeAsync**: `3000`

### Step 5 — Report

After opening the new window, tell the user:

```
✅ Promoted to workspace:
   From: <SOURCE_DIR>
   To:   <TARGET_DIR>

⚠️  Heads up:
   - Your conversation history stays linked to the OLD path
   - This window will reload with fresh context at the new path
   - The old playground still exists — you can delete it manually
     or run: rm -rf "<SOURCE_DIR>"
```

## Rules

1. **Always confirm the target path** before copying — never assume
2. **Never delete the source** automatically — only suggest the rm command
3. **Warn if target is non-empty** — never silently overwrite
4. **Use `cp -a source/.`** — not `cp -r source/*` — to include dotfiles
5. **Open with `-r` (reuse-window)** — repoints the current window to the new path
