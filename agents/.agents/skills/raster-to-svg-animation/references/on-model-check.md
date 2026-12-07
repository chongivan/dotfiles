# On-model check

Every frame must look like the same model as the original still. This applies to any subject (a person, an animal, a car or a logo). Motion may move, turn, bend, foreshorten and overlap parts. It must not change what the model *is*: its proportions, part sizes, shapes, part counts, line weight and colors.

Judge with measurements, not eyesight alone. The user may be partly color-blind, so a color problem needs a number and a plain word ("darker", "duller", "redder") to count as reported.

## 1. Build the model sheet from the original

List **every visible part** of the original, each separately when it can move, catch light or hide on its own. Examples:

- Character: head outline, face shape, jaw/chin, each eye, eye highlights, brows, mouth, teeth/tongue, nose, cheeks, blush marks, each ear and inner-ear crease, hair mass, each major lock or spike, neck, torso, chest emblem, belt, buckle, each strap, each sleeve and cuff, upper arm, forearm, each hand and finger count, legs, each boot and sole, cape outside, cape inside, collar, props and effects (with their counts, e.g. three gold ticks).
- Vehicle or object: body panels, windows, each wheel, rim and tyre, lights, grille, trim, decals, mirrors, shadows.

For each part, record the following in the review:

- **Rigid dimensions** (two points each): overall height of the planted subject, head width and height, head-to-body ratio, eye size, spacing and height on the face, mouth width, ear size, torso width and height, arm and leg segment lengths, hand and boot size, cape length; for objects, the equivalent (wheelbase, wheel diameter, window height).
- **Colors**: an interior sample point for the base tone and, where present, the shadow, highlight and ink outline. For a face, use the regional samples from Step 1A (forehead, each cheek, jaw, blush, ear, inner ear, jaw ink).
- **Counts and details**: fingers, hair spikes, emblem points, belt stripes, gold ticks, ear creases, eye highlights and similar.
- **Line weight**: the ink thickness at two or three points per part.

## 2. Map each frame

For each distinct drawing, place the same points on the same anatomical spots, following the part as it moves. Mark a part hidden in a frame as `null`. Do not resample a different spot to make a number pass.

## 3. Run the numbers

Write the spec and run:

```
python3 ~/.agents/skills/raster-to-svg-animation/scripts/on_model_audit.py <spec.json> <out.html>
```

The script header documents the spec format. It reports:

- **Color**, CIEDE2000 against the original: ΔE00 ≤ 2 passes, 2–4 is flagged, and > 4 fails. Each change is also described in words. Parts that should stay steady are compared frame to frame, and ΔE00 > 1.5 is flagged as pulsing.
- **Shape**: each rigid dimension against the original. Within ±4% passes, up to ±8% is flagged, and beyond that fails. A larger change counts only for foreshortening or a squash and stretch listed in the motion plan, and a squash and stretch must keep the volume. Write that reason as the measure's note.

The exit code is non-zero while any part fails or cannot be sampled. Link the HTML report from the review page.

## 4. Look as well as measure

The numbers miss things, so also do these:

- **Onion-skin overlay.** Lay each frame at 50% over the original, registered at the planted contact (boots or wheels), and compare the head, face, torso and other parts that should not change shape. Save the overlays as one sheet in the review.
- **Counts.** Count fingers, spikes, ticks, stripes and highlights in every frame.
- **Stupid mistakes.** Scan for an extra or missing finger, a swapped side (an emblem flipped, a part on the wrong side), a disappearing ear, a different hairstyle, a changed expression, a missing outline, a background box or halo, a cut-off part, or a detail that exists in only one frame.
- **Line weight.** Compare the ink at the same points; ±1 px at 512 px.

## 5. Act on the result

- A frame that fails any part is off model. Regenerate it fresh with ImageGen, using the original as the reference, and name each failed part and its numbers in the prompt (for example, "the head is 9% wider than the reference; the cheeks are darker and duller, ΔE00 5.2"). Never paint or warp pixels to pass.
- Rerun the audit on regenerated frames and their neighbors.
- Show the user the audit summary: the fail, flag and pass counts, and every remaining failure in words. A loop with an unresolved failure can be shown only with those failures listed above it.
