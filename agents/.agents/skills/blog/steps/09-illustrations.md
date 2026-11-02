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

### Phase 1b: Visual Concept Fit Scan

For every non-SKIP row, write a one-sentence concept brief:

| # | Argument Job | Best Format | Why This Format | Must Not Reuse |
|---|---|---|---|---|
| 1 | Show code crossing a trust boundary | Boundary map | The point is containment failure | Generic flow timeline |
| 2 | Show one poisoned update scaling outward | Distribution/fan-out path | The point is multiplication | Same boundary map |
| 3 | Show poisoned workflow feeding trusted publish | Split-lane exploit chain | The point is upstream/downstream inheritance | Same card+legend wrapper |

**Argument Job** must be a verb phrase: show, compare, prove, locate, sequence,
separate, compress, expose, or quantify. If you cannot name the job, the visual
is not ready to build.

**Must Not Reuse** must identify the nearest tempting lazy format and explicitly
ban it for that row. This prevents the agent from making every visual the same
dark card with boxes and arrows.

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

### 3a. Mandatory Per-Visual Design Research

Before building EACH approved visual, run targeted web research for that visual's
format and purpose. Do not rely on the earlier general landscape scan.

Minimum searches per visual:

1. `[visual format] diagram design best practices [current year]`
2. `[argument job] visual explanation best practices [current year]`
3. `[visual format] mobile responsive UI UX best practices [current year]`

Then write a compact design brief before coding:

| Visual # | Visual Grammar | Primary Read | Layout Rule | Spacing Rule | Mobile Rule |
|---|---|---|---|---|---|
| 1 | Boundary map | Outside code enters local trust | Boundary must dominate | Label outside boundary, callouts clear | Collapse to stacked risk zones |

If the visual grammar matches a previously approved visual in the same post, stop
and redesign the concept. Do not build clones.

### 3b. Check the Component Catalog

Review the existing components in `references/illustrations.md` → Component Catalog.
If an existing component fits, use it. Don't rebuild what exists.

| Existing Component | Reuse When |
|---|---|
| `AnimatedStatStrip` | 3+ related statistics |
| `JevonsChart` | Two diverging trend lines |
| `HeroGradientBar` | Editorial accent below title |

### 3c. Build New Components (if needed)

If no existing component fits:

1. Follow the **Component Template** in `references/illustrations.md`
2. Follow the **Requirements Checklist** (IntersectionObserver, prefers-reduced-motion, etc.)
3. Place in `src/components/blog/`
4. Use PascalCase filename, `.tsx` extension

### 3d. Multi-Visual Variety Gate

If building more than one visual in a post, create this table before implementation
is considered done:

| Visual # | Format | Container Shape | Main Marks | Color Role | Interaction | How It Differs |
|---|---|---|---|---|---|---|

Gate rules:

- No more than two visuals may share the same format.
- No more than two visuals may use the same outer composition.
- Do not use the same `eyebrow + framed SVG + legend row + caption` shell for
  every visual. A shared component wrapper is allowed only if the internal layout,
  rhythm, and visual grammar are clearly different.
- If three visuals look interchangeable at thumbnail size, this gate FAILS.

### 3e. Convert Post to MDX

If the post is currently `.md`, it must be converted to `.mdx`:

1. Rename: `YYYYMMDD-slug.md` → `YYYYMMDD-slug.mdx`
2. Add component imports after the frontmatter `---` block
3. Insert `<ComponentName client:visible />` at the appropriate locations
4. Verify the content collection glob includes `*.mdx` (check `content.config.ts`)

### 3f. Client Directive Selection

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
| Does every text element have enough internal padding inside its box? | |
| Are arrows, labels, dividers, and callouts separated from boxes and boundaries? | |
| Can the main visual be understood without reading the legend? | |
| Does this visual have a distinct grammar from the previous visual? | |

If ANY question is FAIL, fix it before proceeding. Do NOT ship a component that
fails visual coherence and then wait for the user to catch it.

### 4c. Browser QA Gate (MANDATORY)

Build success is not visual QA. For EACH component:

1. Open the actual rendered post in a browser.
2. Prefer `chrome-connector` for Chrome-backed inspection. Do not use Computer Use
   unless the Chrome connector fails or the user explicitly asks for desktop UI control.
3. Capture or inspect the component at:
   - Desktop article width
   - Mobile width
4. Check the spacing audit below.

Spacing audit table:

| Visual # | Desktop Screenshot Checked | Mobile Screenshot Checked | Text Padding | Boundary Clearance | Arrow Clearance | Legend Independence | Result |
|---|---|---|---|---|---|---|---|

Definitions:

- **Text Padding**: No text kisses a border. Top, bottom, left, and right padding
  must be visibly intentional.
- **Boundary Clearance**: Callouts, labels, arrows, and boxes do not touch or overlap
  container boundaries.
- **Arrow Clearance**: Arrowheads do not collide with text boxes. Lines align to the
  visual center of their target.
- **Legend Independence**: The main diagram communicates the argument before the
  legend is read.

If any cell is FAIL, patch and re-run this gate. Do not ask the user to catch it.

### 4d. Visual Diversity Audit (MANDATORY for multiple visuals)

If the post has 2+ visuals, produce this table after browser QA:

| Pair | Similarity Risk | Difference Visible at Thumbnail Size? | Fix Needed |
|---|---|---|---|
| 1 vs 2 | Same dark flow card? | YES/NO | NONE / action |
| 2 vs 3 | Same pipeline? | YES/NO | NONE / action |

If any pair fails thumbnail differentiation, redesign one of the pair before
presenting the final artifact.

### 4e. Report

```
Illustration implementation complete:
- Opportunities found: [N] (H/M/L breakdown)
- Opportunities approved by user: [N]
- Components created/reused: [N]
- Post converted to .mdx: [YES/NO]
- Dev server: [200 OK / errors]
- Visual coherence: [ALL PASS / list failures]
- Browser QA: [ALL PASS / list failures]
- Visual diversity audit: [ALL PASS / list failures / N/A]
- Components: [list with client directives]
```

---

## Completion Criteria

You have completed this step when:
- [ ] Visual Opportunity Scan table produced (ALL sections scanned)
- [ ] Visual Concept Fit Scan produced for every non-SKIP opportunity
- [ ] ALL non-SKIP opportunities presented to user as numbered options (not just HIGHs)
- [ ] User approved which visuals to build (or approved skipping all)
- [ ] Per-visual design research completed before building each approved visual
- [ ] Design brief produced for each approved visual
- [ ] Multi-Visual Variety Gate passed if building 2+ visuals
- [ ] ALL approved components built or reused from catalog
- [ ] Post converted to `.mdx` if needed (or stays `.md` if no visuals approved)
- [ ] All components use `client:visible` or `client:load` appropriately
- [ ] All components respect `prefers-reduced-motion`
- [ ] Visual coherence self-review passed for every component
- [ ] Browser QA Gate passed at desktop and mobile widths for every component
- [ ] Visual Diversity Audit passed if building 2+ visuals
- [ ] Dev server confirms clean build (200 OK, no errors)
- [ ] Implementation report produced (with opportunities-found vs opportunities-built counts)

**→ This is the final step. Present the finished artifact with all audit summaries.**
