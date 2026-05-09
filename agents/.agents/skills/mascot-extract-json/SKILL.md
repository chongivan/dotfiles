---
name: mascot-extract-json
description: >
  Extract art style JSON from a reference image for Nano Banana generation — separates visual DNA from character/subject
---

# mascot-extract-json

Converted from Antigravity global workflow `mascot-extract-json.md`. Follow these instructions when the user invokes /mascot-extract-json or asks for this workflow. Ignore Antigravity-only markers such as `// turbo-all` when running outside Antigravity.


## Phase 0 — Self-Update (recursive)

<!-- Last verified: 2026-04-05 -->

Ask the user:
> **Run self-update?** I can search the web for the latest Nano Banana / Gemini image gen JSON prompting methods and self-improvement patterns before proceeding. **(y/n)**

If **no**, skip to Step 1. If **yes**:

1. Run these web searches (limit to 3 for speed):
   - `"Nano Banana Gemini JSON structured prompt image generation best practices [CURRENT_YEAR]"`
   - `"art style extraction JSON schema mascot design consistency [CURRENT_YEAR]"`
   - `"self-improving AI workflow self-update best practices [CURRENT_YEAR]"` ← meta-search

2. Compare findings against the instructions below:
   - If new JSON fields or categories are discovered → update the Master Schema in Step 3
   - If the generation wrapping prompt has changed → update Step 5
   - If a better self-update pattern is found → update **this Phase 0 section itself**
   - **Scope guardrail**: Update content sections and this self-update section. **Never modify the workflow's core steps, flow, or logic.**
   - Report: `🔄 Self-Update: [X methods checked, Y updated] | Meta: [self-update pattern checked] | Last verified: [DATE]`

3. If web search returns nothing useful, report `🔄 Self-Update: checked, no changes found` and proceed.

---

## Step 1 — Receive the Image

The user provides a reference image (uploaded, file path, or URL). This is the image whose **art style** you will extract.

**Analyze the image visually.** Identify:
- Rendering technique (lineless, outlined, 3D, watercolor, etc.)
- Shape language (geometric, organic, angular, blobby)
- Level of detail (minimal, moderate, hyper-detailed)
- Composition approach (centered, asymmetric, floating, grounded)
- Face/expression design (if character is present)
- Construction method (layered paths, single shape, multi-part)
- Mood and personality conveyed by the style (not the subject)
- Animation potential (if applicable — modular parts, simple paths)

**Critical rule:** You are extracting the **visual style DNA**, NOT the character/subject. If the image shows a fox, you extract HOW it's drawn, not WHAT it is. The JSON should be reusable on any subject.

---

## Step 2 — Ask About Colors

Before building the JSON, ask the user:

> **Should I include the color palette in the JSON?**
>
> - **Yes** — I'll extract all colors with hex values, palette ratios, and fill strategy (flat/gradient/textured). Useful if you want to replicate the exact look.
> - **No** — I'll describe the color *strategy* (e.g., "high-saturation complementary," "muted warm earth tones") but omit specific hex values. Useful if you want the style but will apply your own brand colors.

Wait for the user's answer before proceeding.

---

## Step 3 — Build the JSON

Use the following **Master Schema**. Include all relevant sections. **Omit sections that don't apply** — never set fields to "N/A" or empty strings.

### Master Schema

```json
{
  "art_style": {
    "technique": "<e.g., lineless blob, cel-shaded, watercolor, flat vector>",
    "description": "<detailed description of the rendering approach>",
    "rendering": "<e.g., vector / flat digital, raster / painted, 3D render>",
    "outline": "<e.g., none, thin dark stroke, thick colored stroke>",
    "detail_level": "<e.g., ultra-minimal, moderate, highly detailed>"
  },

  "color_palette": {
    "// ONLY if user said YES to colors": "",
    "strategy": "<e.g., high-saturation complementary, muted analogous, monochrome>",
    "fills": "<e.g., solid flat fills only, soft gradients, textured>",
    "primary": "<hex> <name>",
    "primary_light": "<hex> <name>",
    "primary_dark": "<hex> <name>",
    "accent": "<hex> <name>",
    "neutral_light": "<hex> <name>",
    "neutral_dark": "<hex> <name>",
    "palette_ratio": "<e.g., ~70% green, ~15% white, ~10% orange, ~5% dark>"
  },

  "color_strategy": {
    "// ONLY if user said NO to colors": "",
    "approach": "<describe the color relationship without hex values>",
    "fills": "<e.g., solid flat fills only, soft gradients>",
    "dominant_role": "<what the main color does — body, background, etc.>",
    "accent_role": "<what the accent color does — highlights, props, etc.>",
    "contrast_level": "<high / medium / low>"
  },

  "shape_language": {
    "silhouette": "<describe the overall shape and form>",
    "corners": "<e.g., all rounded, mixed sharp/soft, geometric>",
    "curves": "<e.g., smooth bezier, irregular hand-drawn, geometric arcs>",
    "proportions": "<e.g., oversized head 60:40, golden ratio 1.618:1>",
    "symmetry": "<e.g., near-symmetric with slight tilt, fully asymmetric>"
  },

  "construction": {
    "method": "<e.g., modular layered paths, single silhouette, multi-part assembly>",
    "total_paths": "<e.g., 5-8 maximum, 15-20, complex>",
    "layers": ["<list of distinct visual layers>"],
    "overlap_technique": "<how shapes interact — overlap, clip, boolean, etc.>"
  },

  "face_design": {
    "eyes": "<describe eye style, shape, and technique>",
    "eye_to_face_ratio": "<e.g., ~35% of face, ~8% of face>",
    "pupil_style": "<e.g., solid dark dots, detailed iris, stylized>",
    "mouth": "<describe mouth style>",
    "expression_system": "<how emotions are conveyed — pupil position, mouth shape, etc.>"
  },

  "composition": {
    "pose": "<describe the default pose and attitude>",
    "weight": "<e.g., grounded with shadow, floating, sitting>",
    "negative_space": "<e.g., generous 40% frame, tight crop, moderate>",
    "focal_point": "<where the eye is drawn first>"
  },

  "animation_friendliness": {
    "gpu_friendly": "<true/false>",
    "animation_type": "<e.g., CSS transform only, skeletal, frame-by-frame>",
    "modularity": "<how easily parts can move independently>",
    "morph_potential": "<e.g., high — simple paths, low — complex geometry>",
    "performance_class": "<e.g., 60fps mobile, 30fps complex>"
  },

  "mood_and_feel": {
    "personality": "<e.g., playful, calm, mischievous, sophisticated>",
    "warmth": "<high / medium / low>",
    "sophistication": "<e.g., childlike, moderate, premium/refined>",
    "brand_tone": "<e.g., encouraging, calming, energetic, luxurious>"
  }
}
```

### Schema Rules

1. **Omit irrelevant sections entirely** — if the image has no face, omit `face_design`. If animation isn't relevant, omit `animation_friendliness`.
2. **Use descriptive values** — JSON values should be rich natural language descriptions, not single words. The AI model reads them as creative instructions.
3. **Include "avoid" constraints** — if the style specifically avoids something (e.g., "NO outlines," "NO gradients"), state that explicitly in the relevant field.
4. **Palette ratios matter** — if extracting colors, estimate the percentage of each color in the overall design. This prevents the AI from giving equal weight to accent colors.
5. **Be specific about proportions** — use ratios (60:40), percentages (35%), or named systems (golden ratio φ=1.618).

---

## Step 4 — Present the JSON

Output the complete JSON to the user with:

1. The JSON block itself (in a ```json code fence)
2. A brief **Style Summary** (2-3 sentences describing the visual identity in plain English)
3. A **Usage snippet** showing how to apply it:

```
Generate a [NEW SUBJECT] using the following art style definition.
The style is the ONLY thing that matters — apply it exactly to the new subject:

[paste JSON]
```

---

## Step 5 — Offer Next Steps

After presenting the JSON, offer:

> **What next?**
> 1. **Generate** — I'll create a new character/image using this style JSON right now
> 2. **Save** — I'll save this JSON to a file for future use
> 3. **Modify** — Let's tweak specific fields before using it
> 4. **Compare** — Extract the style from another image and compare the two JSONs

---

## Rules

1. **NEVER include the character/subject in the JSON** — the whole point is separating style from subject
2. **Always ask about colors** before building the JSON — Step 2 is mandatory
3. **Use rich, descriptive values** — not terse labels. "Smooth quadratic bezier curves creating organic, biomorphic forms" > "smooth curves"
4. **Omit, don't null** — if a section doesn't apply, remove it entirely
5. **Wrap generation prompts** with "Generate an image based on the following art style attributes:" to prevent the literal-JSON rendering trap
6. **Nano Banana specific** — this workflow is optimized for Gemini image generation (Nano Banana / Nano Banana 2 / Nano Banana Pro). The JSON format works with other generators but the wrapping prompt may differ.
