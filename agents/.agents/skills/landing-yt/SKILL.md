---
name: landing-yt
description: >
  Build a stunning landing page using the 6-tip design system — typography, star focal element, visual rhyming, depth, opacity hierarchy, and design variation exploration
---

# landing-yt

Converted from Antigravity global workflow `landing_yt.md`. Follow these instructions when the user invokes /landing-yt or asks for this workflow. Ignore Antigravity-only markers such as `// turbo-all` when running outside Antigravity.


## Overview

Build a premium landing page from a user brief using 6 design principles. Every design decision is implemented as CSS custom property tokens, enabling rapid iteration and variation generation.

**Input required:** A user brief describing the brand, product, and target audience.

> [!CAUTION]
> **MANDATORY: Execute EVERY step in order. Do NOT skip, shortcut, or combine steps.**
> Each step has sub-steps (e.g. search_web, Fontjoy, Google Fonts API). You MUST execute ALL sub-steps.
> If a sub-step says "Use Fontjoy" you USE Fontjoy. If it says "Use search_web" you USE search_web.
> Skipping a sub-step because you think you already know the answer is NOT acceptable.
> If a step fails (e.g. API is down), document the failure and tell the user, do NOT silently skip it.

---

## Step 1 — Gather the Brief

Ask the user for:
1. **Brand name** and one-line description
2. **Brand keywords** (3–5 words describing the vibe: e.g. "modern, warm, technical, playful")
3. **Target audience**
4. **Primary CTA** (what action should visitors take?)
5. **Any existing brand assets** (logo, colors, fonts — if none, we create from scratch)

If the user provides a URL or description instead, extract these from context.

---

## Step 2 — Typography (Tip 1)

Select fonts using runtime tools, not training data alone.

> [!IMPORTANT]
> You MUST complete ALL sub-steps below **in numbered order**. Do not skip any of them.
> Each sub-step builds on the previous — research informs the API check, which informs Fontjoy input.

### Banned Fonts (NEVER use these)

Inter, Roboto, Roboto Flex, Roboto Serif, Open Sans, Lato, Arial, system fonts, Space Grotesk.
These are generic "AI slop" defaults. Using any of them is an automatic failure.

### Recommended Fonts (starting points, not limits)

| Category | Fonts |
|---|---|
| Editorial | Playfair Display, Crimson Pro, Newsreader, Instrument Serif |
| Heritage / warm | Fraunces, Lora, Young Serif, Cormorant Garamond |
| Distinctive sans | Bricolage Grotesque, Outfit, Sora, DM Sans |
| Technical | IBM Plex family, Source Sans 3 |
| Code aesthetic | JetBrains Mono, Fira Code |

### Pairing Principles

- **High contrast = interesting.** Serif headline + geometric sans body. Display + monospace.
- **Weight extremes:** Use 100/200 vs 800/900, not 400 vs 600.
- **Size jumps:** 2-3x between headline and body, not 1.5x.
- **One distinctive font, used decisively.** Don't dilute with too many typefaces.

### Font Selection Workflow (ALL steps mandatory)

1. **Google Fonts API key setup:**
   - Check `~/.gemini/antigravity/.env` for `GOOGLE_FONTS_API_KEY`.
   - If found, use it for step 3 below.
   - If NOT found, ask the user: *"I need a Google Fonts API key for trending font data. Do you have one?"*
     - If yes → ask them to paste it.
     - If no → tell them: Go to [Google Cloud Console](https://console.cloud.google.com) → Create project → Enable **Web Fonts Developer API** → Credentials → Create API Key → Set **API restrictions** to "Web Fonts Developer API" only → Copy key.
   - Then ask: *"Want me to store this in `~/.gemini/antigravity/.env` so it's available for future workflows?"*
     - If yes → write `GOOGLE_FONTS_API_KEY=<key>` to `~/.gemini/antigravity/.env` (create file if needed, append if exists).
     - If no → use the key for this session only.
   - **Note:** The `.env` file is machine-local. If you develop on multiple machines (e.g. Mac + VPS), you'll need to set it up on each one separately. Never sync or commit this file.
2. **Use `search_web`** to find current font pairings for the brand keywords:
   - `"best Google Fonts for [keyword1] [keyword2] landing page [year]"`
   - `"trending [keyword] font pairings [year]"`
3. **Cross-reference with Google Fonts API** — `https://www.googleapis.com/webfonts/v1/webfonts?sort=trending&key=GOOGLE_FONTS_API_KEY` (using the key from step 1). If no key is available, skip this step and document it.
4. **Use Fontjoy** for AI-generated pairings. Fontjoy has no usable programmatic API — ask the USER to do this manually.
   - Give the user the direct link: **https://fontjoy.com**
   - Tell them which headline font(s) to lock (from step 2 research)
   - Provide clear numbered steps:
     1. Open https://fontjoy.com
     2. Click the top font name (headline) and type `[Font Name]`, select it
     3. Click the 🔒 lock icon next to the headline font
     4. Set the contrast slider to **high**
     5. Click **Generate** 3+ times
     6. Note each body font (bottom field) suggestion
     7. Report back the results (or screenshot)
   - If testing multiple headline candidates, list each one as a separate round
   - Do NOT use `browser_subagent` — Fontjoy's UI is unreliable for automation
   - Do NOT skip this step. Do NOT pretend the user did it.
5. Present **3+ font pairing options** to the user with rationale. **Build a static HTML page** with all options rendered in real Google Fonts so the user can compare live text, not just descriptions.

### Implementation

- Load via `<link>` with `preconnect` + `crossorigin` + `display=swap`
- Use Google Fonts API v2 with variable font ranges: `wght@300..700`
- Never use `@import`
- Set up typography design tokens in `:root`:

```css
:root {
  --font-headline: '[Selected Heading Font]', [fallback], [generic];
  --font-body: '[Selected Body Font]', [fallback], [generic];
  --text-hero: clamp(2.5rem, 5vw + 1rem, 4.5rem);
  --text-xl: clamp(1.75rem, 3vw, 2.5rem);
  --text-lg: clamp(1.25rem, 2vw, 1.563rem);
  --text-base: clamp(1rem, 1.2vw, 1.125rem);
  --text-sm: clamp(0.875rem, 1vw, 1rem);
  --line-height-tight: 1.1;
  --line-height-base: 1.6;
  --line-height-relaxed: 1.8;
}
```

### Accessibility Rules (non-negotiable)
- Minimum 16px body text
- Line height 1.5–1.7× for body
- Line length 70–80 characters via `max-width`
- Generic fallback always in font stack

---

## Step 3 — Star of the Show (Tip 2)

Create ONE dominant visual element above the fold that connects to the brand story.

### Decision Process

1. Ask: "What if the star visually reflected what this product actually does?"
2. Choose method based on brand type:

| Brand type | Star method | Technique |
|-----------|------------|-----------|
| SaaS / tech / modern | **CSS gradient** | Mesh gradients, conic gradients, animated blurs |
| Friendly / approachable | **`generate_image` + CSS** | AI illustration wrapped in CSS effects |
| Product-led | **Screenshot + CSS** | Real product UI with gradient overlay + depth |
| Premium / innovative | **SVG + animation** | Custom SVG with scroll-driven CSS animation |

3. Generate **3 star variations** (minimum)
4. Evaluate each against:
   - Does it reflect the brand story? (not just decorative)
   - Does it command attention in 2 seconds?
   - Can motifs from it be echoed elsewhere? (feeds Tip 3)

---

## Step 4 — Visual Rhyming (Tip 3)

Echo shapes, colors, and motifs from the star across all page elements.

### Setup

Define motif tokens from the star's shape language:

```css
:root {
  --motif-radius-sm: [from star shape, e.g. 4px or 50%];
  --motif-radius-lg: [e.g. 16px or 50%];
  --motif-angle: [dominant angle, e.g. 45deg];
  --motif-color-accent: [star's signature color];
  --motif-color-accent-muted: [same hue, lower saturation];
}
```

### Application Checklist

Apply motif tokens to: buttons, cards, icons, section dividers, backgrounds, hover states, dropdown icons, badges, link arrows, and loading animations.

### Rule
- 3–5 echoes per motif quality — more feels forced
- Rhyming ≠ copying — adapt the *quality* (shape, angle, color), don't paste the element

---

## Step 5 — Depth (Tip 4)

Add tactile, real-world feel. All CSS/SVG — fully in our control.

### 5a — SVG Grain Texture

Add procedural noise overlay using inline SVG `<feTurbulence>`:

```html
<svg style="position:absolute;width:0;height:0">
  <filter id="grain">
    <feTurbulence type="fractalNoise" baseFrequency="0.65" numOctaves="3" stitchTiles="stitch"/>
    <feColorMatrix type="saturate" values="0"/>
    <feComponentTransfer>
      <feFuncA type="linear" slope="0.12"/>
    </feComponentTransfer>
  </filter>
</svg>
```

Apply via `::after` pseudo-element with `filter: url(#grain)`, `mix-blend-mode: overlay`, `pointer-events: none`.

### 5b — Glassmorphism Cards (when appropriate)

```css
:root {
  --glass-bg: rgba(255, 255, 255, 0.08);
  --glass-border: 1px solid rgba(255, 255, 255, 0.15);
  --glass-blur: blur(16px);
}
```

Only use on colorful/gradient backgrounds. Never animate `backdrop-filter` directly — animate opacity instead.

### 5c — Layered Box-Shadow Elevation

```css
:root {
  --shadow-sm: 0 1px 3px rgba(0,0,0,0.08), 0 2px 6px rgba(0,0,0,0.06);
  --shadow-md: 0 2px 4px rgba(0,0,0,0.06), 0 4px 12px rgba(0,0,0,0.08);
  --shadow-lg: 0 4px 8px rgba(0,0,0,0.06), 0 8px 24px rgba(0,0,0,0.1);
  --shadow-xl: 0 8px 16px rgba(0,0,0,0.08), 0 16px 48px rgba(0,0,0,0.12);
}
```

Consistent light source (top-center). Star gets `--shadow-lg` or higher.

### 5d — Subtle Parallax (optional)

Only if the star has multiple layers. Use `perspective` + `translateZ()`. For scroll-driven: `animation-timeline: scroll()`.

Always respect `prefers-reduced-motion`.

---

## Step 6 — Opacity Hierarchy (Tip 5)

Guide the eye using text emphasis levels, not just font size.

### Token System

```css
:root {
  /* Dark background (light text) */
  --text-high:     rgba(255, 255, 255, 1.0);
  --text-medium:   rgba(255, 255, 255, 0.70);
  --text-low:      rgba(255, 255, 255, 0.50);
  --text-disabled: rgba(255, 255, 255, 0.38);
}
```

For light backgrounds, use `rgba(0,0,0, 0.87/0.60/0.38)`.

### Rules
- Always use `rgba()` for text color, never the `opacity` property
- **WCAG AA minimum**: 4.5:1 for normal text, 3:1 for large text — verify after applying
- Support `prefers-reduced-transparency` and `prefers-contrast: more`

### Emphasis Map

| Element | Level | Token |
|---------|-------|-------|
| Headlines, CTAs | High | `--text-high` |
| Body, subheadings | Medium | `--text-medium` |
| Captions, metadata, footer | Low | `--text-low` |

---

## Step 7 — Iterate & Explore (Tip 6)

Generate radically different variations, not subtle tweaks.

### Process

1. **Complete V1** using Steps 2–6
2. **Create 2+ radically different token sets** using `[data-theme]` attribute switching:
   - If V1 is dark → V2 is light
   - If V1 is geometric → V2 is organic
   - If V1 has serif headings → V2 has condensed sans-serif
   - If V1 has gradient star → V2 has illustrated star
3. **Screenshot each variation**
4. **Present 3+ options** to the user with descriptions and rationale
5. **Hybrid selection** — user picks a direction; cherry-pick tokens from other variations if requested

### Variation Matrix (the "music producer" method)

| Change | What to alter | Tokens affected |
|--------|-------------|-----------------|
| Flip energy | Brighter/muted accent | `--color-accent`, `--font-weight-*` |
| Flip theme | Dark ↔ light | All `--color-*`, all `--text-*` |
| Shift hue | Rotate color family | `--color-accent`, `--color-surface` |
| Add depth | More glass/grain/shadow | `--glass-*`, `--grain-*`, `--shadow-*` |
| Strip to minimal | Flat, single font | Reset depth tokens, single `--font-*` |

---

## Step 8 — Build and Deliver

1. Create the HTML file with all tokens in `:root` and `[data-theme]` variants
2. Structure as semantic HTML5 with proper heading hierarchy
3. Include SEO meta tags (title, description, OG tags)
4. Responsive layout using CSS Grid/Flexbox + `clamp()` for fluid sizing
5. Add micro-interactions (hover, focus states) using motif tokens
6. Test accessibility: contrast, keyboard nav, `prefers-reduced-motion`
7. Present the final page to the user in the browser

---

## Rules

1. **Every design dimension is a CSS custom property token** — fonts, colors, spacing, depth, emphasis
2. **Never rely on training data alone for font selection** — always use `search_web` + Google Fonts API
3. **The star must connect to the brand** — no decorative-only visuals
4. **3+ variations minimum** — never present just one design
5. **WCAG AA compliance is non-negotiable** — 4.5:1 normal text, 3:1 large text
6. **Always respect user motion/contrast/transparency preferences** via CSS media queries
7. **All depth is subtle** — grain, glass, and shadows should enhance, never compete with content
