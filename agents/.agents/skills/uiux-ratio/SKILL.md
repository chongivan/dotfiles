---
name: uiux-ratio
description: >
  enforce proper UI sizing, spacing, and typography ratios when building web interfaces
---

# uiux-ratio

Converted from Antigravity global workflow `uiux-ratio.md`. Follow these instructions when the user invokes /uiux-ratio or asks for this workflow. Ignore Antigravity-only markers such as `// turbo-all` when running outside Antigravity.


# UI/UX Ratio — Sizing & Spacing System

**When to use:** Any time you build or edit a web page, landing page, component, or layout. Apply these rules BEFORE writing CSS.

---

## Step 1 — Pick a Type Scale Ratio

Choose based on content density. **Default to Major Third (1.25) unless there's a reason not to.**

| Ratio | Name | Feel | Use When |
|-------|------|------|----------|
| 1.125 | Major Second | Tight, dense | Dashboards, data-heavy UIs |
| **1.200** | **Minor Third** | **Balanced** | **Apps, multi-section pages** |
| **1.250** | **Major Third** | **Clear hierarchy** | **Landing pages, marketing (DEFAULT)** |
| 1.333 | Perfect Fourth | Dramatic | Editorial, long-form, blogs |
| 1.414 | Augmented Fourth | Bold | Portfolio, art-directed pages |

> [!CAUTION]
> **Do NOT use Golden Ratio (1.618) as a compounding type scale multiplier.** It jumps too aggressively: 16→26→42→68→110px. A single golden-ratio jump (e.g., body 16px → heading 26px) is fine. Multiple compounding steps are not.

---

## Step 2 — Calculate Your Font Sizes

From a **16px base** using Major Third (1.25):

```
--text-sm:   0.8rem     (12.8px)   — captions, labels, meta
--text-body: 1rem       (16px)     — body text (MINIMUM for body)
--text-lg:   1.25rem    (20px)     — lead paragraphs, large body
--text-xl:   1.563rem   (25px)     — section headings (H2/H3)
--text-2xl:  1.953rem   (31.25px)  — page headings (H2)
--text-3xl:  2.441rem   (39px)     — hero subheading
--text-hero: 3.052rem   (48.8px)   — hero headline (MAX)
```

### Desktop Max Caps (HARD LIMITS)

| Element | Max Size | Notes |
|---------|----------|-------|
| Hero H1 | **56px** (3.5rem) | Anything larger looks like a billboard |
| Section H2 | **36px** (2.25rem) | Should feel authoritative, not shouty |
| Card/panel H3 | **24px** (1.5rem) | Proportional to card content |
| Body text | **18px** (1.125rem) | 16px is ideal, 18px is upper limit |
| Small/meta | **14px** (0.875rem) | Never smaller than 12px |

### Use `clamp()` for Fluid Sizing

```css
/* Pattern: clamp(mobile-min, fluid-middle, desktop-max) */
--text-hero: clamp(2rem, 4vw + 0.5rem, 3.05rem);
--text-xl:   clamp(1.4rem, 2vw + 0.3rem, 1.95rem);
--text-lg:   clamp(1.05rem, 1.2vw + 0.2rem, 1.25rem);
--text-body: clamp(0.938rem, 0.8vw + 0.3rem, 1rem);
```

> [!IMPORTANT]
> The third value in `clamp()` is your **desktop max**. If this number is larger than the caps above, your desktop layout WILL look oversized.

---

## Step 3 — 8px Grid Spacing System

**ALL padding and margin values must be multiples of 8.**

```css
--space-2xs:  0.25rem   /*  4px  — rare, fine adjustments only */
--space-xs:   0.5rem    /*  8px  */
--space-sm:   1rem      /* 16px  */
--space-md:   1.5rem    /* 24px  */
--space-lg:   3rem      /* 48px  */
--space-xl:   5rem      /* 80px  */
--space-2xl:  6rem      /* 96px  — max section padding */
```

### Section Padding

| Element | Desktop | Mobile |
|---------|---------|--------|
| Between sections | **80–96px** (5–6rem) | 48–64px (3–4rem) |
| Within section (above heading to content) | **48px** (3rem) | 32px (2rem) |
| Card internal padding | **24px** (1.5rem) | 16px (1rem) |
| Nav bar vertical padding | **8–12px** | 8px |

> [!CAUTION]
> Section padding should NEVER exceed **96px (6rem)** on desktop. If you're using 8rem+ between sections, your page will feel like it's mostly whitespace.

---

## Step 4 — Golden Ratio for Layouts (NOT Type)

The golden ratio (1.618) is excellent for **layout proportions, spacing hierarchy, and images** — just not for compounding font scales.

### Layout Splits (61.8% / 38.2%)

Use for any two-region division:

```css
/* Hero: text area vs illustration */
.hero { display: grid; grid-template-columns: 1.618fr 1fr; gap: var(--space-lg); }

/* Content + sidebar */
.page { display: grid; grid-template-columns: 1.618fr 1fr; }
```

**Desktop:** Apply `1.618fr 1fr` for hero, content+sidebar, feature sections.
**Mobile (< 768px):** Collapse to single column — don't force the split.

### Image Aspect Ratios

```css
.hero-image  { aspect-ratio: 1.618 / 1; }  /* landscape golden rectangle */
.card-image  { aspect-ratio: 1 / 1.618; }  /* portrait golden rectangle */
```

### Body Line Height

Body text line-height ≈ font-size × 1.618 — this IS the golden ratio in action:

```css
body { font-size: 16px; line-height: 1.618; }  /* = 25.9px ≈ 26px */
```

For larger text, **reduce** the multiplier (large text needs tighter leading):

| Text size | Line-height | Result |
|-----------|------------|--------|
| 16px body | × 1.618 | 26px |
| 24px H3 | × 1.4 | 34px |
| 32px H2 | × 1.25 | 40px |
| 48px Hero | × 1.1 | 53px |

### Fibonacci Spacing (Golden-Ratio Derived)

The Fibonacci sequence produces a golden-ratio-based spacing scale that aligns with the 8px grid:

```
Fibonacci: 8, 13, 21, 34, 55, 89
Rounded to 8px grid: 8, 16, 24, 32, 48, 80
```

> [!TIP]
> Use golden ratio for layout splits and line height. Use the 8px grid (Step 3) for spacing tokens. They harmonize naturally — Fibonacci values approximate 8px-grid multiples.

---

## Step 5 — Layout Constraints

| Property | Value | Why |
|----------|-------|-----|
| Container max-width | **960–1140px** | Content beyond 1200px feels sparse |
| Text block max-width | **55–70ch** | Optimal reading line length |
| Hero grid columns | **1.618fr 1fr** | Golden ratio split (see Step 4) |
| Card max-width | **260–320px** | Proportional to container |

---

## Step 6 — Pre-Flight Checklist

Before delivering ANY web UI, verify at **1440px viewport width**:

// turbo-all

- [ ] Hero heading ≤ 56px
- [ ] Section headings ≤ 36px
- [ ] Body text is 16px (not 18px+)
- [ ] Section padding ≤ 96px (6rem)
- [ ] All spacing values are multiples of 8px
- [ ] Container max-width ≤ 1140px
- [ ] Text line length ≤ 70ch
- [ ] `clamp()` max values don't exceed the desktop caps
- [ ] Line-height is tighter for larger text (≤1.15 for headings)
- [ ] Layout splits use `1.618fr 1fr` (not 50/50)
- [ ] Images use golden rectangle aspect ratios where applicable
- [ ] Two-column layouts collapse to single column on mobile (< 768px)

---

## Bad Example → Good Example

```css
/* ❌ BAD — golden ratio compounding, arbitrary spacing */
--text-hero: clamp(3rem, 8vw, 6rem);     /* 96px on desktop! */
--text-xl:   clamp(2rem, 5vw, 3.5rem);   /* 56px — too large for H2 */
--space-2xl: 12rem;                       /* 192px section padding */
.hero { grid-template-columns: 1fr 1fr; } /* boring 50/50 split */

/* ✅ GOOD — Major Third scale, 8px grid, golden layout */
--text-hero: clamp(2rem, 4vw + 0.5rem, 3.05rem);  /* 48px max */
--text-xl:   clamp(1.4rem, 2vw + 0.3rem, 1.95rem); /* 31px max */
--space-2xl: 6rem;                                  /* 96px max */
.hero { grid-template-columns: 1.618fr 1fr; }      /* golden split */
```

---

## Reference Tools

| Tool | URL | Use For |
|------|-----|---------|
| Type Scale | typescale.com | Interactive modular scale picker |
| Utopia | utopia.fyi | Fluid type + space `clamp()` generator |
| GRT Calculator | grtcalculator.com | Golden ratio for line-height & content width |
| Clamp Generator | clampgenerator.com | Generate `clamp()` between viewports |
