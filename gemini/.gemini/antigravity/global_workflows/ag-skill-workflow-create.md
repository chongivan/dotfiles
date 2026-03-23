---
description: scaffold a new skill or workflow from a plain-language description — auto-classifies, optionally self-improves via web research, explains its reasoning
---

## Overview

When the user invokes `/ag-skill-workflow-create`, guide them through creating either a new **skill** (in `~/.gemini/antigravity/skills/`) or a new **workflow** (in `~/.gemini/antigravity/global_workflows/`). The workflow auto-classifies which type to create, explains why, and optionally enriches the output with web research.

---

## Phase 0 — Self-Update (recursive)

<!-- Last verified: 2026-03-22 -->

Before scaffolding, offer to check for the latest format standards **and** the latest self-improvement patterns.

Ask the user:
> **Run self-update?** I can search the web for the latest SKILL.md spec, Antigravity format changes, and self-improvement patterns before scaffolding. Takes a few extra seconds. **(y/n)**

If the user says **no**, skip to Step 1. If **yes**, proceed:

1. Run these web searches (limit to 3 for speed):
   - `"SKILL.md format specification agentskills.io [CURRENT_YEAR]"`
   - `"Antigravity workflow format limits frontmatter [CURRENT_YEAR]"`
   - `"self-improving AI workflow self-update best practices [CURRENT_YEAR]"` ← **meta-search: improves how we self-improve**

2. Compare findings against this workflow:
   - If SKILL.md frontmatter fields have changed → update the Skill template in Step 5
   - If Antigravity workflow character limits have changed → update the noted limit
   - If new required fields are discovered → add them to the template
   - If better self-update patterns are found → update **this Phase 0 section** and the **Phase 0 templates** in Step 5
   - **Scope guardrail**: Only update templates, format specs, and the self-update sections. **Never modify the workflow's core steps (1-6), classification logic, or rules.**

3. Report to user:
   ```
   🔄 Self-Update: [X specs checked, Y templates updated]
   Meta-update: [self-improvement pattern checked — updated/unchanged]
   Last verified: [DATE]
   ```

4. If web search returns nothing useful, report `🔄 Self-Update: specs checked, no changes found` and proceed normally. **Never block scaffolding because the self-update found nothing.**

---

## Step 1 — Gather Context

Ask the user (if not already provided):

> **What should this skill/workflow do?**
> Describe the purpose, when you'd use it, and any specific behavior you want.

Parse the user's description to extract:
- **Purpose**: What does it accomplish?
- **Trigger**: When/how would it be invoked?
- **Complexity**: Single-file checklist vs multi-file domain expertise?
- **Auto-activation**: Should the AI use it automatically, or only when explicitly called?

---

## Step 2 — Classify: Skill or Workflow?

Apply the following decision matrix:

| Signal | → Skill | → Workflow |
|---|---|---|
| Multi-file (scripts, examples, assets) | ✅ | — |
| Should auto-activate when AI detects relevance | ✅ | — |
| Teaches domain expertise / encapsulates knowledge | ✅ | — |
| Reusable across many different tasks | ✅ | — |
| Single-file step-by-step checklist | — | ✅ |
| Only invoked explicitly via `/slash-command` | — | ✅ |
| Linear procedure with clear start → end | — | ✅ |
| Needs `// turbo` or `// turbo-all` auto-run | — | ✅ |

**Scoring**: Count signals for each side. Majority wins. If tied, default to **workflow** (simpler, easier to promote to a skill later).

### Present the Decision

Tell the user which type you're creating and **why**, with a brief rationale. Example:

```
📋 I'll create this as a **workflow** because:
- It's a single-file step-by-step process
- You'd only use it when explicitly called (/deploy-check)
- No supporting scripts or reference files needed

If it grows more complex later, we can promote it to a skill with a SKILL.md + supporting dirs.
```

Ask: **"Sound good, or do you want to override this to [skill/workflow]?"**

Wait for confirmation before proceeding.

### Name the Child

After the type is confirmed, suggest **5 name options** based on the purpose:

- For **workflows**: short, lowercase, hyphenated slash-command names (e.g., `deploy-check`, `db-migrate`, `test-api`)
- For **skills**: kebab-case directory names (e.g., `api-testing`, `cloudflare-deploy`, `react-components`)

Present them as a numbered list:

```
📝 Pick a name (or type your own):
1. deploy-check
2. deploy-verify
3. pre-deploy
4. deploy-audit
5. deployment-qa
```

Wait for the user to pick a number or provide a custom name.

---

## Step 3 — Ask About Self-Improvement

Ask the user:

> **Should this [skill/workflow] be self-improving?**
>
> Self-improving means it will run a deep web search **every time it's invoked** to find the latest best practices, methods, and tools related to its purpose — before executing its main steps.
>
> Like `/ag-clean`, it will:
> 1. Search the web for current best practices related to **[PURPOSE]**
> 2. Compare findings against its own instructions
> 3. Update itself if new/better methods are found
> 4. Report what changed (if anything)
> 5. Then proceed with the main workflow
>
> This costs a few extra seconds per invocation but ensures the [skill/workflow] never goes stale.
>
> **Enable self-improvement? (y/n)**

---

## Step 4 — Web Research Phase (if self-improving OR always, for initial creation)

Regardless of whether the user chose self-improvement, **always** run a web research phase during initial creation to ensure the generated content reflects the latest best practices.

Run **at least 3 web searches** tailored to the skill/workflow's purpose:

1. `"[PURPOSE KEYWORDS] best practices [CURRENT_YEAR]"`
2. `"[PURPOSE KEYWORDS] common mistakes pitfalls [CURRENT_YEAR]"`
3. `"[PURPOSE KEYWORDS] tools methods techniques [CURRENT_YEAR]"`

If it's a coding-related skill/workflow, add:
4. `"[PURPOSE KEYWORDS] AI agent automation [CURRENT_YEAR]"`

Synthesize findings into actionable instructions that will be embedded into the generated file.

---

## Step 5 — Generate the File

### If creating a **Workflow** (`global_workflows/<name>.md`):

Use this template structure:

```markdown
---
description: <one-line description of what this workflow does>
---

<!-- IF SELF-IMPROVING: include this section -->
## Phase 0 — Self-Update (recursive)

<!-- Last verified: [DATE_CREATED] -->

Ask the user:
> **Run self-update?** I can search the web for the latest [TOPIC] methods and self-improvement patterns before proceeding. **(y/n)**

If **no**, skip to Step 1. If **yes**:

1. Run these web searches (limit to 3 for speed):
   - `"[TOPIC] best practices [CURRENT_YEAR]"`
   - `"[TOPIC] latest tools methods [CURRENT_YEAR]"`
   - `"self-improving AI workflow self-update best practices [CURRENT_YEAR]"` ← meta-search

2. Compare findings against the instructions below:
   - If a new method is discovered → update the relevant content section
   - If an existing method has changed → update it
   - If a better self-update pattern is found → update **this Phase 0 section itself**
   - **Scope guardrail**: Update content sections and this self-update section. **Never modify the workflow's core steps, flow, or logic.**
   - Report: `🔄 Self-Update: [X methods checked, Y updated] | Meta: [self-update pattern checked] | Last verified: [DATE]`

3. If web search returns nothing useful, report `🔄 Self-Update: checked, no changes found` and proceed.
<!-- END SELF-IMPROVING SECTION -->

## Step 1 — [First action]

[Instructions...]

## Step 2 — [Next action]

[Instructions...]
```

**Workflow rules:**
- Keep under 12,000 characters (Antigravity limit)
- Use `// turbo-all` at the top if all steps should auto-run
- Use `// turbo` before individual steps that are safe to auto-run
- Include clear step numbering
- Add safety rules if the workflow modifies files

### If creating a **Skill** (`skills/<name>/SKILL.md`):

Use this template structure:

```markdown
---
name: <kebab-case-name>
description: <what this skill does and WHEN to use it — this is the trigger condition>
---

# <Skill Display Name>

> <One-line summary of purpose>

<!-- IF SELF-IMPROVING: include this section -->
## ⚡ Self-Update (recursive, runs at activation)

<!-- Last verified: [DATE_CREATED] -->

Ask the user:
> **Run self-update?** I can search the web for the latest [TOPIC] methods and self-improvement patterns before proceeding. **(y/n)**

If **no**, skip to main instructions. If **yes**:

1. Search: `"[TOPIC] best practices [CURRENT_YEAR]"` (limit to 3 searches for speed)
2. Search: `"[TOPIC] latest tools methods [CURRENT_YEAR]"`
3. Search: `"self-improving AI workflow self-update best practices [CURRENT_YEAR]"` ← meta-search
4. Compare with instructions below and note any updates
   - If a better self-update pattern is found → update **this self-update section itself**
   - **Scope guardrail**: Update content sections and this self-update section. **Never modify the skill's core structure or flow.**
5. Report: `🔄 Self-Update: [X methods checked, Y updated] | Meta: [self-update pattern checked] | Last verified: [DATE]`
6. If nothing found, report `🔄 Self-Update: checked, no changes found` and proceed.
<!-- END SELF-IMPROVING SECTION -->

## When to Use

- [Trigger condition 1]
- [Trigger condition 2]

## Instructions

### Step 1 — [Action]

[Detailed instructions...]

### Step 2 — [Action]

[Detailed instructions...]

## Rules

1. [Safety rule]
2. [Constraint]
```

**Skill rules:**
- `name` in frontmatter: lowercase, hyphens only, max 64 chars
- `description` in frontmatter: max 1024 chars, must include trigger phrases
- Keep SKILL.md under 5,000 words for optimal context loading
- Create supporting dirs only if needed: `scripts/`, `examples/`, `resources/`

---

## Step 6 — Write and Confirm

1. **Write the file** to the appropriate location:
   - Workflow: `~/.gemini/antigravity/global_workflows/<name>.md`
   - Skill: `~/.gemini/antigravity/skills/<name>/SKILL.md`

2. **Show the user** what was created:

   ```
   ✅ Created [SKILL/WORKFLOW]: /path/to/file

   Type: [Workflow / Skill]
   Why: [Brief rationale from Step 2]
   Self-improving: [Yes — searches web on each invocation / No — static]
   Invoke with: /[name]

   Web research incorporated:
   - [Key finding 1 from Step 4]
   - [Key finding 2 from Step 4]
   ```

3. **Ask**: "Want to review the file, or shall I make any tweaks?"

4. **Suggest**: "Run `/dotfiles-stow-check` to verify the new file is properly symlinked in your dotfiles repo."

---

## Rules

1. **Always classify first, explain why** — never silently pick skill vs workflow
2. **Always do web research** during initial creation — even if self-improvement is off
3. **Always ask before writing** — confirm the type and self-improvement decision
4. **Never overwrite existing files** without explicit permission
5. **Keep workflows under 12,000 chars** and **keep SKILL.md under 5,000 words**
6. **Use the user's existing patterns** — match the style of their other workflows/skills
