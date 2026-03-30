---
description: audit dotfiles symlinks and security — verify symlinks, scan for secrets, and check .gitignore coverage
---

// turbo-all

## Overview

Verify that every file tracked in `~/.dotfiles` (the GNU Stow repo) is correctly symlinked to its target location in `~`, **and** scan all tracked files for accidentally committed secrets. Uses the repo's `.gitignore` as the source of truth for what should NOT be symlinked (ephemeral/auto-generated files).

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
   - **⚠️ GNU Stow uses RELATIVE symlinks** (e.g., `../../.dotfiles/mise/.config/mise/config.toml`). You MUST resolve symlinks with `realpath` before comparing. NEVER compare raw `readlink` output against absolute paths — it will false-positive on every file.
   - Use this single script to check ALL files in one pass:
     ```bash
     cd ~/.dotfiles && git ls-files gemini/ mise/ p10k/ zsh/ | while IFS= read -r f; do
       pkg="${f%%/*}"; rel="${f#$pkg/}"; target="$HOME/$rel"
       expected=$(realpath "$HOME/.dotfiles/$f" 2>/dev/null)
       if [ -L "$target" ]; then
         actual=$(realpath "$target" 2>/dev/null)
         [ "$actual" = "$expected" ] && echo "OK|$pkg|$rel" || echo "WRONG|$pkg|$rel|points to $actual"
       elif [ -e "$target" ]; then
         echo "NOLINK|$pkg|$rel"
       else
         echo "MISSING|$pkg|$rel"
       fi
     done
     ```
   - Classify each file as:
     - ✅ **Linked** — resolved symlink matches resolved source
     - ❌ **Not linked** — file exists but is NOT a symlink
     - ⚠️ **Missing** — target path doesn't exist at all
     - 🔗 **Wrong target** — symlink resolves to a different file

3. **Check for broken symlinks** in the package's target area:
   ```
   find ~/<target_area> -maxdepth 2 -type l ! -exec test -e {} \; -print
   ```

## Step 3 — Security Audit

Scan all tracked files for accidentally committed secrets. Run each check as a **separate, simple command** — do NOT chain them into one giant command (they hang).

**⚡ PARALLELISM: All security scans (3a–3g) are independent. Fire ALL of them in parallel (same tool call batch). Do NOT run them sequentially — that wastes tokens and time.**

### 3a. Sensitive file extensions

Check if any tracked files have dangerous extensions:
```
git -C ~/.dotfiles ls-files | grep -iE '\.(env|key|pem|p12|pfx|credentials|secret)$'
```

### 3b. Private key blocks

Scan for embedded private keys:
```
git -C ~/.dotfiles grep -rl 'BEGIN.*PRIVATE KEY' -- '*.json' '*.toml' '*.zsh*' '*.sh' '*.cfg' '*.conf'
```

### 3c. Hardcoded tokens and credentials

Scan non-markdown config files for secrets. Run **one grep per file type** to avoid hangs:
```
git -C ~/.dotfiles grep -inE '(token|password|secret|credential)\s*[:=]\s*["'"'"'][A-Za-z0-9]' -- '*.json'
git -C ~/.dotfiles grep -inE '(token|password|secret|credential)\s*[:=]\s*["'"'"'][A-Za-z0-9]' -- '*.toml'
```

### 3d. Cloud provider credential patterns

Check for known credential formats (AWS, GCP, OpenAI, etc.):
```
git -C ~/.dotfiles grep -nE 'AKIA[0-9A-Z]{16}' .
git -C ~/.dotfiles grep -nE 'AIza[0-9A-Za-z_-]{35}' .
git -C ~/.dotfiles grep -nE 'sk-[a-zA-Z0-9]{20,}' .
```

### 3e. Shell exports with inline secrets

Check `.zshrc`, `.zprofile`, and other shell files for hardcoded exports:
```
grep -nE 'export\s+\w*(KEY|TOKEN|SECRET|PASSWORD)\w*=\s*[^$]' ~/.dotfiles/zsh/.zshrc ~/.dotfiles/zsh/.zprofile
```
Ignore lines that reference `$` (environment variable references are fine — only flag literal values).

### 3f. Git history for deleted secrets

Check if any sensitive files were ever committed and then removed:
```
git -C ~/.dotfiles log --all --diff-filter=D --name-only --format="" -- '*.env' '*.key' '*.pem' '*.secret'
```

### 3g. .gitignore coverage check

Verify the `.gitignore` covers these essential patterns (flag any that are missing):
- `.env` files
- SSH keys (`id_*`, `*.pem`, `*.key`)
- History files (`*_history`, `*history`)
- Local override files (`*.local` or `.zshrc.local`)
- Session/cookie data
- `.DS_Store`

### Security Report

Present results as:

```
## 🔒 Security Audit

| Check | Result |
|-------|--------|
| Sensitive file extensions | ✅ None / 🚨 Found: [list] |
| Private key blocks | ✅ None / 🚨 Found: [list] |
| Hardcoded tokens/credentials | ✅ None / 🚨 Found: [list] |
| Cloud credential patterns | ✅ None / 🚨 Found: [list] |
| Shell exports with secrets | ✅ None / 🚨 Found: [list] |
| Deleted secrets in git history | ✅ None / ⚠️ Found: [list] |
| .gitignore coverage | ✅ Complete / ⚠️ Missing: [list] |
```

If any 🚨 findings: **stop and alert the user immediately** — do not proceed to fixes until secrets are addressed. Recommend:
1. Revoke/rotate any exposed credentials
2. Remove from repo: `git rm --cached <file>` + commit
3. If already pushed: use `git filter-repo` or BFG Repo-Cleaner to purge from history
4. Add the pattern to `.gitignore`

## Step 4 — Symlink Report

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

## Step 5 — Offer Fixes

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
6. **Run security scans as separate simple commands** — never chain multiple greps into one giant command (they hang on large repos)
7. **Run ALL security scans in parallel** — scans 3a–3g are independent. Fire them all in the same tool call batch. Serial execution wastes tokens and time.
8. **Resolve symlinks with `realpath` before comparing** — GNU Stow creates relative symlinks. Never compare raw `readlink` output against absolute paths. Always resolve both sides first.
9. **Security findings block all other fixes** — if secrets are found, address those first before restowing
10. **Never display actual secret values** — show filenames and line numbers only, never echo the secret itself
