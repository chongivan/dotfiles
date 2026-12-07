---
name: favicon
description: >
  Generate and audit a complete favicon set from a source SVG with dark mode support and legacy fallbacks
---

# favicon

Converted from Antigravity global workflow `favicon.md`. Follow these instructions when the user invokes /favicon or asks for this workflow. Ignore Antigravity-only markers such as `// turbo-all` when running outside Antigravity.


## Phase 0 — Self-Update (recursive)

<!-- Last verified: 2026-04-30 -->

Ask the user:
> **Run self-update?** I can search the web for the latest favicon specs, browser support changes, and generation tools before proceeding. **(y/n)**

If **no**, skip to Step 1. If **yes**:

1. Run these web searches (limit to 3 for speed):
   - `"favicon SVG ICO PNG best practices [CURRENT_YEAR]"`
   - `"favicon browser support Safari dark mode prefers-color-scheme [CURRENT_YEAR]"`
   - `"self-improving AI workflow self-update best practices [CURRENT_YEAR]"` — meta-search

2. Compare findings against the specs below:
   - If file requirements have changed (new sizes, new formats) — update the File Set section
   - If Safari SVG dark mode support has changed — update the Dark Mode Caveat
   - If generation tools have changed — update the Generation Commands
   - If a better self-update pattern is found — update this Phase 0 section
   - **Scope guardrail**: Update specs and this self-update section only. Never modify the workflow steps or flow.
   - Report: `Self-Update: [X specs checked, Y updated] | Last verified: [DATE]`

3. If nothing useful found, report `Self-Update: checked, no changes found` and proceed.

---

## The 2026 Favicon File Set

| File | Format | Size | Purpose |
|:--|:--|:--|:--|
| `favicon.svg` | SVG | Square viewBox | Modern browsers — scalable, CSS dark mode |
| `favicon.ico` | ICO | 16/32/48px packed | Legacy fallback — RSS, PDF viewers, Windows taskbar |
| `apple-touch-icon.png` | PNG | 180x180 | iOS home screen bookmarks |

**Optional (PWA only):**
- `icon-192.png` — Android home screen
- `icon-512.png` — PWA splash screens
- `site.webmanifest` — references the above two

### HTML Declaration (copy-paste ready)

```html
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="icon" href="/favicon.ico" sizes="any">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
```

Order matters — SVG first so modern browsers prefer it. The `sizes="any"` on ICO prevents Chrome from choosing it over the SVG. Never use `rel="shortcut icon"` (deprecated).

---

## Step 1 — Locate or Create the Source SVG

Check if a `favicon.svg` already exists in the project's `public/` directory. Read it.

**SVG requirements:**
- Square `viewBox` (e.g., `viewBox="0 0 32 32"`)
- No external resources (fonts, images) — everything must be inlined
- Design must be legible at 16x16px — test mentally by checking if shapes are at least 2-3px wide at that scale
- Center the design with breathing room — do not go edge-to-edge

If no SVG exists, ask the user what their favicon should look like before proceeding.

---

## Step 2 — Dark Mode Support

**Safari caveat (as of April 2026):** Safari does NOT evaluate `prefers-color-scheme` inside SVG favicons. Chrome, Firefox, and Edge do.

**Recommended approach:** Design a neutral icon that works on both light and dark backgrounds. Then add CSS media queries as progressive enhancement:

```xml
<style>
  .mark { fill: #000000; }
  @media (prefers-color-scheme: dark) {
    .mark { fill: #ffffff; }
  }
</style>
```

If the design uses accent colors, ensure they have sufficient contrast against both white and dark tab backgrounds. Test by viewing the SVG on `#ffffff` and `#1a1a2e` backgrounds.

---

## Step 3 — Generate the ICO Fallback

Use ImageMagick to create a multi-size ICO from the SVG. Run this command using `run_command` (AG) / `Bash` (CC):

```bash
# // turbo
convert -density 256x256 -background none public/favicon.svg \
  -define icon:auto-resize=48,32,16 public/favicon.ico
```

If ImageMagick is not installed, check for it with `which convert`. If missing, ask the user before installing.

**Google requirement:** Search result favicons need minimum 48x48, so always include 48 in the ICO.

---

## Step 4 — Generate the Apple Touch Icon

Use `rsvg-convert` (from `librsvg`) to create the 180x180 PNG:

```bash
# // turbo
rsvg-convert -w 180 -h 180 public/favicon.svg > public/apple-touch-icon.png
```

If `rsvg-convert` is not available, use ImageMagick as fallback:

```bash
convert -density 256x256 -background none public/favicon.svg \
  -resize 180x180 public/apple-touch-icon.png
```

**Apple rules:**
- Do NOT add rounded corners — iOS applies its own squircle mask
- Do NOT use transparency — iOS composites on white, which may look broken
- If the design has a transparent background, add a solid brand-color background rect behind the icon for this file only

---

## Step 5 — Verify HTML Declaration

Search the project's HTML head (layout files, `index.html`, `BaseLayout.astro`, etc.) for existing favicon declarations using `grep_search` (AG) / `Grep` (CC).

Ensure these three lines exist in the correct order:

```html
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="icon" href="/favicon.ico" sizes="any">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
```

Fix any issues:
- Remove deprecated `rel="shortcut icon"` declarations
- Remove redundant individual PNG size declarations
- Ensure SVG line comes before ICO line

---

## Step 6 — Audit Checklist

Run through this checklist and report results:

- [ ] `favicon.svg` exists and has a square viewBox
- [ ] SVG has no external resource dependencies
- [ ] SVG design is legible at 16x16 (no thin lines or tiny text)
- [ ] Dark mode CSS is present (or design is neutral enough to skip)
- [ ] `favicon.ico` exists with 16/32/48px sizes
- [ ] `apple-touch-icon.png` exists at 180x180, no transparency
- [ ] HTML head has all 3 link tags in correct order
- [ ] No deprecated `rel="shortcut icon"` in codebase
- [ ] Icon is not blocked by `robots.txt`

Report: `Favicon audit: [X/9 passing]` with details on any failures.

---

## Troubleshooting

If the favicon does not appear after deployment:
1. **Cache** — browsers cache favicons aggressively. Hard refresh or test in incognito.
2. **CDN cache** — purge Cloudflare or equivalent CDN cache for `/favicon.*` paths
3. **Direct access** — navigate to `yourdomain.com/favicon.svg` directly to confirm the file is served
4. **Google** — search result favicon updates can take days to weeks after a re-crawl

---

## Rules

1. Always read the existing SVG before modifying — never guess colors or coordinates
2. Always generate all 3 files (SVG, ICO, apple-touch-icon) — never leave gaps
3. Always verify HTML declarations after generation
4. Never install system packages without asking the user first
5. If the project is a PWA, also generate manifest icons (192 and 512) and check `site.webmanifest`
