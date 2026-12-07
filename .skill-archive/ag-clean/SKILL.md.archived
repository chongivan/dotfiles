---
name: ag-clean
description: >
  clean up Antigravity files to free RAM, disk space, and reduce context bloat — interactive, categorized, self-updating
---

# ag-clean

Converted from Antigravity global workflow `ag-clean.md`. Follow these instructions when the user invokes /ag-clean or asks for this workflow. Ignore Antigravity-only markers such as `// turbo-all` when running outside Antigravity.


## Prime Directives (in priority order)
1. **RAM** — free active memory consumed by conversations, indexing, and agents
2. **Disk Space** — reclaim storage from accumulated recordings, artifacts, and caches
3. **Context Bloat** — reduce conversation history that degrades agent performance

---

## Methods Registry

<!-- 
  This registry is the source of truth for all known cleanup methods.
  Phase 1 (Self-Update) will search the web and update this table if new methods are found.
  Last verified: 2026-03-13 | Antigravity version: 1.20.5
-->

### 🟢 WORKSPACE — targets a specific workspace's data (user chooses which)

| # | Directives | Method | Description | Risk | Reversible |
|---|---|---|---|---|---|
| W1 | RAM, CONTEXT | **Delete conversations** | Remove `.pb` files from `~/.gemini/antigravity/conversations/<id>.pb`. These are loaded into memory as context for new chats. Biggest RAM impact. | MED | NO |
| W2 | RAM, DISK | **Delete brain artifacts** | Remove `~/.gemini/antigravity/brain/<id>/` folders containing plans, tasks, walkthroughs, screenshots, recordings. | MED | NO |
| W3 | DISK | **Delete annotations** | Remove `.pbtxt` files from `~/.gemini/antigravity/annotations/<id>.pbtxt`. Lightweight metadata. | LOW | NO |

### 🔵 GLOBAL — cross-workspace data, affects all workspaces

| # | Directives | Method | Description | Risk | Reversible |
|---|---|---|---|---|---|
| G1 | DISK | **Purge browser recordings** | Delete `~/.gemini/antigravity/browser_recordings/` contents. WebP video recordings from browser subagent sessions. Can grow to hundreds of MB. | LOW | NO |
| G2 | DISK | **Purge HTML artifacts** | Delete `~/.gemini/antigravity/html_artifacts/` contents. Temporary HTML files generated during sessions. | LOW | NO |
| G3 | RAM, CONTEXT | **Clear state DB trajectories** | Run SQLite command on `~/.config/Antigravity/User/globalStorage/state.vscdb` to clear `antigravityUnifiedStateSync.trajectorySummaries`. Reduces stale context loaded at startup. | MED | NO |
| G4 | DISK | **Purge context state** | Delete `~/.gemini/antigravity/context_state/` contents. Cached context data from past sessions. | LOW | NO |
| G5 | DISK | **Purge code tracker** | Delete `~/.gemini/antigravity/code_tracker/` contents. File change tracking data. | LOW | NO |
| G6 | DISK | **Purge scratch files** | Delete `~/.gemini/antigravity/scratch/` contents. Temporary working files. | LOW | NO |

### 🟠 IDE — configuration adjustments (non-destructive)

| # | Directives | Method | Description | Risk | Reversible |
|---|---|---|---|---|---|
| I1 | RAM | **Create/update .antigravityignore** | Add `node_modules`, `dist`, `.git`, `build`, `vendor`, `*.lock` to `.antigravityignore` in workspace root. Prevents language server from indexing heavy directories. | LOW | YES |
| I2 | RAM | **Limit active agents** | Advise user to close unused agent conversations in Agent Manager. Each running agent consumes additional memory. | LOW | YES |
| I3 | RAM | **Reduce workspace scope** | Advise user to open subfolders instead of monorepo roots. Smaller workspace = less indexing = less RAM. | LOW | YES |

---

## Instructions

When the user invokes `/ag-clean`, follow all phases in order. Be conversational but concise. Always ask before deleting anything.

### Phase 1 — Self-Update

Search the web to check for the latest Antigravity version and any new cleanup methods.

1. Run these web searches:
   - `"Antigravity IDE latest version changelog [CURRENT_YEAR]"`
   - `"Antigravity IDE cleanup RAM disk context reduce memory [CURRENT_YEAR]"`
   - `"Antigravity IDE .gemini folder cleanup new methods [CURRENT_YEAR]"`

2. Compare findings against the **Methods Registry** above:
   - If a new method is discovered → add it to the registry and update `Last verified` date
   - If an existing method has changed (e.g., new file paths, deprecated approach) → update it
   - If the Antigravity version has changed → update the version in the registry header

3. Report to user:
   ```
   🔄 Self-Update Complete
   - Antigravity version: [version] (registry had: [old version])
   - Methods registry: [X methods, Y new/updated]
   ```

   If the workflow file was updated, briefly explain what changed.

### Phase 2 — Audit Current State

Measure the current resource footprint. Run these commands:

```bash
# Conversation files
echo "=== Conversations ===" && ls ~/.gemini/antigravity/conversations/*.pb 2>/dev/null | wc -l && du -sh ~/.gemini/antigravity/conversations/ 2>/dev/null

# Brain artifacts
echo "=== Brain Artifacts ===" && ls -d ~/.gemini/antigravity/brain/*/ 2>/dev/null | wc -l && du -sh ~/.gemini/antigravity/brain/ 2>/dev/null

# Annotations
echo "=== Annotations ===" && ls ~/.gemini/antigravity/annotations/*.pbtxt 2>/dev/null | wc -l && du -sh ~/.gemini/antigravity/annotations/ 2>/dev/null

# Browser recordings
echo "=== Browser Recordings ===" && du -sh ~/.gemini/antigravity/browser_recordings/ 2>/dev/null

# HTML artifacts
echo "=== HTML Artifacts ===" && du -sh ~/.gemini/antigravity/html_artifacts/ 2>/dev/null

# Context state
echo "=== Context State ===" && du -sh ~/.gemini/antigravity/context_state/ 2>/dev/null

# Code tracker
echo "=== Code Tracker ===" && du -sh ~/.gemini/antigravity/code_tracker/ 2>/dev/null

# Scratch
echo "=== Scratch ===" && du -sh ~/.gemini/antigravity/scratch/ 2>/dev/null

# State DB
echo "=== State DB ===" && ls -lh ~/.config/Antigravity/User/globalStorage/state.vscdb 2>/dev/null
```

Present results as a summary table:

```
📊 Antigravity Resource Audit

| Category | Count | Size | Directives |
|---|---|---|---|
| Conversations (.pb) | XX | XX MB | RAM, CONTEXT |
| Brain artifacts | XX | XX MB | RAM, DISK |
| Annotations | XX | XX MB | DISK |
| Browser recordings | — | XX MB | DISK |
| HTML artifacts | — | XX MB | DISK |
| Context state | — | XX MB | DISK |
| Code tracker | — | XX MB | DISK |
| Scratch | — | XX MB | DISK |
| State DB | — | XX MB | RAM, CONTEXT |
| **TOTAL** | | **XX MB** | |
```

### Phase 3 — Present Methods & Ask What to Clean

Present the methods grouped by category. For each category, show:

```
🟢 WORKSPACE Methods (target a specific workspace)
  W1. Delete conversations — [RAM, CONTEXT] — Risk: MED
  W2. Delete brain artifacts — [RAM, DISK] — Risk: MED
  W3. Delete annotations — [DISK] — Risk: LOW

🔵 GLOBAL Methods (affect all workspaces)
  G1. Purge browser recordings — [DISK] — Risk: LOW
  G2. Purge HTML artifacts — [DISK] — Risk: LOW
  G3. Clear state DB trajectories — [RAM, CONTEXT] — Risk: MED
  G4. Purge context state — [DISK] — Risk: LOW
  G5. Purge code tracker — [DISK] — Risk: LOW
  G6. Purge scratch files — [DISK] — Risk: LOW

🟠 IDE Methods (configuration, non-destructive)
  I1. Create/update .antigravityignore — [RAM] — Risk: LOW
  I2. Limit active agents — [RAM] — Risk: LOW
  I3. Reduce workspace scope — [RAM] — Risk: LOW
```

Then ask:
> Which methods do you want to run? You can say:
> - Specific IDs: `W1, G1, G2`
> - A category: `all WORKSPACE`, `all GLOBAL`, `all IDE`
> - A directive: `all RAM`, `all DISK`, `all CONTEXT`
> - `all` to run everything
> - `quick` for just LOW-risk methods

### Phase 4 — Execute Selected Methods

For **each** selected method, in order:

#### For 🟢 WORKSPACE methods:

1. **First, ask which workspace to target.** List the conversation `.pb` files by size (largest first), cross-referencing conversation IDs with any known titles from conversation summaries in context. Present like:

   ```
   Which workspace conversations do you want to clean?
   
   | # | Size | Conversation ID | Title (if known) |
   |---|---|---|---|
   | 1 | 33 MB | 416e7385... | — |
   | 2 | 27.7 MB | edcdd11a... | — |
   | ...
   
   Options:
   - Specific numbers: `1, 3, 5`
   - `all` to delete all conversations
   - `all except current` to keep the active conversation
   ```

2. **Show what will be deleted:**
   ```
   🟢 W1: Delete conversations
   
   Files to delete:
   - ~/.gemini/antigravity/conversations/416e7385...pb (33 MB)
   - ~/.gemini/antigravity/conversations/edcdd11a...pb (27.7 MB)
   
   Total: 60.7 MB will be freed
   ⚠️  This is NOT reversible. Conversation history will be permanently lost.
   
   Proceed? [y/n]
   ```

3. **Only on explicit "y" or "yes"** → execute the deletion commands
4. **Report result:**
   ```
   ✅ W1 complete — deleted 2 conversations, freed 60.7 MB
   ```

#### For 🔵 GLOBAL methods:

1. **Show what will be affected:**
   ```
   🔵 G1: Purge browser recordings
   
   Directory: ~/.gemini/antigravity/browser_recordings/
   Size: 245 MB
   Contents: WebP video recordings from browser subagent sessions
   ⚠️  This is NOT reversible.
   
   Proceed? [y/n]
   ```

2. **Only on explicit "y" or "yes"** → execute
3. **Report result**

For G3 (State DB), the command is:
```bash
sqlite3 ~/.config/Antigravity/User/globalStorage/state.vscdb \
  "UPDATE ItemTable SET value = '' WHERE key = 'antigravityUnifiedStateSync.trajectorySummaries';"
```

#### For 🟠 IDE methods:

These are advisory/non-destructive. Present the recommendation and offer to implement it:

For I1:
```
🟠 I1: Create/update .antigravityignore

This creates a file at [workspace]/.antigravityignore that prevents the language server
from indexing heavy directories, significantly reducing RAM usage.

Suggested contents:
  node_modules/
  dist/
  build/
  .git/
  vendor/
  *.lock
  __pycache__/
  .next/
  .nuxt/

Create this file? [y/n]
```

For I2 and I3, simply present the advice — no file operations needed.

### Phase 5 — Post-Cleanup Summary

After all selected methods are complete:

1. **Re-run the audit** from Phase 2
2. **Show before → after comparison:**

   ```
   🧹 Cleanup Complete!
   
   | Metric | Before | After | Freed |
   |---|---|---|---|
   | Conversations | 100 (450 MB) | 12 (45 MB) | 405 MB |
   | Brain artifacts | 95 (180 MB) | 10 (20 MB) | 160 MB |
   | Browser recordings | 245 MB | 0 MB | 245 MB |
   | **TOTAL** | **875 MB** | **65 MB** | **810 MB** |
   ```

3. **Advise restart:**
   ```
   ⚠️  Restart Antigravity IDE to release freed RAM.
   
   The deleted conversations and artifacts were likely still loaded in memory.
   A restart ensures the memory is actually freed.
   ```

---

## Important Safety Rules

1. **NEVER delete without explicit user confirmation** — always show files + sizes first
2. **NEVER auto-run deletion commands** — set `SafeToAutoRun` to `false` for all `rm` and `sqlite3` commands
3. **NEVER delete the current conversation** — always preserve the active `.pb` file
4. **NEVER delete `~/.gemini/antigravity/knowledge/`** — this contains user's curated knowledge base
5. **NEVER delete `~/.gemini/antigravity/global_workflows/`** — this contains workflows including this one
6. **NEVER delete `~/.gemini/antigravity/skills/`** — this contains user's custom skills
7. **NEVER delete `~/.gemini/antigravity/prompting/`** — this contains user's prompting config
8. **NEVER modify `~/.gemini/antigravity/mcp_config.json`** — this contains MCP server configuration
9. **NEVER modify `~/.gemini/antigravity/user_settings.pb`** — this contains user preferences
