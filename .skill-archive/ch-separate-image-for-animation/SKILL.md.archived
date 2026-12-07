---
name: ch-separate-image-for-animation
description: Separate a raster character image into animation-ready full-canvas layers without moving parts. Use when the user invokes /ch-separate-image-for-animation, asks to split a character into body/arm/head/prop layers, wants white-out image parts for later SVG tracing or animation, or needs to prove separated parts still align when recomposed.
---

# CH Separate Image For Animation

Use this skill to split one approved character image into separate raster layer images for later SVG tracing or animation.

The core rule: **do not generate each part as a new image**. New generations drift in scale, pose, and canvas position. Instead, keep every output at the original canvas size and paint unwanted regions white.

## Output Model

For each requested part, produce a full-canvas PNG:

- `body.png`: body/head/other static parts kept, moving part painted white
- `left_arm_toothbrush.png`: only the moving part kept, all other parts painted white
- `recombined.png`: layers overlaid back together
- `proof.jpg`: original, layers, recombined, and difference panel

Prefer white backgrounds because downstream tracing can ignore white easily.

## Workflow

1. Locate the original source image and confirm dimensions.
2. Identify the requested animation parts. Keep part names simple, e.g. `body`, `head`, `left_arm_toothbrush`, `right_arm`, `face`.
3. Create a full-canvas mask for each movable part.
4. Generate layers locally:
   - part layer: paste original pixels through the part mask onto white
   - rest layer: paste white through the same mask onto the original
5. Recompose the layers using the same masks and compare to the original.
6. Save a proof board and inspect it visually.
7. Only after the exact split works, optionally use image editing to clean the rest layer. Never use image editing to recreate the movable part unless the user accepts drift.

## Use AI Editing Carefully

Use image editing only for cleanup/inpainting of the static layer, such as repairing the missing shoulder after an arm is removed.

Do not use image editing to make the movable layer when alignment matters. Even if prompted to keep the same canvas, the model may subtly redraw or shift the part.

If the user explicitly wants the edit-route white-out method, prompt for:

```text
Edit the source image. Preserve the exact same canvas, scale, coordinate system, and placement.
Keep only <part> exactly where it is. Paint every other part pure flat white.
Do not crop. Do not resize. Do not center the part. Do not redraw the kept part.
```

Then verify by overlaying the outputs. If the output dimensions or outlines differ, say so clearly.

## Helper Script

Use `scripts/separate_for_animation.py` for deterministic local splitting when the mask can be described with polygons, rectangles, ellipses, and lines.

Example:

```bash
python ~/.codex/skills/ch-separate-image-for-animation/scripts/separate_for_animation.py \
  --source /path/to/source.png \
  --out-dir /path/to/output-dir \
  --part-name left_arm_toothbrush \
  --shape "rounded_rect:102,185,325,806,28" \
  --shape "ellipse:165,585,318,736" \
  --shape "line:285,650,330,705,382,760,438,795,485,775;width=96" \
  --erase "polygon:482,720,545,700,560,835,470,850,500,760"
```

Use the script to make a first pass, then adjust the shapes until:

- the movable part contains no unwanted body shards
- the static layer has no accidental gaps beyond the intended removal
- the recombined image matches the original in the diff panel

## Naming

Use clear part names. Do not over-separate small details unless the user needs independent motion.

Good:

- `body`
- `head`
- `face`
- `left_arm_toothbrush`
- `right_arm`

Avoid:

- `toothbrush_bristle_3`
- `tiny_eye_shadow`
- `random_outline_piece`

## Downstream SVG

After the PNG layers are accepted, use `/ch-image-to-svg` to trace each full-canvas layer and assemble SVG groups with matching coordinates.

The SVG should preserve group names from the raster split:

```xml
<g id="body">...</g>
<g id="left_arm_toothbrush">...</g>
```

Animate only the relevant group. Pick the transform origin at the anatomical joint, not at the image center.
