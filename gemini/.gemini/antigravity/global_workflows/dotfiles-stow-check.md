---
description: audit dotfiles symlinks — verify every tracked file in the stow repo is properly symlinked to its target location
---

// turbo-all

## Overview

Verify that every file tracked in `~/.dotfiles` (the GNU Stow repo) is correctly symlinked to its target location in `~`. Uses the repo's `.gitignore` as the source of truth for what should NOT be symlinked (ephemeral/auto-generated files).

## Step 1 — Discover Stow Packages

1. List all top-level directories in `~/.dotfiles` (excluding `.git`):
   ```
   ls -d ~/.dotfiles/*/ | grep -v '.git'
   ```
   These are the **stow packages** (e.g., `zsh`, `git`, `gemini`, `mise`, `p10k`).

2. Read `~/.dotfiles/.gitignore` to understand which paths are **excluded** from version control (and therefore should NOT be checked for symlinks).

## Step 2 — Audit Each Package

For each stow package, compare **what's in the repo** vs **what's symlinked in ~**.

For each package directory (e.g., `~/.dotfiles/zsh/`):

1. **List tracked files** in the package:
   ```
   git -C ~/.dotfiles ls-files <package>/
   ```
   This gives all git-tracked files — the source of truth for what SHOULD be symlinked.

2. **Check each file's symlink status** in the target location (`~`):
   - Derive the expected target path by stripping the package prefix
     (e.g., `zsh/.zshrc` → `~/.zshrc`, `gemini/.gemini/antigravity/global_workflows/gd.md` → `~/.gemini/antigravity/global_workflows/gd.md`)
   - Check if the target path exists and is a symlink pointing back to `~/.dotfiles/<package>/<path>`
   - Classify each file as:
     - ✅ **Linked** — symlink exists and points to the correct source
     - ❌ **Not linked** — file exists but is NOT a symlink (regular file — may have been overwritten by an app)
     - ⚠️ **Missing** — target path doesn't exist at all
     - 🔗 **Wrong target** — symlink exists but points somewhere else

3. **Check for broken symlinks** in the package's target area:
   ```
   find ~/<target_area> -maxdepth 2 -type l ! -exec test -e {} \; -print
   ```

## Step 3 — Report

Present a summary table per package:

```
## Dotfiles Symlink Audit

### Package: zsh
| Status | File | Target | Issue |
|--------|------|--------|-------|
| ✅ | .zshrc | ~/.zshrc | — |
| ❌ | .zshenv | ~/.zshenv | Regular file (not symlinked) |

### Package: gemini
| Status | File | Target | Issue |
|--------|------|--------|-------|
| ✅ | .gemini/antigravity/global_workflows/gd.md | ~/.gemini/... | — |
| ⚠️ | .gemini/antigravity/global_workflows/new-wf.md | ~/.gemini/... | Missing |
```

Then show a **totals summary**:

```
📊 Audit Summary:
- ✅ Linked: X files
- ❌ Not linked: Y files (need `stow -R <package>`)
- ⚠️ Missing: Z files (need `stow <package>`)
- 🔗 Wrong target: W files
- 💀 Broken symlinks: B files
```

## Step 4 — Offer Fixes

If any issues are found, offer to fix them:

1. **Not linked / Missing** → Ask: "Run `stow -R <package>` to restow? (y/n)"
2. **Regular file overwrites** → Ask: "Run `stow --adopt -R <package>` to adopt changes and restow? (y/n)"
   - **Warning**: `--adopt` will overwrite the repo version with the live file. Suggest `git diff` after to review.
3. **Broken symlinks** → Ask: "Remove broken symlinks? (y/n)"
4. **Wrong target** → Flag for manual review (don't auto-fix)

Execute fixes only after user confirmation.

## Rules

1. **`.gitignore` is the source of truth** — if a path is gitignored, it should NOT be symlinked, so skip it
2. **`git ls-files` is the file list** — only check files that git tracks, not everything in the directory
3. **Never auto-fix without asking** — always present the report first and ask before running stow commands
4. **Always suggest `git diff` after `--adopt`** — the user should review what changed
5. **Skip `.git/` and `README.md`** — these are repo-level files, not stow targets
