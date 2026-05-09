---
name: doc
description: >
  auto-analyze project docs status, update completion states, and give a clear summary of where things stand
---

# doc

Converted from Antigravity global workflow `doc.md`. Follow these instructions when the user invokes /doc or asks for this workflow. Ignore Antigravity-only markers such as `// turbo-all` when running outside Antigravity.


// turbo-all

## Overview

This workflow scans the `docs/` directory, compares plan task checklists against actual code changes, updates statuses, and gives the user a clear summary of the project's documentation state.

## Step 1 — Find and read the docs structure

1. Locate the `docs/` directory in the current workspace
2. If no `docs/` directory exists, tell the user to run `/doc_init` first
3. List all files in `docs/` recursively: `find docs/ -type f -name "*.md" | sort`

## Step 2 — Read all phase docs

Read every file in `01_phases/`. For each phase, extract:
- Phase name and goal
- Feature list (the table with Plan and Done links)
- Which plan docs exist vs are linked but missing
- Which done docs exist vs are linked but missing

## Step 3 — Audit all plan docs

Read every file in `02_plans/` (skip README.md). For each plan, extract:
- **Status** field (🔍 / 📝 / ✅ / ✔️)
- **Tasks** checklist — count `[x]` (done) vs `[ ]` (pending) vs `[/]` (in progress)
- Whether the plan references files that actually exist in the codebase (spot-check key files mentioned in Design/Tasks sections)
- Whether a corresponding done doc exists in `04_done/`

### Auto-update rules

For each plan doc, check if the status needs updating:

| Condition | Action |
|---|---|
| All tasks `[x]` checked AND done doc exists | Set status to `✔️ Done` |
| All tasks `[x]` checked but NO done doc | Flag: "needs done doc" |
| Some tasks `[x]`, some `[ ]` | Set status to `✅ Approved` (work in progress) |
| No tasks checked, design written | Leave as `📝 Draft` |
| No design written | Leave as `🔍 Researching` |

If any task items can be verified as done by checking for file existence (e.g., "Create `src/types/database.ts`"), mark them as `[x]` automatically.

## Step 4 — Audit ADRs

Read every file in `03_adr/` (skip README.md). For each ADR, check:
- Is it referenced by at least one plan doc?
- Does it have a valid Status field?

## Step 5 — Audit done docs

Read every file in `04_done/` (skip README.md). For each done doc, check:
- Does it link back to its plan doc?
- Are the key files listed still present in the codebase?

## Step 6 — Apply updates

For any status changes or task checkmarks identified in Steps 3-5, apply the edits to the actual files. Show the user what was changed.

### Writing or editing plan docs

If you are writing a new plan doc OR editing an existing one (adding dependencies, updating design, changing tasks):

1. **You MUST use `/web`** to research best practices, official docs, and community patterns. Do NOT rely on training data alone.
2. **Include a `## Research` section** citing what was searched and found.
3. **Never hardcode package versions.** Use install commands (`flutter pub add X`, `npm install X`) — versions are resolved at install time.
4. Follow the plan template defined in `02_plans/README.md`.

## Step 6.5 — Sync the phase table

For each phase doc in `01_phases/`, update the features table to reflect current statuses. The table format is:

```markdown
| Plan | Status | Tasks | Tests | Done Doc |
|---|---|---|---|---|
| [001 Feature Name](link-to-plan) | ✔️ Done | 8/8 ✅ | ✅ 45 pass | [✅ Written](link) |
| [002 Feature Name](link-to-plan) | ✅ Approved | 11/12 | — | — |
| [003 Feature Name](link-to-plan) | 📝 Draft | 0/5 | — | — |
```

Rules:
- **Plan Status** column: copy the status from the plan doc's `**Status:**` field
- **Tasks** column: count `[x]` (done) and `[ ]` + `[/]` (pending/in-progress) from the plan doc's Tasks checklist. Show as `done/total`. Append ✅ if all tasks are done (e.g. `8/8 ✅`). If the plan has no tasks section, show `—`
- **Tests** column: **do NOT change this** — it is managed by `/test`. Preserve whatever value is already there.
- **Done Doc** column: if the file exists in `04_done/`, show `[✅ Written](link)`. If not, show `—`
- This table is the **single dashboard** — the user should be able to open just this file and see everything at a glance

## Step 7 — Present summary

Present a clear, concise summary to the user using this exact format.

**Links are required:** Every Feature name must link to its plan doc, and every Done Doc must link to its done doc, using absolute `file://` paths. This makes the summary directly actionable — the user can click to open any doc.

---

### 📊 Docs Status Report

**Phase: [Phase Name]** — [Goal summary]

| # | Feature | Plan Status | Tasks | Done Doc |
|---|---|---|---|---|
| 1 | [Feature Name](file:///absolute/path/to/02_plans/NNN-feature.md) | ✔️ Done | 7/7 ✅ | [✅ Written](file:///absolute/path/to/04_done/NNN-feature.md) |
| 2 | [Feature Name](file:///absolute/path/to/02_plans/NNN-feature.md) | 📝 Draft | 0/5 | ❌ Missing |
| 3 | Feature Name | ❌ No plan | — | — |

**ADRs:** N written, M referenced by plans
**Done docs:** N written, M needed

### 🚧 Action Items

1. ❌ [002-r2-storage](file:///absolute/path/to/02_plans/002-r2-storage.md) — plan written, 0/7 tasks done. **Next: start coding**
2. ⚠️ [001-d1-database](file:///absolute/path/to/02_plans/001-d1-database.md) — all tasks done but no done doc. **Write `04_done/001-d1-database.md`**
3. ❌ [003-recipe-request-api](file:///absolute/path/to/02_plans/003-recipe-request-api.md) — plan written, not started. **Next: start coding**

### 📖 How to Read These Docs

```
Start at → 01_phases/phase-1-mvp.md (shows all features in order)
Before coding → 02_plans/NNN-feature.md (research + design + tasks)
Need the "why"? → 03_adr/NNN-decision.md
After coding → 04_done/NNN-feature.md (what was built + gotchas)
```

---

> [!IMPORTANT]
> The summary should be genuinely helpful — flag REAL issues, not just list files. Tell the user what they should do next.
