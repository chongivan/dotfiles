# Illustration & Animation Reference

> Loaded during Step 9. Provides the decision framework, implementation patterns,
> and accessibility requirements for adding visual components to blog posts.

---

## Decision Framework: When to Add Visuals

Not every post needs interactive components. Use this matrix:

| Content Signal | Visual Type | When to Use |
|---|---|---|
| **Hard numbers** (dollar amounts, percentages, dates) | **Animated stat strip** | 3+ numbers in close proximity that tell a story together |
| **Two opposing trends** (X goes up while Y goes down) | **Diverging line chart** | Paradoxes, counterintuitive data, "this vs. that" arguments |
| **Process or sequence** (how X works, step-by-step) | **Inline SVG diagrams** | Technical explainers, "what went wrong" narratives |
| **Single key metric** (a shocking number) | **Animated counter** | Hero area or section opener for maximum emphasis |
| **Comparison** (company A vs. company B) | **Side-by-side cards** | Business model comparisons, feature comparisons |
| **Mood/tone setter** | **Gradient accent bar** | Editorial posts with a strong "vibe" (moody, urgent, analytical) |
| **Timeline** | **Horizontal timeline** | Historical context, incident chronology |
| **None of the above** | **No visual needed** | Don't force it. Some posts are pure prose. |

### Rule of Thumb

- **Prove it?** → Chart or stat strip
- **Explain it?** → Diagram or animation
- **Feel it?** → Gradient, illustration, or mood element
- **None apply?** → Skip this step entirely. Not every post needs flare.

---

## Architecture: MDX + Astro Islands

The site uses **Astro** with **@astrojs/mdx** and **@astrojs/react**. Blog posts
that need interactive components use `.mdx` format instead of `.md`.

### File Format Decision

| Post type | Format | Why |
|---|---|---|
| Pure prose, no interactivity | `.md` | Simpler, no JS shipped |
| Has animated/interactive widgets | `.mdx` | Enables React component imports |

### Astro Client Directives

Components in MDX are **server-rendered by default** (zero JS). To make them
interactive, use Astro's client directives:

| Directive | When to Use |
|---|---|
| `client:load` | Above the fold, must animate immediately (hero elements) |
| `client:visible` | Below the fold, animates when scrolled into view (charts, counters) |
| `client:idle` | Non-critical, loads when browser is idle |

**Default to `client:visible`** for all components unless they're in the hero area.

### MDX Import Pattern

```mdx
---
title: "Post Title"
description: "Post description"
pubDate: 2026-05-02
tags: ["topic"]
---

import AnimatedStatStrip from '../../components/blog/AnimatedStatStrip.tsx';
import JevonsChart from '../../components/blog/JevonsChart.tsx';

# Title

Content here...

<AnimatedStatStrip client:visible />

More content...

<JevonsChart client:visible />
```

---

## Component Catalog

Existing reusable components in `src/components/blog/`:

### AnimatedStatStrip

**What:** 3-column grid showing key numbers that count up from 0 on scroll.

**When:** Post contains 3+ related statistics that tell a story together.

**Props interface:**
- Stats are currently hardcoded. To make reusable, refactor to accept a `stats` prop:
  ```tsx
  <AnimatedStatStrip stats={[
    { value: 122, prefix: '$', suffix: 'B', label: 'Capital raised', color: '#f97316' },
    { value: 14, prefix: '$', suffix: 'B', label: 'Annual losses', color: '#ef4444' },
    { value: 2029, suffix: '', label: 'Breakeven year', color: '#8b5cf6' },
  ]} client:visible />
  ```

**Implementation details:**
- Uses `IntersectionObserver` with `threshold: 0.4`
- `easeOutExpo` timing function for natural deceleration
- `requestAnimationFrame` for smooth 60fps counting
- Fires once, then disconnects observer
- Font: `Space Grotesk` (ensure it's loaded in the layout)

### JevonsChart

**What:** SVG line chart with two diverging lines that draw on scroll.

**When:** Post describes a paradox or two opposing trends.

**Implementation details:**
- Two paths: one falling (cyan), one rising (orange)
- `stroke-dasharray` / `stroke-dashoffset` for line-draw animation
- `ease-out cubic` timing over 2.2 seconds
- Endpoint dots pulse with SVG `<animate>` after draw completes
- Self-contained: legend, axis labels, caption all inside the component

### HeroGradientBar

**What:** Thin 4px animated gradient bar that slowly shifts colors.

**When:** Post has a strong editorial tone and needs a visual "signature" below the title.

**Implementation details:**
- Pure CSS `background-position` animation (8s loop)
- Colors: orange → red → purple → cyan
- No JS needed for the animation itself (CSS-only)
- Still a React component for MDX import consistency

---

## Building New Components

When the existing catalog doesn't cover a post's needs, build a new one:

### Requirements Checklist

Every blog visualization component MUST:

- [ ] **Use `IntersectionObserver`** for scroll triggering (NOT scroll event listeners)
- [ ] **Respect `prefers-reduced-motion`** — check `window.matchMedia('(prefers-reduced-motion: reduce)')` and skip to final state
- [ ] **Disconnect observer** after first trigger (fire-once pattern)
- [ ] **Use `requestAnimationFrame`** for JS animations (NOT `setInterval`)
- [ ] **Animate only `transform` and `opacity`** where possible (GPU-accelerated)
- [ ] **Be self-contained** — no external CSS files, all styles inline or colocated
- [ ] **Include `role` and `aria-label`** on SVG elements for screen readers
- [ ] **Use `Space Grotesk`** for data labels and numbers (matches site design)
- [ ] **Dark-mode native** — designed for dark backgrounds (#0d1117 base)
- [ ] **Responsive** — use `clamp()`, `viewBox`, and percentage-based sizing

### Component Template

```tsx
import { useEffect, useRef, useState } from 'react';

export default function NewComponent() {
  const ref = useRef<HTMLDivElement>(null);
  const [visible, setVisible] = useState(false);

  useEffect(() => {
    const el = ref.current;
    if (!el) return;

    const prefersReduced = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

    const observer = new IntersectionObserver(
      ([entry]) => {
        if (entry.isIntersecting) {
          if (prefersReduced) {
            setVisible(true); // Skip animation, show final state
          } else {
            setVisible(true); // Trigger animation
          }
          observer.disconnect();
        }
      },
      { threshold: 0.4 }
    );

    observer.observe(el);
    return () => observer.disconnect();
  }, []);

  return (
    <div ref={ref} style={containerStyle}>
      {/* Component content */}
    </div>
  );
}

const containerStyle: React.CSSProperties = {
  background: '#0d1117',
  border: '1px solid rgba(255,255,255,0.06)',
  borderRadius: '12px',
  padding: '1.25rem',
  margin: '2em 0',
};
```

### File Placement

- Components go in `src/components/blog/`
- One component per file
- PascalCase filename matching the export name
- `.tsx` extension (React + TypeScript)

---

## Anti-Patterns

| Don't | Do Instead |
|---|---|
| Use `scroll` event listeners | Use `IntersectionObserver` |
| Import heavy charting libraries (D3, Chart.js) | Build lightweight SVG + CSS animations |
| Add generic stock illustrations | Build data-driven visuals tied to the post's claims |
| Animate everything | Pick 1-3 high-impact moments per post |
| Skip `prefers-reduced-motion` | Always check and provide static fallback |
| Use `setInterval` for animations | Use `requestAnimationFrame` |
| Ship JS for static decorations | Use CSS animations or inline SVG in `.md` |
| Force visuals into every post | Some posts are pure prose. That's fine. |
