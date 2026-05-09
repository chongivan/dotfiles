---
name: doc-init
description: >
  scaffold a docs directory for a new project with phases, plans, ADRs, and done templates
---

# doc-init

Converted from Antigravity global workflow `doc_init.md`. Follow these instructions when the user invokes /doc-init or asks for this workflow. Ignore Antigravity-only markers such as `// turbo-all` when running outside Antigravity.


// turbo-all

## Overview

This workflow creates a full `docs/` directory structure for a new project. It sets up the 4-folder documentation pipeline used across all projects, with READMEs, templates, and a ROADMAP skeleton.

## Step 1 — Detect project context

1. Check the current workspace root directory
2. Confirm a `docs/` directory does NOT already exist (if it does, ask the user before overwriting)
3. Identify the project name from `package.json`, `pubspec.yaml`, `Cargo.toml`, or the directory name — this is used in the ROADMAP header

## Step 2 — Create directory structure

Create the following directories:

```
docs/
├── 01_phases/
├── 02_plans/
├── 03_adr/
├── 04_done/
├── README.md
└── ROADMAP.md
```

## Step 3 — Write docs/README.md

This is the entry point. It should explain how to read the docs:

```markdown
# [Project Name] — Documentation

## How to Read These Docs

This project uses a 4-folder documentation pipeline:

```
01_phases/ → 02_plans/ → (code) → 04_done/
                ↕
            03_adr/
```

### Reading Order

1. **`01_phases/`** — Start here. Each phase lists features in order with links to their plan + done docs. Read this to see: what are we building, in what order, and what's done?

2. **`02_plans/`** — Read before coding a feature. Each plan covers research, design decisions, and a task checklist. Status field shows progress:
   - 🔍 Researching
   - 📝 Draft
   - ✅ Approved
   - ✔️ Done

3. **`03_adr/`** — Architecture Decision Records. Read when you need the *why* behind a choice (e.g., "Why this framework?" or "Why this auth strategy?").

4. **`04_done/`** — Read after a feature is built. Documents what was actually implemented, key files, gotchas, and what it unlocks next.

### Feature Lifecycle

```
Phase doc says "build X"
  → Write a plan (02_plans/NNN-feature.md)
  → Research best practices (/web)
  → Code it
  → Check off tasks in the plan
  → Write a done doc (04_done/NNN-feature.md)
  → Update plan status to ✔️ Done
```

### Numbering

All docs are numbered sequentially: `001-feature-name.md`, `002-next-feature.md`, etc. The same number links a plan to its done doc and (optionally) to an ADR.

### Cross-linking

Every doc should link to its related docs:
- Plans link to their phase, ADR, and done doc
- Done docs link back to their plan
- Phases link to all plans and done docs for that phase

## See Also

- [ROADMAP.md](ROADMAP.md) — high-level product roadmap and PRD summary
```

## Step 4 — Write 02_plans/README.md

```markdown
# Plans

Pre-coding research and specs. Write one of these **before** coding a feature.

## Rules

1. **Web search is MANDATORY.** Before writing any plan, use `/web` to research best practices, official docs, and community patterns. Do NOT rely on training data alone — always verify with current sources.
2. **Include sources.** Every plan must cite what was searched and what was found in the `## Research` section.

## Template

Copy this to create a new plan:

# Plan: [Feature Name]

**Status:** 🔍 Researching | 📝 Draft | ✅ Approved | ✔️ Done\
**Phase:** [Phase N — Name](../01_phases/phase-N-name.md)\
**ADR:** [03_adr/NNN-decision.md](../03_adr/NNN-decision.md) *(if applicable)*\
**Done doc:** [04_done/NNN-feature.md](../04_done/NNN-feature.md)

## Problem
What we need and why.

## Research
Best practices found, links to official docs, /web search results.

## Decision
What we're doing and WHY.

## Design
Schema, API contract, data flow, edge cases.

## Tasks
- [ ] Task 1
- [ ] Task 2

> [!NOTE]
> **Formatting rule:** Each metadata field (Status, Phase, ADR, etc.) must render on its **own line** in preview. End every line except the last with a trailing `\` to force a Markdown line break.
```

## Step 5 — Write 03_adr/README.md

```markdown
# Architecture Decision Records

Documents that capture the **why** behind significant technical choices.

## When to Write an ADR

Write an ADR when a decision:
- Affects overall architecture or system design
- Has long-term impact that's hard to reverse
- Involves trade-offs between competing options
- Is likely to be questioned later by you or another developer/AI

Do NOT write ADRs for trivial choices (variable naming, minor library patches).

## Template

# ADR NNN: [Decision Title]

**Status:** Proposed | Accepted | Superseded by [ADR NNN]\
**Date:** YYYY-MM-DD\
**Phase:** [Phase N — Name](../01_phases/phase-N-name.md)

## Context
What is the situation that requires a decision?

## Options Considered
| Option | Pros | Cons |
|---|---|---|
| Option A | ... | ... |
| Option B | ... | ... |

## Decision
What we chose and **why**.

## Consequences
What this means going forward — trade-offs accepted, things to watch for.
```

## Step 6 — Write 04_done/README.md

```markdown
# Done

Post-coding documentation. Write one of these **after** completing a feature.

## Template

# Done: [Feature Name]

**Date:** YYYY-MM-DD\
**Phase:** [Phase N — Name](../01_phases/phase-N-name.md)\
**Plan doc:** [02_plans/NNN-feature.md](../02_plans/NNN-feature.md)\
**ADR:** [03_adr/NNN-decision.md](../03_adr/NNN-decision.md) *(if applicable)*

## What Was Built
Summary of what got implemented.

## Key Files
- `src/path/to/file.ts`

## How It Works
Brief explanation of the implementation.

## Gotchas
Things future AI should know — quirks, workarounds, limitations.

## What This Enables
Next features this unlocks.

> [!NOTE]
> **Formatting rule:** Each metadata field must render on its **own line** in preview. End every line except the last with a trailing `\` to force a Markdown line break.
```

## Step 7 — Write 01_phases/ skeleton

Create a starter phase file `01_phases/phase-1-mvp.md`:

```markdown
# Phase 1 — MVP

## Goal

[Describe the minimum viable product goal here]

## Features (in order)

| # | Feature | Plan | Done |
|---|---|---|---|
| 1 | [Feature] | [001-feature](../02_plans/001-feature.md) | [04_done/001](../04_done/001-feature.md) |

## Success Criteria

- [ ] [Define what "done" means for this phase]
```

## Step 8 — Write ROADMAP.md skeleton

Create `docs/ROADMAP.md` with a high-level product overview and phase list:

```markdown
# [Project Name] — Roadmap

## Overview

[One paragraph describing what this project does and who it's for]

## Phases

| Phase | Name | Status |
|---|---|---|
| 1 | MVP | 🏗️ In Progress |
| 2 | Polish | ⏳ Planned |

## Phase Details

See [01_phases/](01_phases/) for detailed phase docs.
```

## Step 9 — Confirm

After creating all files, list the full `docs/` tree with `find docs/ -type f | sort` and show the output to the user. Confirm all files were created successfully.
