---
description: show git diff and suggest separate atomic commits in logical order
---

// turbo-all

**Path argument:** If a path is provided (e.g., `/gd docs/` or `/gd lib/core/transitions/`), scope ALL commands to that path only.

## Step 0 — Switch to cost-efficient model

> [!NOTE]
> `/gd` uses **Gemini 3.1 Pro (Low)** by default to save costs. If you want to stay on your current model, tell the agent (e.g., "use current model" or "skip model switch").

1. Save the current model name to a temp file:
```bash
PATH="$HOME/.local/share/mise/installs/node/24.13.1/bin:$PATH" node ~/.gemini/antigravity/skills/ag-model-switch/scripts/ag-model-switch.mjs --current > /tmp/.gd-original-model.txt
```

2. Switch to Gemini 3.1 Pro (Low):
```bash
PATH="$HOME/.local/share/mise/installs/node/24.13.1/bin:$PATH" node ~/.gemini/antigravity/skills/ag-model-switch/scripts/ag-model-switch.mjs "Gemini 3.1 Pro (Low)"
```

3. Confirm the switch: `🔄 Switched to Gemini 3.1 Pro (Low) for /gd workflow`

## Step 1 — Gather changes

1. Run `git status --short [PATH]` to see all changes
2. Run `git diff --stat [PATH]` to show changed files summary
3. Run `git diff [PATH]` to show actual changes to tracked files
4. **For any UNTRACKED files shown in `git status`**, briefly describe what they are — these are EQUALLY part of the commit plan as modified files

> [!IMPORTANT]
> **Verification gate — do this BEFORE moving to Step 2.**
> List EVERY file from `git status` output as a numbered checklist. Both modified (`M`) AND untracked (`??`) files. This is your master list. In Step 3, EVERY file on this list MUST appear in exactly one commit. If a file is missing from any commit, your plan is WRONG.

## Step 2 — Security audit

> [!CAUTION]
> **This step is a HARD GATE.** If secrets are found, STOP. Do NOT proceed to commit planning. Alert the user immediately.

Scan all changed files for accidentally included secrets using `grep_search` tool — do NOT use terminal `git diff | grep` (causes race conditions with the AG UI).

Run ALL file scans in parallel:

### 2a. Scan changed files for secret patterns

Use `grep_search` on each changed file from Step 1 with:
- **Query (regex):** `AKIA|AIza|sk-[a-zA-Z0-9]{20}|ghp_|github_pat_|BEGIN.*PRIVATE KEY|sk-proj`
- **CaseInsensitive:** true
- **IsRegex:** true
- **MatchPerLine:** true

### 2b. Scan changed files for hardcoded credentials

Use `grep_search` on each changed file with:
- **Query (regex):** `(password|passwd|secret|api_key|access_key|client_secret)\s*[:=]\s*["']`
- **CaseInsensitive:** true
- **IsRegex:** true
- **MatchPerLine:** true
- Ignore false positives in comments (e.g. "Design tokens", "client_secret_key" as a variable name in auth code).

### 2c–2d. Check for sensitive untracked files

Review the `git status` output from Step 1 for any `??` files matching `.env`, `.pem`, `.key`, `.p12`, `.credentials`, `id_rsa`, `client_secret`. No tool needed — just read the status output you already have.

### Security verdict

If **any** check returns matches:

```
🚨 SECRETS DETECTED — BLOCKING COMMIT

| Check | Finding |
|-------|---------|
| Secret patterns | 🚨 Found: [file:line — pattern type, NOT the actual value] |
| Hardcoded credentials | 🚨 Found: [file:line — variable name only] |
| Sensitive files | 🚨 Found: [filename] |

⛔ DO NOT COMMIT. Recommended actions:
1. Remove the secret from the code
2. Use environment variables or a secret manager instead
3. Add the file to .gitignore if it should never be tracked
4. If already committed elsewhere: revoke/rotate the credential immediately
```

**NEVER display the actual secret value — show file, line number, and pattern type only.**

If all checks are clean:

```
🔒 Security audit: ✅ passed (no secrets detected)
```

Then proceed to Step 3.

## Step 3 — Review conversation context

Before grouping changes, **review the conversation history** to understand:
- What tasks were performed and in what order
- Which files are logically related (part of the same feature/fix)
- What the intent behind each change was

## Step 4 — Group into atomic commits

**CRITICAL: Read EVERY line of the diff output.** Group all changes into separate atomic commits where each commit:
- Represents **one logical unit of work** (one feature, one fix, one refactor)
- Leaves the codebase in a working state
- Does NOT mix unrelated concerns (e.g., don't combine a bugfix with a docs update)

> ⛔ **EVERY file from the verification gate checklist MUST appear in exactly one commit.** Do NOT drop untracked files. Do NOT include files that are NOT in `git status`. If a file is not in `git status`, it does not exist for this commit plan.

### Commit ordering rules (commit FIRST → LAST):

1. **Config / infra** — `.gitignore`, CI, build config, dependency changes
2. **Schema / DB migrations** — database changes that other code depends on
3. **Core logic / features** — the main code changes
4. **Tests** — test additions or modifications
5. **Docs** — documentation, implementation notes, audits
6. **Style / cleanup** — formatting, linting, dead code removal

> Within the same priority level, order by dependency: if commit B depends on commit A's files, A goes first.

## Step 5 — Present the commit plan

First state the total count: **"N commits:"**

Then present each commit in order. **Separate each commit with a horizontal rule (`---`).** Use **bold "Commit X of N"** headers so users can instantly see how many commits there are:

```
N commits:

---

## Commit 1 of N — `<type>: <one-line message>`

**Files:**
<list each file>

**Command:**
git add <file1> <file2> ... && git commit -m "<type>: <message>"

---

## Commit 2 of N — `<type>: <one-line message>`

...
```

### Commit message rules (Conventional Commits):
- Use lowercase after the type (e.g., `feat: add...` not `feat: Add...`)
- Use imperative mood ("add" not "added")
- No period at the end
- Keep under 72 characters
- Scope is optional but helpful: `feat(guest-list): add profile images`
- Use exactly ONE `-m` flag with a single line. No multi-line body, no bullet points. Example:
  `git add file.tsx && git commit -m "feat(auth): add session refresh on token expiry"`

## Common Types
- `feat:` — new feature
- `fix:` — bug fix
- `docs:` — documentation only
- `style:` — formatting, no code change
- `refactor:` — code restructuring
- `chore:` — maintenance tasks (gitignore, deps, config)
- `wip:` — work in progress (only when user explicitly asks)
- `db:` — database schema/migration changes

## Step 6 — Confirm and execute commits

After presenting the plan, ask:

> **Commit all N? Or edit the plan first?**

- If the user confirms (e.g., "yes", "ok", "commit", "commit and push") → execute all `git add ... && git commit` commands sequentially
- If the user says "and push" or similar → execute commits AND proceed to Step 7 automatically
- If the user requests changes → adjust the plan and re-present

## Step 7 — Push and summary table

After all commits succeed, ask:

> **Push to origin? (y/n)**

Skip this prompt if the user already said "and push" or similar in Step 6.

After committing (or after pushing if the user chose to push), show a **summary table**:

```
# If commit only:
✅ N commits

# If commit + push:
✅ N commits pushed — abc1234..def5678 master → master

| # | Hash    | Commit                                    | Files |
|---|---------|-------------------------------------------|-------|
| 1 | a47ae9e | docs: restructure star-of-the-show into v2 | 2     |
| 2 | 6eb855a | docs: add landing page design plans        | 5     |
```

### Summary table rules:
- **Hash**: short hash (7 chars), linked to the commit on GitHub/GitLab. Get the remote URL via `git remote get-url origin`, convert SSH format (`git@github.com:Org/repo.git`) to HTTPS (`https://github.com/Org/repo`), then link as `[a47ae9e](https://github.com/Org/repo/commit/a47ae9e)`
- **Commit**: the full commit message
- **Files**: number of files in that commit
- **Push range**: the `old..new` range from `git push` output (only shown in header if pushed)

## Step 8 — Restore original model

After the summary table, ask:

> **Done with /gd? Restore your previous model? (y/n)**

- If the user confirms (e.g., "y", "yes", "done") → read the saved model name and switch back:
```bash
PATH="$HOME/.local/share/mise/installs/node/24.13.1/bin:$PATH" node ~/.gemini/antigravity/skills/ag-model-switch/scripts/ag-model-switch.mjs "$(cat /tmp/.gd-original-model.txt)"
```
Then confirm: `✅ Restored model: <model name>`

- If the user declines (e.g., "n", "no", "stay") → keep Gemini 3.1 Pro (Low) active and confirm: `ℹ️ Staying on Gemini 3.1 Pro (Low)`

- Clean up the temp file after restore:
```bash
rm -f /tmp/.gd-original-model.txt
```
