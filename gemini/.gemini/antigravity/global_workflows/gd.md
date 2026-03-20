---
description: show git diff and suggest separate atomic commits in logical order
---

// turbo-all

**Path argument:** If a path is provided (e.g., `/gd docs/` or `/gd lib/core/transitions/`), scope ALL commands to that path only.

## Step 1 — Gather changes

1. Run `git status --short [PATH]` to see all changes
2. Run `git diff --stat [PATH]` to show changed files summary
3. Run `git diff [PATH]` to show actual changes to tracked files
4. **For any UNTRACKED files shown in `git status`**, briefly describe what they are — these are EQUALLY part of the commit plan as modified files

> [!IMPORTANT]
> **Verification gate — do this BEFORE moving to Step 2.**
> List EVERY file from `git status` output as a numbered checklist. Both modified (`M`) AND untracked (`??`) files. This is your master list. In Step 3, EVERY file on this list MUST appear in exactly one commit. If a file is missing from any commit, your plan is WRONG.

## Step 2 — Review conversation context

Before grouping changes, **review the conversation history** to understand:
- What tasks were performed and in what order
- Which files are logically related (part of the same feature/fix)
- What the intent behind each change was

## Step 3 — Group into atomic commits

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

## Step 4 — Present the commit plan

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

## Common Types
- `feat:` — new feature
- `fix:` — bug fix
- `docs:` — documentation only
- `style:` — formatting, no code change
- `refactor:` — code restructuring
- `chore:` — maintenance tasks (gitignore, deps, config)
- `wip:` — work in progress (only when user explicitly asks)
- `db:` — database schema/migration changes

## Step 5 — Confirm and execute commits

After presenting the plan, ask:

> **Commit all N? Or edit the plan first?**

- If the user confirms (e.g., "yes", "ok", "commit", "commit and push") → execute all `git add ... && git commit` commands sequentially
- If the user says "and push" or similar → execute commits AND proceed to Step 6 automatically
- If the user requests changes → adjust the plan and re-present

## Step 6 — Push and summary table

After all commits succeed, ask:

> **Push to origin? (y/n)**

Skip this prompt if the user already said "and push" or similar in Step 5.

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
