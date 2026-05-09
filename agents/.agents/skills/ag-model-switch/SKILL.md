---
name: ag-model-switch
description: >
  Programmatically switch Antigravity's AI model via CDP (Chrome DevTools Protocol).
  Auto-activates when a workflow or agent needs to change the active model — e.g.,
  switching to a cheaper model (Flash) for bulk work, then restoring the original model.
  Also activates when the user asks about model switching, model automation, or CDP control
  of Antigravity. Do NOT use for general coding tasks unrelated to model management.
---

# AG Model Switch

> Switch Antigravity's AI model programmatically via CDP — zero dependencies, works from any workflow.

## When to Use

- A workflow needs to switch to a **cheaper/faster model** for bulk operations (e.g., `/gd` using Flash for commits)
- A workflow needs to **restore the original model** after finishing cheap work
- The user asks about **automating model selection** in Antigravity
- Any task that needs to **read, list, or change** the currently active model

## When NOT to Use

- The user is manually picking a model from the UI (they don't need automation)
- A task that doesn't involve model switching at all
- CDP is not enabled (check prerequisites below)

## Prerequisites

CDP must be enabled in Antigravity. Verify with:

```bash
curl -s http://127.0.0.1:9222/json/version
```

If this fails, CDP is not running. The user needs to add `"remote-debugging-port": 9222` to `~/.antigravity/argv.json` and restart AG.

**Node.js** must be available via mise:

```bash
# Check node path
ls ~/.local/share/mise/installs/node/*/bin/node
```

## The Script

**Location**: `~/.gemini/antigravity/skills/ag-model-switch/scripts/ag-model-switch.mjs`

Zero-dependency Node.js script using native WebSocket + fetch (Node 24+).

### Commands

```bash
# Prefix for all commands (mise-managed Node)
AG_NODE="PATH=$HOME/.local/share/mise/installs/node/24.13.1/bin:$PATH"

# List all available models (marks the current one)
$AG_NODE node ~/.gemini/antigravity/skills/ag-model-switch/scripts/ag-model-switch.mjs --list

# Show current model name only
$AG_NODE node ~/.gemini/antigravity/skills/ag-model-switch/scripts/ag-model-switch.mjs --current

# Switch to a specific model (exact name)
$AG_NODE node ~/.gemini/antigravity/skills/ag-model-switch/scripts/ag-model-switch.mjs "Gemini 3 Flash"

# Switch using fuzzy match (substring)
$AG_NODE node ~/.gemini/antigravity/skills/ag-model-switch/scripts/ag-model-switch.mjs "flash"
$AG_NODE node ~/.gemini/antigravity/skills/ag-model-switch/scripts/ag-model-switch.mjs "opus"
$AG_NODE node ~/.gemini/antigravity/skills/ag-model-switch/scripts/ag-model-switch.mjs "sonnet"
```

### Exit Codes

| Code | Meaning |
|------|---------|
| `0`  | Success |
| `1`  | Error (no CDP, model not found, connection failed) |

### Output Format

| Output | Meaning |
|--------|---------|
| `OK: Switched to <model>` | Successfully switched |
| `OK: Already on <model>` | Already on that model (idempotent) |
| `OK: Clicked <model> (unverified)` | Clicked but couldn't verify DOM update |
| `FAIL: <reason>` | Script-level failure |
| `ERROR: <reason>` | Connection-level failure |

## Workflow Integration Pattern

### Basic: Switch and restore (hardcoded)

Use this in any workflow that needs a cheap model for grunt work:

```markdown
## Step 0 — Switch to fast model
// turbo
PATH="$HOME/.local/share/mise/installs/node/24.13.1/bin:$PATH" \
  node ~/.gemini/antigravity/skills/ag-model-switch/scripts/ag-model-switch.mjs "flash"

## ... workflow steps here ...

## Step N — Restore original model
// turbo
PATH="$HOME/.local/share/mise/installs/node/24.13.1/bin:$PATH" \
  node ~/.gemini/antigravity/skills/ag-model-switch/scripts/ag-model-switch.mjs "opus"
```

### Advanced: Save and restore (dynamic)

Capture the current model before switching, then restore it at the end:

```bash
# Save current model
ORIGINAL_MODEL=$(PATH="$HOME/.local/share/mise/installs/node/24.13.1/bin:$PATH" \
  node ~/.gemini/antigravity/skills/ag-model-switch/scripts/ag-model-switch.mjs --current)

# Switch to cheap model
PATH="$HOME/.local/share/mise/installs/node/24.13.1/bin:$PATH" \
  node ~/.gemini/antigravity/skills/ag-model-switch/scripts/ag-model-switch.mjs "flash"

# ... do work ...

# Restore original
PATH="$HOME/.local/share/mise/installs/node/24.13.1/bin:$PATH" \
  node ~/.gemini/antigravity/skills/ag-model-switch/scripts/ag-model-switch.mjs "$ORIGINAL_MODEL"
```

> **Note**: This save/restore pattern requires the workflow to support shell variable capture between steps. In `// turbo` workflows, each step runs independently — use the hardcoded pattern instead.

## Troubleshooting

### "No Antigravity workbench page found"
- CDP is not running. Check `curl -s http://127.0.0.1:9222/json/version`
- If it fails: add `"remote-debugging-port": 9222` to `~/.antigravity/argv.json` and restart AG

### "Model list not found in DOM"
- The model panel may not be visible in the AG sidebar
- AG UI may have updated — the DOM selectors need refreshing (see below)

### "FAIL: Model X not found"
- Use `--list` to see exact model names
- Try fuzzy matching: `"flash"` instead of `"Gemini 3 Flash"`

### DOM Selectors Broke After AG Update

The script targets AG's internal Tailwind CSS classes — these **will break** on major AG updates. To fix:

1. Run the CDP probe to discover new selectors:
   ```bash
   # Connect to AG and inspect model elements
   curl -s http://127.0.0.1:9222/json/list | python3 -m json.tool
   ```

2. Look for model buttons (elements containing "Gemini", "Claude", "GPT" in textContent)

3. Update these constants at the top of `ag-model-switch.mjs`:
   ```javascript
   const MODEL_ITEM_SELECTOR = 'button.cursor-pointer';  // HTML element + class
   const MODEL_ITEM_CLASS_FP = 'px-2 py-1 flex w-full items-center justify-between';  // class fingerprint
   const ACTIVE_CLASS_TOKEN = 'bg-gray-';  // indicates selected model
   const INACTIVE_PREFIX = 'hover:bg';  // hover variant (not selected)
   ```

4. The easiest way to probe is to run a Runtime.evaluate via WebSocket and inspect what elements contain model names. Reference: `LazyGravity/src/services/cdpService.ts` for the full-featured CDP implementation.

## Architecture Notes

- **Zero dependencies** — uses Node 24 native `WebSocket` and `fetch` (no npm install needed)
- **Node path**: `~/.local/share/mise/installs/node/24.13.1/bin/node` (via mise — never use brew/nvm)
- **CDP port**: `9222` (localhost only, safe)
- **Target discovery**: Finds the AG workbench page from `/json/list`, excludes Launchpad and jetski-agent
- **Context selection**: Prefers `cascade-panel` execution context, falls back to Extension or first available
- **Fuzzy matching**: Tries exact match first, then case-insensitive substring match

## Rules

1. **Always use mise-managed Node** — never `brew install node` or `nvm`
2. **Never modify `~/.antigravity/argv.json`** without user approval
3. **Always restore the original model** at the end of a workflow — don't leave the user on Flash
4. **DOM selectors are fragile** — if the script breaks after an AG update, probe the DOM first before modifying code
5. **The model panel must be visible** in AG's sidebar for the script to work — it reads elements that exist in the DOM
