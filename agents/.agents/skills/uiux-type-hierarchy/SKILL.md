---
name: uiux-type-hierarchy
description: >
  audit and fix typographic hierarchy — classify every text element into the correct size tier, flag mismatches, and enforce WCAG-compliant visual hierarchy
---

# uiux-type-hierarchy

Converted from Antigravity global workflow `uiux-type-hierarchy.md`. Follow these instructions when the user invokes /uiux-type-hierarchy or asks for this workflow. Ignore Antigravity-only markers such as `// turbo-all` when running outside Antigravity.


# UI/UX Type Hierarchy — Audit & Fix

**When to use:** Any time you review, audit, or build a web page and need to verify that every text element is sized correctly for its purpose. Pairs with `/uiux-ratio` (which handles scale math and spacing) — this workflow handles the **classification** of what text belongs at which level.

> [!IMPORTANT]
> This workflow is about **purpose-based classification**, not arbitrary sizing. A testimonial quote and a footer copyright may both be "small", but they serve different purposes and belong at different tiers.

---

## The 6-Tier System

Every text element on a page belongs to exactly one of these tiers. Classification is based on the element's **purpose**, not its current CSS size.

| Tier | Token | Size (Major Third) | Purpose | Examples |
|------|-------|--------------------|---------|----------|
| **Display** | `--text-hero` | 36–56px | Page-level headlines, hero text | Hero H1, final CTA headline |
| **Heading** | `--text-xl` | 24–36px | Section-level headings | H2 section titles |
| **Title** | `--text-lg` | 18–24px | Sub-section headings, card titles | H3 within sections, card headers, lead paragraphs |
| **Body** | `--text-body` | 16px | Primary reading content | Paragraphs, descriptions, feature explanations |
| **Base** | `--text-base` | 14px (0.875rem) | Secondary reading content | Sub-descriptions, testimonial quotes, checklists, panel text, exchange/explainer copy |
| **Caption** | `--text-sm` | 12–13px (0.8rem) | Non-reading elements | Labels, metadata, timestamps, footer links, form placeholders, attribution names |

### How to decide between Base and Caption

Ask: **"Does the user need to READ this to be persuaded or informed?"**

- **Yes → Base (14px)**: Testimonials, feature checklists, section sub-descriptions, explainer text
- **No → Caption (12.8px)**: Stat labels, role tags, "from: Mom", footer copyright, card meta

> [!CAUTION]
> **Social proof text (testimonials, quotes) must NEVER be Caption-tier.** If users can't comfortably read your social proof, it's not doing its job. Minimum tier for any persuasion text is **Base**. See the section below for when to upgrade to Body.

### Testimonial sizing — Base (14px) vs Body (16px)

Not all testimonials are equal. The correct tier depends on the testimonial's **design role**, not just the fact that it's social proof.

| Usage pattern | Tier | Size | Why |
|---|---|---|---|
| **Hero testimonial** — standalone, prominent, meant to persuade | Body | 16px | It's primary content. Reader must absorb it fully. |
| **Pull quote** — 1 sentence highlighted next to a CTA | Body+ | 16px+ | It's a focal point. Should command attention. |
| **Trojan / understated** — deliberately subtle, embedded in a section | Base | 14px | Intentionally secondary. Making it body-sized breaks the subtlety. |
| **Proof grid** — multiple short quotes in cards | Base | 14px | Quantity is the persuasion, not individual sentence readability. |
| **Attribution** — "— Sarah K., Mom of 3" | Caption | 12–13px | Always smaller than the quote itself. |

**The deciding question:** Is this testimonial the **star of its section** (reader's eyes should go here first), or is it **supporting evidence** (reader notices it after the heading/CTA)?

- Star → **Body (16px)**
- Supporting → **Base (14px)**

> [!TIP]
> **Long testimonials (2+ sentences of continuous reading)** should generally be Body tier (16px), regardless of design role. APCA (the future WCAG 3.0 contrast algorithm) classifies 14px at normal weight as **"sub-fluent"** — readers must slow down to process it. Short one-liners at 14px are fine.

> [!IMPORTANT]
> **Elderly/accessibility-focused audiences:** Research recommends 17–18px minimum for older adults. If your target audience skews older, consider upgrading all testimonials to Body tier (16px) regardless of design role.

---

## Step 1 — Inventory All Text Sizes

Grep the file for every `font-size` declaration — both CSS custom properties and inline styles.

```bash
# Find all font-size usage
grep -n "font-size" <file>

# Find all text token definitions
grep -n "\-\-text-" <file>
```

Build a table of every text element and its current computed size:

```markdown
| Element | Current Token/Size | Computed px |
|---------|-------------------|-------------|
| .hero-title | --text-hero | 48.8px |
| .stat-label | --text-sm | 12.8px |
| .trojan | --text-sm | 12.8px | ← potential mismatch
| ... | ... | ... |
```

---

## Step 2 — Classify Each Element

For every element in the inventory, assign a tier based on its **purpose** (not its current size). Use the decision guide:

```
Is it a page-level headline?           → Display
Is it a section heading?               → Heading
Is it a sub-heading or card title?     → Title
Is it primary reading content?         → Body
Does the user need to READ it?         → Base
Is it a label, meta, or decoration?    → Caption
```

Mark mismatches — elements whose **current tier ≠ correct tier**:

```markdown
| Element | Current Tier | Correct Tier | Action |
|---------|-------------|--------------|--------|
| .trojan (testimonial) | Caption (12.8px) | Base (14px) | ⚠️ UPGRADE |
| .check-list | Caption (12.8px) | Base (14px) | ⚠️ UPGRADE |
| .stat-label | Caption (12.8px) | Caption (12.8px) | ✅ correct |
```

---

## Step 3 — Check WCAG Compliance

For every text element, verify:

| Check | Requirement | How to verify |
|-------|------------|---------------|
| **Contrast ratio** | 4.5:1 for normal text (< 18pt), 3:1 for large text (≥ 18pt or ≥ 14pt bold) | Calculate `foreground rgba()` against `background color` |
| **Line height** | Display: 1.1–1.2×, Heading: 1.2–1.3×, Body/Base: 1.5–1.6×, Caption: 1.4× | Check `line-height` CSS |
| **Line length** | Body/Base: 50–75ch max | Check `max-width` in `ch` units |
| **Zoom resilience** | Text must scale to 200% without overflow or clipping | Use `rem`/`em`, never fixed `px` |

> [!TIP]
> If an element uses `opacity` to reduce visual weight (common for captions and metadata), calculate the **effective contrast** including opacity. Example: `rgba(0,0,0,0.60)` on `#F9F7F2` background = ~3.5:1 — passes for large text only.

---

## Step 4 — Fix Mismatches

### 4a — Add missing tokens if needed

If your type scale is missing a tier, add it to `:root`:

```css
/* If --text-base doesn't exist yet */
:root {
  --text-sm:   0.8rem;     /* 12.8px — Caption tier */
  --text-base: 0.875rem;   /* 14px   — Base tier (NEW) */
  --text-body: 1rem;       /* 16px   — Body tier */
}
```

### 4b — Update each mismatched element

Change the `font-size` from wrong token → correct token:

```css
/* ❌ BEFORE — testimonial at Caption tier */
.trojan { font-size: var(--text-sm); }

/* ✅ AFTER — testimonial at Base tier */
.trojan { font-size: var(--text-base); }
```

### 4c — Adjust line height if tier changed

When upgrading an element's tier, check if its `line-height` still makes sense:

| Tier | Recommended line-height |
|------|------------------------|
| Display | 1.05–1.15 |
| Heading | 1.15–1.25 |
| Title | 1.25–1.35 |
| Body | 1.5–1.6 |
| Base | 1.5–1.6 |
| Caption | 1.4–1.5 |

---

## Step 5 — Verify in Browser

Open the page and check at both **desktop (1440px)** and **mobile (375px)**:

- [ ] Visual hierarchy reads top-to-bottom: Display > Heading > Title > Body > Base > Caption
- [ ] No text feels "too small to read" except intentional captions
- [ ] Testimonials and social proof are clearly legible
- [ ] Sub-descriptions feel like secondary body text, not footnotes
- [ ] Checklists and feature lists are easy to scan
- [ ] Caption-tier text (labels, meta, footer) is noticeably smaller than Base-tier
- [ ] Heading sizes don't compete with the hero display text
- [ ] Mobile text scales proportionally — no tier collapses to unreadable

---

## Pre-Flight Checklist

Before delivering:

- [ ] Every text element is assigned to exactly one of the 6 tiers
- [ ] No reading-required text is at Caption tier (12.8px or below)
- [ ] All tiers have proper contrast ratios (4.5:1 normal, 3:1 large)
- [ ] Line heights match the tier recommendations
- [ ] Body and Base text have `max-width` set (50–75ch)
- [ ] All font sizes use `rem` or `clamp()`, never fixed `px`
- [ ] Type scale tokens are documented in a comment block
- [ ] Hierarchy verified at both 1440px and 375px viewports

---

## Bad → Good Examples

```css
/* ❌ BAD — everything is either "big" or "small", no middle ground */
.section-heading  { font-size: var(--text-xl); }    /* 25px */
.section-body     { font-size: var(--text-body); }   /* 16px */
.testimonial      { font-size: var(--text-sm); }     /* 12.8px — too small! */
.checklist        { font-size: var(--text-sm); }     /* 12.8px — too small! */
.sub-description  { font-size: var(--text-sm); }     /* 12.8px — too small! */
.stat-label       { font-size: var(--text-sm); }     /* 12.8px — correct */
.footer-copy      { font-size: var(--text-sm); }     /* 12.8px — correct */

/* ✅ GOOD — 3 tiers of non-heading text, each for its purpose */
.section-heading  { font-size: var(--text-xl); }     /* 25px — Heading */
.section-body     { font-size: var(--text-body); }   /* 16px — Body */
.testimonial      { font-size: var(--text-base); }   /* 14px — Base ✓ */
.checklist        { font-size: var(--text-base); }   /* 14px — Base ✓ */
.sub-description  { font-size: var(--text-base); }   /* 14px — Base ✓ */
.stat-label       { font-size: var(--text-sm); }     /* 12.8px — Caption ✓ */
.footer-copy      { font-size: var(--text-sm); }     /* 12.8px — Caption ✓ */
```

---

## Reference

| Resource | URL | Use for |
|----------|-----|---------|
| Type Scale | typescale.com | Interactive modular scale picker |
| Material Type System | m3.material.io/styles/typography | Google's 5-role type system |
| Apple HIG Typography | developer.apple.com/design/human-interface-guidelines/typography | Apple's Dynamic Type sizes |
| WebAIM Contrast Checker | webaim.org/resources/contrastchecker | WCAG contrast verification |
| Utopia | utopia.fyi | Fluid `clamp()` type scale generator |
