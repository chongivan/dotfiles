---
name: svg-inkscape-white-img
description: >
  Trace a white PNG shape into a clean SVG path in Inkscape — invert, bake, trace, recolor
---

# svg-inkscape-white-img

Converted from Antigravity global workflow `svg-inkscape-white-img.md`. Follow these instructions when the user invokes /svg-inkscape-white-img or asks for this workflow. Ignore Antigravity-only markers such as `// turbo-all` when running outside Antigravity.


# Inkscape: White Shape PNG → SVG

> Quick-reference for vectorizing white/light-colored shapes that Trace Bitmap can't detect on its own.

## Why This Exists

Inkscape's Trace Bitmap reads raw pixel brightness. White shapes on transparent backgrounds are invisible to it — the preview shows blank. You must give the tracer a dark shape to work with, then recolor the result back to white.

---

## Method A — Invert Filter + Bake (recommended for complex shapes)

### Step 1 — Set bitmap copy resolution (one-time setup)

1. **Edit → Preferences** (⇧⌘P on Mac)
2. Navigate to **Bitmaps** section
3. Set **Resolution for Create Bitmap Copy** to **300 DPI** (default 96 is too low)

### Step 2 — Invert the image colors

1. Select your white shape PNG on the canvas
2. **Filters → Color → Invert**
3. In the dialog:
   - Invert channels: **No inversion**
   - Invert hue: ☐ unchecked
   - **Invert lightness: ☑️ CHECK THIS**
   - Invert transparency: ☐ unchecked
   - Live preview: ☑️ (verify the white turns dark)
4. Click **Apply** → **Close**

### Step 3 — Bake the filter into real pixels

> ⚠️ The Invert filter is visual-only. Trace Bitmap ignores it and still reads the original white pixels. You MUST bake it.

1. Select the inverted image
2. **Edit → Make a Bitmap Copy** (⌥B / Option+B)
3. A new rasterized image appears on top with the inversion baked in

### Step 4 — Trace the baked copy

1. Select the **new bitmap copy** (not the original underneath)
2. **Path → Trace Bitmap** (⇧⌥B)
3. Use **Brightness Cutoff** mode — the shape is now dark, so it works perfectly
4. Adjust threshold until preview looks clean → click **Apply**

### Step 5 — Recolor and clean up

1. Drag the new vector path off the bitmap to see it
2. Delete the bitmap copy and original PNG
3. Select the traced path → **Fill & Stroke** (⇧⌘F) → set fill to **#FFFFFF** (white)
4. Optional: **Path → Simplify** (⌘L) to reduce excess nodes

---

## Method B — Trace Bitmap's Built-in Invert (quicker for simple shapes)

Skip the Filters menu entirely:

1. Select your white shape PNG
2. **Path → Trace Bitmap** (⇧⌥B)
3. Switch to **Brightness Cutoff** mode
4. ☑️ Check **"Invert image"** — this tells the tracer to internally flip black/white
5. Adjust threshold → **Update preview** → **Apply**
6. Recolor the result to white in Fill & Stroke

> This is faster but gives you less visual control. Use Method A if you need to verify the inversion looks right before tracing.

---

## Common Pitfalls

| Mistake | Fix |
|---------|-----|
| Preview is blank after applying Invert filter | Filter is visual-only — you must **Make a Bitmap Copy** (⌥B) first |
| Traced path has a giant bounding box | Uncheck "Remove background" or manually delete the outer path |
| Too many nodes / messy edges | **Path → Simplify** (⌘L) or use Node tool (N) to clean up |
| "Invert image" checkbox traces the background | Toggle it off, or crop your PNG tighter before importing |
| Low-quality baked copy | Set bitmap copy DPI to 300 in Preferences → Bitmaps |

---

## Keyboard Shortcuts (macOS)

| Action | Shortcut |
|--------|----------|
| Make a Bitmap Copy | ⌥B |
| Trace Bitmap | ⇧⌥B |
| Fill & Stroke panel | ⇧⌘F |
| Simplify path | ⌘L |
| Bézier pen tool | B |
| Node tool | N |
