---
name: c-frontend-design
description: >
  Apply distinctive frontend design aesthetics — use when building web components, pages, or applications to avoid generic AI slop and create production-grade, visually stunning interfaces
---

# c-frontend-design

Converted from Antigravity global workflow `c-frontend-design.md`. Follow these instructions when the user invokes /c-frontend-design or asks for this workflow. Ignore Antigravity-only markers such as `// turbo-all` when running outside Antigravity.


When building ANY frontend (component, page, application, or interface), follow this design skill to produce distinctive, memorable output.

## Step 1 — Design Thinking

Before writing any code, commit to a **BOLD aesthetic direction**:

- **Purpose**: What problem does this interface solve? Who uses it?
- **Tone**: Pick a strong direction — brutally minimal, maximalist chaos, retro-futuristic, organic/natural, luxury/refined, playful/toy-like, editorial/magazine, brutalist/raw, art deco/geometric, soft/pastel, industrial/utilitarian, etc. Commit fully.
- **Differentiation**: What makes this UNFORGETTABLE? What's the one thing someone will remember?

> [!IMPORTANT]
> Choose a clear conceptual direction and execute with precision. Bold maximalism and refined minimalism both work — the key is **intentionality**, not intensity.

## Step 2 — Typography

Choose fonts that are **beautiful, unique, and interesting**. Load from Google Fonts.

**NEVER use:** Inter, Roboto, Open Sans, Lato, Arial, system fonts, Space Grotesk

**Good choices by category:**
- Code aesthetic: JetBrains Mono, Fira Code
- Editorial: Playfair Display, Crimson Pro, Newsreader
- Technical: IBM Plex family, Source Sans 3
- Distinctive: Bricolage Grotesque, Outfit, Sora, Instrument Serif

**Pairing principle:** High contrast = interesting. Display + monospace, serif + geometric sans. Use weight extremes: 100/200 vs 800/900, not 400 vs 600. Size jumps of 3x+, not 1.5x. Pick one distinctive font and use it decisively.

## Step 3 — Color & Theme

- Commit to a **cohesive aesthetic** — use CSS variables for consistency
- **Dominant colors with sharp accents** outperform timid, evenly-distributed palettes
- Draw inspiration from IDE themes, cultural aesthetics, editorial design
- Vary between light and dark themes across projects

**NEVER use:** purple gradients on white backgrounds, generic blue/green/red palettes

## Step 4 — Motion & Animation

- Use animations for effects and micro-interactions
- Prioritize **CSS-only** solutions for HTML; use Motion library for React when available
- Focus on **high-impact moments**: one well-orchestrated page load with staggered reveals (`animation-delay`) creates more delight than scattered micro-interactions
- Add scroll-triggering and hover states that surprise

## Step 5 — Spatial Composition & Backgrounds

**Layout:**
- Unexpected layouts, asymmetry, overlap, diagonal flow
- Grid-breaking elements
- Generous negative space OR controlled density — match the aesthetic

**Backgrounds & Visual Details:**
- Create atmosphere and depth — NEVER default to plain solid colors
- Layer CSS gradients, geometric patterns, noise textures
- Apply gradient meshes, layered transparencies, dramatic shadows, decorative borders, grain overlays

## Step 6 — Anti-Patterns (NEVER DO)

> [!CAUTION]
> These are hallmarks of "AI slop" — avoid at all costs:
> - Overused fonts (Inter, Roboto, Arial, system defaults)
> - Clichéd purple-on-white gradients
> - Predictable layouts and generic component patterns
> - Cookie-cutter design lacking context-specific character
> - Converging on the same choices across generations (e.g., always picking Space Grotesk)

## Step 7 — Implementation

Produce code that is:
- **Production-grade** and fully functional
- **Visually striking** and memorable
- **Cohesive** with a clear aesthetic point-of-view
- **Meticulously refined** in every detail

> [!TIP]
> Match implementation complexity to aesthetic vision. Maximalist designs need elaborate animations and effects. Minimalist designs need restraint, precision, and careful spacing/typography. Elegance = executing the vision well.

Interpret creatively. Make unexpected choices that feel genuinely designed for the context. No two designs should look the same.
