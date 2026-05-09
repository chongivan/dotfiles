---
name: stitch
description: >
  guided workflow for creating UI designs with Google Stitch 2.0 — prepares DESIGN.md, crafts prompts, and walks user through the web UI
---

# stitch

Converted from Antigravity global workflow `stitch.md`. Follow these instructions when the user invokes /stitch or asks for this workflow. Ignore Antigravity-only markers such as `// turbo-all` when running outside Antigravity.


**Path argument:** If a screen name is provided (e.g., `/stitch hero` or `/stitch pricing`), skip the discovery interview and generate that specific screen's prompt directly.

## Step 1 — Scan the codebase for design context

Before asking the user anything, silently gather everything you can:

1. Search for existing design docs:
   - `DESIGN.md`, `design-system.*`, `brand.*`, `theme.*`, `style-guide.*`
   - `tailwind.config.*` or CSS custom properties / variables files
   - Any `docs/design/`, `docs/brand/`, `.stitch/` directories
2. Scan CSS/Tailwind for the **actual color palette** in use (hex codes, CSS variables, Tailwind theme extensions)
3. Scan for **typography** — font imports (Google Fonts links, `@font-face`), font-family declarations, heading sizes
4. Scan for **component patterns** — button styles, card styles, border-radius values, shadow values
5. Check `package.json` / project config for the **tech stack** (Astro, Next.js, Vite, React, etc.)
6. Check for any existing **logo files** (SVG, PNG) in `design/`, `public/`, `assets/` directories

> [!IMPORTANT]
> **Do NOT ask the user anything yet.** Collect all available design intelligence first. The user should feel like you already understand their project.

## Step 2 — Discovery interview

Present what you found as a brief summary, then ask **only the gaps**. Structure your questions as a numbered list. Typical questions (skip any you already answered from the codebase):

1. **Project type:** "What kind of site/app is this?" (landing page, dashboard, SaaS, e-commerce, event, portfolio)
2. **Vibe / aesthetic:** "What feeling should it give? Pick one or describe:"
   - Dark & premium (Linear, Vercel)
   - Light & clean (Stripe, Notion)
   - Bold & energetic (conference, startup)
   - Warm & friendly (community, education)
   - Custom: describe in your own words
3. **Brand colors:** "I found these colors in your codebase: `[list]`. Are these correct, or do you want different ones?"
4. **Typography:** "I found `[fonts]` in your project. Keep these or change?"
5. **Reference sites:** "Any websites whose design you admire? (I'll tell Stitch to extract from them)"
6. **Screens needed:** "What pages/screens do you need? List them (e.g., hero, pricing, speakers, schedule, register)"
7. **Must-haves:** "Any specific elements? (countdown timer, video embed, testimonial carousel, etc.)"
8. **Must-NOTs:** "Anything you explicitly don't want? (no gradients, no stock photos, no rounded corners, etc.)"

> Wait for user response before proceeding.

## Step 3 — Generate DESIGN.md

Based on codebase scan + user answers, generate a `DESIGN.md` file following the **official Stitch format** from [google-labs-code/stitch-skills](https://github.com/google-labs-code/stitch-skills):

```markdown
# Design System: [Project Title]

## 1. Visual Theme & Atmosphere
(Evocative description of mood, density, aesthetic philosophy.
Use adjectives like "Airy," "Dense," "Minimalist," "Utilitarian," "Electric," "Premium.")

## 2. Color Palette & Roles
(For each color:)
- **Descriptive Name** (hex code) — Functional role
  Example: **Deep Muted Teal-Navy** (#294056) — Primary backgrounds and dark sections
  Example: **Signal Cobalt** (#0066FF) — CTAs, links, interactive elements

## 3. Typography Rules
(Font families, weight usage for headers vs body, letter-spacing.
Use descriptive language: "Heavy, impactful headlines" not "font-weight: 800")

## 4. Component Stylings
* **Buttons:** Shape, color assignment, hover behavior
* **Cards/Containers:** Corner roundness description, background, shadow depth
* **Inputs/Forms:** Stroke style, background, focus states
* **Navigation:** Layout, active state treatment

## 5. Layout Principles
(Whitespace strategy, margins, grid alignment, responsive approach.
Describe as "Generous breathing room" not "padding: 80px")
```

> [!IMPORTANT]
> **Key rules from the official spec:**
> - Use **descriptive design language**, not technical jargon ("Pill-shaped" not "rounded-full")
> - Include **exact hex codes** alongside descriptive names
> - Explain the **"why"** behind decisions, not just "what"
> - Name colors by **purpose**, not just appearance ("Primary CTA Blue" not just "Blue")

Save the file to the project root or `.stitch/DESIGN.md`.

**Ask user:** "Here's your DESIGN.md. Review it — any changes before we start generating?"

> Wait for user approval or edits.

## Step 4 — Craft Stitch prompts for each screen

For each screen the user requested, generate an **optimized Stitch prompt** using the PTCF framework:

**Structure each prompt as:**
```
[PERSONA] You are designing for [target audience].
[TASK] Create a [screen type] for [project name].
[CONTEXT] [paste the DESIGN.md content or key excerpts].
The site is a [description]. The feeling should be [vibe from Step 2].
[FORMAT] Web, desktop-first, 1440px wide.

Specific requirements:
- [must-have elements from Step 2]
- [layout preferences]
- [negative constraints — what NOT to include]
```

**Per-screen optimizations:**
- **Hero/Landing:** Include headline text, CTA label, and sub-text in the prompt — don't let Stitch invent lorem ipsum
- **Pricing:** Specify exact tier names, prices, and feature lists
- **Speakers/Team:** Describe grid layout, card contents, and hover effects
- **Schedule:** Specify format (timeline, table, accordion) and real content if available

Present all prompts to the user in a numbered list.

## Step 5 — Walk user through Stitch web UI

Give the user step-by-step browser instructions:

### First-time setup
1. Open **[stitch.withgoogle.com](https://stitch.withgoogle.com)**
2. Sign in with Google
3. Click **"New Project"** → name it `[project name from Step 2]`
4. Select **Web** tab in the bottom toolbar
5. Select the model:
   - **Standard** (Gemini Flash) — faster, good for iteration
   - **Experimental** (Gemini Pro) — slower but higher quality, recommended for first generation
6. **Optional:** If you have a reference URL, paste it first — Stitch will extract its design system

### For each screen
7. Copy **Prompt 1** (from Step 4) and paste into Stitch
8. Wait for generation (~30s Standard, ~2-5 min Experimental)
9. **Refine** — click on individual elements to edit, or type refinement instructions:
   - One change per prompt for reliability
   - Select the element first, then describe the change
10. When satisfied, move to the next screen

### After all screens
11. Select all screens → click **"Stitch"** → create interactive prototype
12. Click **"Play"** to preview the clickable flow
13. **Export:**
    - **Figma** → for design polish (preserves layers + auto-layout + tokens)
    - **HTML/CSS zip** → for hand-off to developers
    - **React + Tailwind** → for direct code integration

> [!TIP]
> **Voice mode trick:** Click the microphone icon to use voice. Say things like "Make the hero section taller" or "Try a different color for the CTA button." Faster than typing for quick refinements.

## Step 6 — Post-generation integration

After the user has exported from Stitch, help them integrate:

1. **If they exported HTML/CSS:**
   - Ask where the zip was downloaded
   - Extract and review the code
   - Convert to project's framework (Astro components, React components, etc.)
   - Apply `DESIGN.md` tokens to ensure consistency

2. **If they have David's CLI (`stitch-mcp`) configured:**
   ```
   stitch-mcp serve    # Preview screens locally
   stitch-mcp site     # Build Astro site from screens
   ```

3. **If they want code extracted via MCP:**
   - Use `extract_design_context` to pull design DNA
   - Use `get_screen_code` to get HTML for specific screens
   - Convert to production components

4. **Update `DESIGN.md`** if the user made changes in Stitch that deviate from the original plan

## Quick reference — What AI can do vs. what the user must do

| Task | AI (you) | User (in Stitch web UI) |
|---|---|---|
| Scan codebase for design context | ✅ | |
| Generate DESIGN.md | ✅ | |
| Craft optimized prompts | ✅ | |
| Create screens in Stitch | | ✅ (paste prompts) |
| Refine screens visually | | ✅ (click + edit) |
| Use voice mode | | ✅ (speak) |
| Create interactive prototype | | ✅ (stitch screens) |
| Export from Stitch | | ✅ (Figma/HTML/React) |
| Convert exports to framework code | ✅ | |
| Extract design context via MCP/CLI | ✅ | |
| Build site from Stitch screens | ✅ (via CLI) | |
