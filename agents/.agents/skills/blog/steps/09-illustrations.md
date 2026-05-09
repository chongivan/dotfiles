# Step 9 — Illustrations & Visual Components

> **This step runs AFTER SEO (Step 8) and BEFORE presenting the final artifact.**
> The draft is complete, audited, linked, and SEO-optimized. Now decide if it
> needs interactive visual components.

> **Why this is a separate step:** Illustrations depend on the finished content.
> Claims change during auditing. Links move during Step 6-7. Adding visuals to
> an unstable draft wastes effort. This step runs last so it works from the final article.

---

## Before You Start

1. **Read** `references/illustrations.md` — Decision framework, component catalog,
   accessibility requirements, and implementation patterns
2. **Re-read the finished draft artifact** if your context is stale

Use `view_file` to load the reference file NOW. Do NOT proceed until you have read it.

---

## Phase 1: Visual Opportunity Scan

Scan the finished draft and identify every moment that could benefit from a visual
component. Use the Decision Framework from `references/illustrations.md`.

Produce this table:

| # | Section | Content Signal | Suggested Visual | Priority |
|---|---|---|---|---|
| 1 | "The Bill Comes Due" | 3 statistics: $122B, $14B, 2029 | Animated stat strip | HIGH |
| 2 | "The Jevons Trap" | Two opposing trends | Diverging line chart | HIGH |
| 3 | Title area | Editorial mood piece | Gradient accent bar | LOW |
| 4 | "Microsoft Blinks" | Process explanation | None — prose is clear enough | SKIP |

### Priority Rules

- **HIGH** = The visual makes the argument clearer or more memorable
- **MEDIUM** = Nice to have, adds editorial polish
- **LOW** = Decorative only, no information value
- **SKIP** = This section doesn't need a visual. Don't force it.

### The "Not Every Post" Gate

If the scan produces 0 HIGH-priority opportunities, SKIP this step entirely.
Write this in your response:

```
Visual scan: 0 HIGH-priority opportunities. Skipping illustrations step.
```

Not every post needs animated components. Pure prose posts are fine.

---

## Phase 2: Propose to User

> **⚠️ ANTI-FILTERING GATE — MANDATORY**
>
> You MUST present **every non-SKIP row** from the Visual Opportunity Table as a
> numbered, buildable option. Do NOT pre-filter to only HIGH-priority items.
> Do NOT omit MEDIUM or LOW options to reduce your workload.
> The user decides what to build. You present the full menu.

Present the Visual Opportunity Table to the user with ALL non-SKIP rows and ask:

> "I found [N] buildable opportunities ([X] HIGH, [Y] MEDIUM, [Z] LOW).
> Here's the full list with priorities. Which ones do you want me to build?"

**N must equal the total count of HIGH + MEDIUM + LOW rows.** If your table has
5 non-SKIP rows but you only present 3 to the user, you have violated this gate.

**Wait for user approval before building anything.** The user may:
- Approve all
- Approve some, skip others
- Reject all (post stays as `.md`)
- Request different visuals

Do NOT proceed to Phase 3 until you have explicit approval.

---

## Phase 3: Implementation

For each approved visual:

### 3a. Check the Component Catalog

Review the existing components in `references/illustrations.md` → Component Catalog.
If an existing component fits, use it. Don't rebuild what exists.

| Existing Component | Reuse When |
|---|---|
| `AnimatedStatStrip` | 3+ related statistics |
| `JevonsChart` | Two diverging trend lines |
| `HeroGradientBar` | Editorial accent below title |

### 3b. Build New Components (if needed)

If no existing component fits:

1. Follow the **Component Template** in `references/illustrations.md`
2. Follow the **Requirements Checklist** (IntersectionObserver, prefers-reduced-motion, etc.)
3. Place in `src/components/blog/`
4. Use PascalCase filename, `.tsx` extension

### 3c. Convert Post to MDX

If the post is currently `.md`, it must be converted to `.mdx`:

1. Rename: `YYYYMMDD-slug.md` → `YYYYMMDD-slug.mdx`
2. Add component imports after the frontmatter `---` block
3. Insert `<ComponentName client:visible />` at the appropriate locations
4. Verify the content collection glob includes `*.mdx` (check `content.config.ts`)

### 3d. Client Directive Selection

| Position | Directive | Why |
|---|---|---|
| Above the fold (hero area, first screenful) | `client:load` | Must be interactive immediately |
| Below the fold (everything else) | `client:visible` | Lazy hydration, better performance |

**Default to `client:visible`** unless the component is in the hero.

---

## Phase 4: Verification

After implementing all visuals:

### 4a. Build Check
1. **Start the dev server** (`npm run dev`)
2. **Hit the page URL** with `read_url_content` to verify it builds without errors
3. **Check the dev server output** for any build warnings or errors

### 4b. Visual Coherence Self-Review (MANDATORY)

For EACH component you built or reused, answer these questions:

| Question | Pass/Fail |
|---|---|
| Are all related visual elements in the SAME coordinate system? (e.g., dots on a line must share positioning context) | |
| Do animated numbers actually produce a visible animation? (counting from 0 to 2 is invisible) | |
| Does the data fit the component type? (e.g., don't use a stat counter for small numbers) | |
| Are text strings short enough to avoid wrapping at typical viewport widths? | |

If ANY question is FAIL, fix it before proceeding. Do NOT ship a component that
fails visual coherence and then wait for the user to catch it.

### 4c. Report

```
Illustration implementation complete:
- Opportunities found: [N] (H/M/L breakdown)
- Opportunities approved by user: [N]
- Components created/reused: [N]
- Post converted to .mdx: [YES/NO]
- Dev server: [200 OK / errors]
- Visual coherence: [ALL PASS / list failures]
- Components: [list with client directives]
```

---

## Completion Criteria

You have completed this step when:
- [ ] Visual Opportunity Scan table produced (ALL sections scanned)
- [ ] ALL non-SKIP opportunities presented to user as numbered options (not just HIGHs)
- [ ] User approved which visuals to build (or approved skipping all)
- [ ] ALL approved components built or reused from catalog
- [ ] Post converted to `.mdx` if needed (or stays `.md` if no visuals approved)
- [ ] All components use `client:visible` or `client:load` appropriately
- [ ] All components respect `prefers-reduced-motion`
- [ ] Visual coherence self-review passed for every component
- [ ] Dev server confirms clean build (200 OK, no errors)
- [ ] Implementation report produced (with opportunities-found vs opportunities-built counts)

**→ This is the final step. Present the finished artifact with all audit summaries.**
