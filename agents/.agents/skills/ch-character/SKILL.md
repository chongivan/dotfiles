---
name: ch-character
description: Generate crude ugly-funny simple 2D cutout puppet doodle characters. Use when the user invokes /ch-character or asks for isolated huge-headed, tiny-low-faced, thick-outlined, primitive-bodied cartoon character art with sparse deadpan expressions, flat colors, optional awkward noodle arms, optional blob hands, creature variants, and optional distorted expression variants.
---

# CH Character

Use this skill to turn a short request into a clear image-generation prompt for one isolated character.

The goal is not a cute mascot. The goal is a crude ugly-funny deadpan puppet character: awkward, simple, slightly cursed, and readable at thumbnail size.

Example:

```text
/ch-character person holding a toothbrush, evil look
```

## Core Style Anchor

Use this exact style anchor in prompts:

```text
crude ugly-funny simple 2D cutout puppet doodle character
```

This wording matters. It says:

- **simple 2D**: flat art, no rendering depth.
- **cutout puppet**: separated head, body, arms, hands, and mouth-shape logic.
- **doodle character**: thick imperfect hand-drawn linework, not polished mascot/vector art.
- **crude ugly-funny**: awkward deadpan proportions, not cute, not charming mascot design.

## JSON-Derived Style Contract

Use these constraints as the image-generation style contract:

- Technique: crude wobbly hand-drawn 2D digital doodle with vector-like flat shapes.
- Rendering: solid flat fills only; no gradients, shadows, highlights, textures, depth, or volumetric rendering.
- Outline: extremely heavy uneven organic black marker outer silhouettes, almost too thick, with much thinner inner detail lines.
- Palette: stark high-contrast flat colors; mostly white head/face/hands, one bold simple body color, pitch-black outlines/eyes/arms, and rare vivid yellow/red/blue accents when useful.
- Shape language: top-heavy, neckless, stiff cardboard-puppet stance; giant blank white head and primitive tiny body.
- Proportion: head should feel roughly twice the body height or about two-thirds of the character's visual weight.
- Face: large solid-black button-hole eyes with zero reflections, highlights, irises, eyelids, or eyelashes; tiny or absent mouth.
- Mood: satirical, awkward, deadpan, dry-humored, sarcastic, deliberately crude and amateurish.
- Composition: flat floating cutout on a plain solid background; no floor plane or drop shadow.

Do not put SVG path counts, rigging, GPU-friendliness, or layer promises in the image prompt. Handle those details when preparing animation layers or tracing the finished image.

## Non-Negotiable Character Bible

Every prompt must preserve this visual DNA unless the user directly asks otherwise:

- Huge mostly empty white head; the head should dominate the character.
- Head must be a perfectly flat white filled paper-cutout shape: no shading, no soft gray edge, no volume, no lighting, no 3D roundness.
- Face geometry lock: treat the eyes and mouth/nose as one single compact facial unit.
- Imagine a horizontal line cutting the white head shape exactly in half. Place both eye centers directly on that horizontal midline, or only 1-3% below it.
- Do not place the eyes below the horizontal midpoint; do not place the face in the lower-middle, lower third, or near the chin.
- Mouth is optional. Neutral/deadpan characters often have no mouth at all.
- If a mouth exists, it is not a smile; use a tiny flat dash, tiny nub, or blocky mark directly between the eyes and attached just below the eye midline, almost touching the bottom edge of the eyes.
- Default eyes are large solid-black button-hole eyes: mostly round filled circles or very slightly flattened ovals, blank and empty, no iris, no pupil shine, no highlights, no eyelid detail, no eyelashes.
- Eyes are large inside the compact center/barely-lower facial unit, slightly uneven or off-center, and should look dumb/deadpan rather than cute.
- Extremely thick black outer silhouette outline, marker-like and chunky, almost too thick; thinner simple inner detail lines.
- Head shape is imperfect: slightly lopsided, squashed, bean-like, or off-model rather than a perfect circle.
- Body is primitive and much smaller than the head: short robe, tube, pawn, bean, or tapering trapezoid.
- Arms and hands are optional. Use them only when the action, prop, or pose needs them.
- Arms are awkward black noodle/stick limbs with simple bends; they can feel puppet-like, slightly detached, or off-frame.
- Hands, when visible, are extremely simple blob/mitten shapes with no fingers; usually white, sometimes dark or hidden depending on costume/pose.
- Expression details are tiny black strokes: slanted brow marks, cheek marks, stress ticks, or wrinkles.
- Tiny stick legs/feet are optional for small full-body characters.
- For animals/creatures, keep the crude black-outline deadpan style, but allow the silhouette to become the creature shape instead of forcing every subject into a human robe body.
- Linework is heavy, uneven, black marker-like, and hand-drawn; avoid smooth vector cleanliness.
- Identifiers should be big readable props, costume shapes, or silhouette features, not detailed anatomy.

## Character Lock

Every character should keep these constants unless the user directly asks otherwise:

- One isolated character.
- Huge white circular, oval, bean-like, or slightly lopsided head, perfectly flat like a white paper cutout with no shading or volume.
- Extremely thick uneven wobbly black outer outline, like chunky crude marker linework and almost too thick, with much thinner simple inner details.
- Eye centers sit directly on the horizontal midline of the white head, or only 1-3% below it; never below the midpoint.
- Large solid-black button-hole eyes, mostly round filled circles or very slightly flattened ovals, blank and empty, slightly uneven/off-center, with zero reflections/highlights/irises/eyelids/eyelashes.
- Eye gap is moderate: the empty gap between the eyes is about 1.5 to 2 eye widths.
- Mouth optional; if present, it is not a smile: use a tiny flat dash, tiny nub, or blocky mark directly between the eyes and attached just below the eye midline, almost touching the bottom edge of the eyes.
- No neck.
- Flat short pill, bean, tube, trapezoid, pawn, or robe-shaped body in one main bold color, much smaller than the head.
- Arms optional; when visible, simple awkward black stick/curve/noodle arms.
- Hands optional; when visible, simple oval/blob mitten hands, usually white but sometimes dark or hidden; no fingers.
- Sparse compact face unit with lots of empty white head space above and below it.
- One or two identifying details only: prop, hat, hair shape, collar, medal, sash, glasses, uniform, tail, ears, or body color.
- Tiny stick legs/feet optional for small full-body characters.
- Solid flat 2D fills only; no gradients, shadows, highlights, textures, depth, floor plane, or volumetric rendering.
- No detailed background, no text. Isolated character on plain white background.

## Expression Rules

Default expression should be blank, deadpan, and minimal. Do not make the face cute or busy just because the subject is interesting.

For normal moods:

- neutral: large black button-hole eyes, optional no mouth or tiny flat dash/nub, vacant deadpan stare.
- happy: large black button-hole eyes, tiny flat awkward mouth mark.
- sad: large black button-hole eyes, tiny flat frown mark.
- speaking: large black button-hole eyes, tiny blocky mouth mark.
- shocked: large black button-hole eyes, small O mouth.

For strong weird moods such as evil, cursed, scared, sick, angry, deranged, or dead-eyed, use a controlled face swap:

- Replace the black button-hole eyes with slanted yellow almond eyes only when useful.
- Use tiny black pupils only inside yellow eyes.
- wrinkled cheek lines.
- crooked tiny grin or open grimace.
- a few tiny jagged teeth only if useful.
- small cracks, stress marks, or red cheek marks only if useful.

Keep the same simple head/body design even when the face is distorted.

Default flavor for unspecified prompts should be mildly awkward and deadpan, not cute. For example, "a cat character" should become a crude deadpan cat/creature puppet with a huge empty white head, eye centers directly on the head's horizontal midline or only 1-3% below it, simple ears/tail, primitive small body or creature silhouette, and optional awkward noodle arms only if useful.

## Prompt Builder

Convert the user's request into this structure:

```text
Create one isolated crude ugly-funny simple 2D cutout puppet doodle character: [SUBJECT/ACTION].

Style bible: crude wobbly hand-drawn 2D digital doodle, vector-like flat shapes, huge mostly empty white head roughly twice the body height, perfectly flat white paper-cutout head with no shading/soft gray edge/volume/lighting/3D roundness, eyes and mouth/nose as one compact facial unit, both eye centers directly on the horizontal midline of the white head or only 1-3% below it, optional no mouth or tiny flat dash/nub/blocky mark directly between the eyes and attached just below the eye midline, large solid-black button-hole eyes as mostly round filled circles or very slightly flattened ovals, moderate eye gap about 1.5 to 2 eye widths, blank and empty, slightly uneven/off-center, no iris/no shine/no highlights/no eyelids/no eyelashes, extremely thick uneven black marker outer silhouette almost too thick with much thinner inner detail lines, imperfect lopsided round/bean shape, primitive tiny [BODY COLOR] body or creature silhouette much smaller than the head, optional awkward black noodle arms, optional simple blob hands with no fingers, stark high-contrast flat color, crude deadpan ugly-funny expression.

Identifier details: [ONE OR TWO SUBJECT-SPECIFIC DETAILS ONLY].

Expression: [MOOD]. [If no mood is given, use vacant deadpan with optional no mouth or tiny flat dash/nub.] [If strong weird mood, describe the controlled face swap with tiny slanted brow strokes, cheek marks, stress ticks, wrinkles, yellow eyes, or tiny teeth only when useful.]

Rendering: solid flat 2D fills only, no gradients, no shadows, no highlights, no textures, no depth, clean readable silhouette, crude ugly-funny deadpan proportions, stiff flat floating cardboard-puppet stance, imperfect hand-drawn line edges, heavy uneven organic black marker outline. No detailed background, no text. Isolated character on plain white background.

Avoid: eyes below the horizontal midline, face below center, lower-middle face, low face cluster, lower-third face, face near chin, mouth floating below eyes, smile curve, cute U-shaped smile, normal human mouth placement, tall oval eyes, vertical oval eyes, tiny pin-dot eyes, small bead eyes, polite symmetrical mascot eyes, cute sparkly eyes, shiny eyes, anime eyes, expressive Disney eyes, detailed cartoon eyes, irises, pupils, highlights, eyelashes, soft rounded 3D head, shaded head, gray edge shading, thin outline, clean delicate cartoon linework, cute mascot, charming children-book character, symmetrical polished face, expressive Disney face, realistic anatomy, nose, detailed ears, fingers, detailed clothing folds, polished clean vector art, smooth corporate mascot, extra characters, gradients, soft shading, highlights, shadows, textures, floor plane, glossy 3D, anime, logo, watermark, signature.
```

## Tiny Prompt Expansion

When the user gives a short prompt:

1. Preserve the requested subject/action.
2. Choose one body color or simple creature silhouette if the user does not specify one.
3. Add only one or two big readable identifiers needed to read the subject; prefer prop/costume/silhouette over anatomy detail.
4. Map the mood to the expression rules; if no mood is given, use deadpan/vacant rather than cute, and consider no mouth.
5. Keep the prompt positive and compact. Use avoid terms only for recurring failure modes.

## Expression Sheet Mode

If the user asks for an expression sheet, keep the same character and request:

```text
Expression sheet of the same crude ugly-funny simple 2D cutout puppet doodle character, 6 variations on a plain white background: vacant deadpan no-mouth face, tiny flat dash/nub mouth, tiny awkward mouth mark, tiny frown mark, shocked O mouth, controlled weird distorted face. Same huge mostly empty head shape, eye centers directly on the head's horizontal midline or only 1-3% below it, small body or creature silhouette, very thick outer outline with thinner inner lines, optional awkward arms/blob hands, and identifiers in every variation. No text.
```

## Animation Asset Mode

If the user asks for animation-ready parts, request:

```text
Animation-ready puppet parts for the same crude ugly-funny simple 2D cutout puppet doodle character: huge white head, eye centers directly on the head's horizontal midline or only 1-3% below it, optional mouth variants including no-mouth and tiny flat dash/nub/blocky mark attached just below the eye midline, small primitive body or creature silhouette, optional left noodle arm, optional right noodle arm, optional simple blob hands, and any required prop. Flat 2D colors, clean separation between parts, very thick uneven outer outlines with thinner inner lines, plain white background, no text.
```

## Example

User:

```text
/ch-character person holding a toothbrush, evil look
```

Prompt:

```text
Create one isolated crude ugly-funny simple 2D cutout puppet doodle character: a person holding a toothbrush with an evil look.

Style bible: crude wobbly hand-drawn 2D digital doodle, vector-like flat shapes, huge mostly empty white head roughly twice the body height, perfectly flat white paper-cutout head with no shading/soft gray edge/volume/lighting/3D roundness, eyes and mouth/nose as one compact facial unit, both eye centers directly on the horizontal midline of the white head or only 1-3% below it, large solid-black button-hole eyes as mostly round filled circles or very slightly flattened ovals for the default style, moderate eye gap about 1.5 to 2 eye widths, blank and empty, slightly uneven/off-center, no iris/no shine/no highlights/no eyelids/no eyelashes, extremely thick uneven black marker outer silhouette almost too thick with much thinner inner detail lines, imperfect lopsided round/bean shape, primitive tiny red robe/trapezoid body much smaller than the head, awkward black noodle arms because the pose needs them, simple blob mitten hands with no fingers, stark high-contrast flat color, crude deadpan ugly-funny expression.

Identifier details: one white mitten hand gripping a gray toothbrush; simple red body.

Expression: evil look. Use a controlled face swap: replace the black button-hole eyes with narrowed slanted yellow almond eyes, tiny black pupils, tiny slanted brow strokes, wrinkled cheek lines, crooked tiny grin, and a few tiny jagged teeth, while keeping the face mostly blank.

Rendering: solid flat 2D fills only, no gradients, no shadows, no highlights, no textures, no depth, clean readable silhouette, crude ugly-funny deadpan proportions, stiff flat floating cardboard-puppet stance, imperfect hand-drawn line edges, heavy uneven organic black marker outline. No detailed background, no text. Isolated character on plain white background.

Avoid: eyes below the horizontal midline, face below center, lower-middle face, low face cluster, lower-third face, face near chin, mouth floating below eyes, smile curve, cute U-shaped smile, normal human mouth placement, tall oval eyes, vertical oval eyes, tiny pin-dot eyes, small bead eyes, polite symmetrical mascot eyes, cute sparkly eyes, shiny eyes, anime eyes, expressive Disney eyes, detailed cartoon eyes, irises, pupils, highlights, eyelashes, soft rounded 3D head, shaded head, gray edge shading, thin outline, clean delicate cartoon linework, cute mascot, charming children-book character, symmetrical polished face, expressive Disney face, realistic anatomy, nose, detailed ears, fingers, detailed clothing folds, polished clean vector art, smooth corporate mascot, extra characters, gradients, soft shading, highlights, shadows, textures, floor plane, glossy 3D, anime, logo, watermark, signature.
```
