---
name: raster-to-svg-animation
description: 'Animate a raster subject using researched motion, then convert the approved performance into an editable frame-by-frame SVG. Use for raster-first animation with user review, per-pose tracing, and a final color and flicker audit against the original still.'
---

# Raster to SVG animation

Keep the **original raster still** available throughout. It anchors identity, proportions, palette, shading, and linework. Every frame at every stage must stay **on model**: same proportions, part sizes, shapes, counts, line weight and colors as the original, whatever the subject (a person, an animal, a car). The [on-model check](references/on-model-check.md) measures this part by part and runs at the gates below. Report color with numbers and words, never by eye alone; the user may be partly color-blind. Every animation must also be **readable at its display size** (often 40 px), **exaggerated** enough to read there, and **delightful**, with one payoff moment. [Readable motion](references/readable-motion.md) defines the idea pitch, the exaggeration rules and the 40 px test that runs at the gates below. The **approved raster animation** anchors pose geometry, frame order, and timing. Record which file serves each purpose.

**File-size display.** Use decimal KB or MB for all file sizes and size savings shown to the user, including gallery cards, download labels, review reports, and chat replies. Use KB below 1 MB and MB from 1 MB upward (1 KB = 1,000 bytes, 1 MB = 1,000,000 bytes). Round for display to two decimal places. Keep raw byte counts internal for measurements and budget checks.

## Review document

Show all six numbered cards in the HTML review from the first review onward. Use these headings in order and update each card in place as its asset becomes available.

1. Original
2. Peak pose
3. Raster animation
4. Editable animated SVG
5. Optimized animated SVG
6. Final minified SVG

**Card files.** Use a 512 × 512 working canvas throughout. If the supplied original has different dimensions, save a 512 × 512 review copy for card 1 and retain the source at its existing location. Fit non-square artwork proportionally and pad to square, preserving the whole subject and transparency. Save each distinct raster drawing on a 512 × 512 canvas. For generated artwork, compare lossless encodings such as PNG and lossless WebP when the workflow supports both. Use the smaller compatible file after verifying identical decoded RGBA pixels and equivalent color rendering. Give every SVG an intrinsic width and height of 512 and a matching coordinate system. Build side-by-side HTML previews from the same assets at working and phone sizes. Export a separate comparison sheet when a review or handoff needs a standalone image.

**Card labels.** Beside every card heading, display the file type, measured file size in decimal KB or MB (two decimals), and canvas dimensions. Read the format, dimensions and byte count from the actual linked asset whenever it changes. For an ordered frame set, show the format, distinct drawing count, timed exposure count and combined size of the distinct files. For a future stage, show the planned type, target dimensions and “File size pending creation.” Populate the card when its workflow step is reached, following the approval gates below.

## `help` — list commands

When invoked as `$raster-to-svg-animation help` or `$raster-to-svg-animation h`, display the table below in chat and stop. Keep one row per named command when adding or updating methods.

| Command | Shorthand | Description |
| --- | --- | --- |
| `help` | `h` | List the available commands, their shorthands, and what they do. |
| `frame-fix` | `ff` | Check every frame and repair visible drawing, color, or timing inconsistencies with the simplest SVG edit. |
| `color-cleanup` | `cc` | Simplify redundant fills and highlights, remove stray specks from color and ink, and preserve shading that explains the form. |

When the first argument is a shorthand, run the corresponding command with all remaining arguments and the same context defaults. For example, `ff card 6 against card 4` runs `frame-fix card 6 against card 4`, and `cc card 5.1` runs `color-cleanup card 5.1`.

## `frame-fix` — repair every frame against a reference

Use `$raster-to-svg-animation frame-fix <target> against <reference>`. For example, `frame-fix card 6 against card 4` repairs card 6 using card 4 as the visual baseline. Either argument can identify a card, file, or version. Use the pair already established in the conversation when the user says only `frame-fix`. Ask which one to use if either role is ambiguous.

**Aim for visual consistency with the simplest editable SVG that achieves it.** Check every exposure. A difference warrants a repair when a viewer can see it in normal playback or when pausing at working size or intended display size. A tiny gap can matter if closing it changes an expression. Keep simplified details, such as plain belt straps, when they already read correctly. Reserve pixel-exact matching for an explicit request.

1. Resolve the actual asset the target displays. Play it beside the reference on one clock at working size and intended display size, using the same renderer and background. Then step through every matching exposure in order. Check for missing poses, incorrect holds, and one-frame flashes.
2. Scan the whole drawing for changes to silhouette, expression, negative space, hand and prop contact, overlaps, color, and shading. Run the [on-model check](references/on-model-check.md) on the rendered target exposures against the original still, so that color drift and proportion changes are measured, not just eyeballed. For each actionable issue, identify the frame and say what the viewer sees. Use an enlarged crop, color sample, or pixel diff to locate the cause. Confirm the visible effect again at normal viewing size before adding detail.
3. Repair the existing target artwork locally. Prefer adjusting an existing curve, fill boundary, or layer order. Reuse a shared shape when the same correction fits several poses. Add points, paths, masks, or per-frame overrides only when the simpler edit leaves a visible defect. Keep the target’s size budget in scope.
4. Use the visible defect to choose the repair. If a cape fill pokes through the black hem, pull the fill back inside the outline. If an eyebrow merges with the glasses and changes the expression, restore the sliver of skin. If the cup lid reads as a straight slash with a black wedge beside the straw, correct the rim curve and its overlap. Each repair can leave finer reference decoration simplified.
5. Re-render each repaired exposure and check its neighbors. Recheck every pose affected by a shared edit. Replay the complete loop at both sizes, including the restart, to catch flicker, shifting contacts, and changes in outline weight. Stop when the visible defect is gone and the motion reads consistently.
6. Show the synchronized target and reference, with before-and-after crops of the visible repairs and a brief record of affected frames. Flag any remaining visible issue. Preserve approval gates. For a final minified target, repair its editable source and obtain the required approval before replacing the published file.

## `color-cleanup` — simplify fills feature by feature across a loop

Use `$raster-to-svg-animation color-cleanup <target>`, for example `color-cleanup card 5.1`. Use the current card or file when the target is clear. Treat features the user names as the starting point for a whole-drawing audit unless they limit the scope.

1. Render the current animation and show it beside the original still. Scan the still and the entire loop in overlapping crops. Inventory every visible element in scope, including elements that appear for only one frame. Use the actual drawing to build the list. In a character animation this might include hair and its highlights, each ear, facial features, clothing, emblems, accessories, held props, and effects. List parts separately when they can move, catch light, or become hidden independently, such as the buckle and each strap.
2. Work through the inventory one element at a time. Follow that element through **every frame in playback order** and apply the cleanup below wherever needed. Keep a compact record by element and frame number. Mark each exposure as cleaned, inspected and retained, or fully hidden. Record partially visible elements as visible and inspect the exposed portion. Consecutive frames with the same result may share one entry after each has been checked.
3. Judge each patch at the intended display size and sample representative fills from the interior of the original feature. Edge pixels blend neighboring colors. Inspect the editable artwork for near-identical fills, stacked highlights, and gradient bands on flat trim. Remove redundant overlays or merge adjoining patches of the same surface. A cape collar may read with one gold fill, while a darker inner plane explains the cape fold. Preserve defining contours, gaps, overlaps, and intentional changes in lighting. Apply each edit locally because the same swatch elsewhere may serve another purpose.
4. **Remove stray specks from the current feature in each visible pose.** After simplifying its paint, inspect the fill interior, highlights, inner ink lines, outer contour, and the clear space just outside it. Look for isolated color islands, pinholes, and flecks attached to an edge. In hair, follow each lock and its highlight through to the tapered tip. Use the original still and the matching approved pose to distinguish trace debris from a deliberate mark such as a cheek stroke or boot glint. Remove the stray path or correct the local fill, curve, or mask that produced it. Preserve intentional texture, fine marks, and edge antialiasing.
5. Re-render the edited frames at working and intended display sizes. Inspect enlarged before-and-after crops of the current element and check both neighboring poses, including the loop seam. Follow its shape and shading as it turns, passes behind another element, or reappears. Recheck all affected exposures after editing shared artwork. Mark the feature clean once the speck is gone in the fresh render and the surrounding strokes and highlights still read at both sizes.
6. Rescan the whole loop against the inventory. Add any missed element and complete its frame pass. Finish when every in-scope element has a recorded result for every exposure. Play both versions in sync at the approved timing through the loop seam. Reopen any pose where a stray dot pops in or crawls along an edge, a fill flashes, an outline develops a gap, or a useful shadow disappears. Show the cleaned loop and briefly identify what was flattened and which shading was retained. Report the new size in KB or MB when the target has a size budget. Apply the existing approval and minification steps to the edited artwork.

## 1. Research the subject and animate the raster

- Before drawing frames, search the web for the specific subject performing the requested action. For a fictional subject, use the closest real action or physical analogue. Look for observable mechanics such as which part leads, where weight is supported, when contacts break, and what follows through. Search separately for animation guidance on easing, spacing, anticipation, and holds. Link the sources and briefly identify the choices they informed.
- Show the original and any visual references used.

### Pick the idea

Before the motion plan, pitch 2–3 candidate actions as described in [readable motion](references/readable-motion.md#pick-the-idea): the one-line action, its 40 px silhouette change, what gets exaggerated, and the payoff moment. Recommend one. Put the candidates in the review above the plan. Ask the user to pick when the choice changes the work; otherwise proceed with the recommendation and say so. Reject ideas whose main action is detail-only at display size.

### Plan the performance before generating the peak

Write a short motion plan in the HTML review above the six cards. Share the plan before the first ImageGen call. If the user asks to review the plan first, wait for their feedback. Otherwise proceed from the plan to the peak drawing.

1. Describe the action in one sentence. Identify where the supplied still belongs in that action. It may already show contact or the payoff. Choose a starting pose and describe how the loop returns to it.
2. Lay out the beats in playback order with approximate times or exposures. For each beat, say what the viewer sees. Identify the leading movement, any delayed response, the contacts that hold or break, and what stays planted. Include holds and recovery where they help the action read. Mark the anticipation, the payoff beat and the settle, and push amplitude, anticipation and timing contrast for the display size following [readable motion](references/readable-motion.md#exaggerate-for-small-sizes). Start with the fewest distinct drawings that can convey those beats. Give each drawing an ID and list it wherever it appears on the timeline. Two exposures can share one drawing while having different durations or leading into different actions.
3. Choose the peak from those beats. Explain what changes most visibly from the still and why that silhouette or expression will read at the intended size. Place the key limb or prop clear of the body with negative space around it, and exaggerate the pose (deeper wind-up, bigger arc, squash or stretch with volume kept) rather than changing proportions. Specify the pose, gaze, prop position, and overlaps that matter, along with the features the drawing must preserve. Use this description in the peak prompt and check the result against it in Step 1A.

### Draw the planned peak

- Whenever the face or body changes shape, generate that entire key pose fresh with ImageGen using the approved original raster as the identity reference. Draw the expression, anatomy, shading, outlines, and prop contacts together in context. This rule also applies to revisions.
- Never fabricate raster poses or in-betweens by stretching, warping, or smearing existing pixels, or by drawing and compositing shapes over an existing frame to simulate the action. If ImageGen cannot produce the needed pose, report the blocker and leave it pending.

### 1A. Stop for peak-pose approval

Show the original still beside the actual peak drawing at 512 px and at the intended display size. Inspect the silhouette, expression, overlaps, and contacts. Run the [40 px test](references/readable-motion.md#the-40-px-test) on the peak beside the still at display size and record the three answers; a failed answer means redraw the peak before asking for approval. Build the model sheet from the original and run the [on-model check](references/on-model-check.md) on the peak; it must pass before the color check below. Use the same background for both drawings. Check the base color, shadows, highlights and ink of each visible feature.

**Regional color check for every peak revision**

1. For a visible face, pair the forehead, each exposed cheek, lower jaw or chin, blush marks, outer ear skin, inner-ear creases and jaw ink with the same anatomical regions in the original. Include other distinct facial colors in the artwork. Identify hidden or newly exposed regions explicitly. For a subject without a face, apply the same method to the surfaces that establish its identity.
2. At 512 px, take paired sRGB samples inside each region. Use the median of a small interior patch that fits the feature and avoids edge blending. Record both values, sample locations and patch sizes. For details too fine to sample cleanly, compare enlarged crops and state the limit. A whole-image average or a single skin swatch cannot establish a face match.
3. Check how the samples relate within each drawing. Follow the change in hue and brightness from forehead to cheek to jaw. Compare blush against adjacent skin, ear creases against ear skin, and ink against the surface it borders. Look for a gradient that has flattened, reversed or shifted in color even when one base swatch matches. Inspect the intact drawing again at both sizes. A visible discrepancy at 512 px still counts when it disappears at phone size.
4. Put the paired samples and findings in the HTML review beside the current revision. Report every visible discrepancy in the approval summary, including local shadows and highlights. Identify the specific change in orientation or light that explains an intentional difference. An unexplained visible difference fails the check. Missing evidence for a visible region leaves the check incomplete. Only report that the color check passed once the record supports that verdict at both sizes.

If the color check fails at either size, identify the feature and the visible mismatch. Regenerate the entire peak pose fresh with ImageGen, using the original still as the palette reference and naming the correction in the prompt. Repeat the color and pose checks on the new drawing before requesting approval. If regeneration cannot resolve the mismatch, report it and keep the peak pending.

Once the peak passes, ask the user to approve that specific drawing and wait. If the user rejects it, generate a fresh revision and repeat Step 1A. Leave all remaining frames and sprite-sheet generation until the peak is explicitly approved.

### 1B. Build the raster loop from the approved peak

- Use the approved peak drawing itself and generate the remaining essential poses with ImageGen. Play this first pass at the intended speed. Adjust holds first when a beat feels rushed or slow. If playback reveals a jump, sliding contact, unclear overlap or missing follow-through, identify the transition and draw the pose that explains it. Reuse a drawing across directions only when the silhouette, asymmetries, contacts and trailing movement still read correctly.
- Before motion approval, run the [40 px test](references/readable-motion.md#the-40-px-test) on the loop at display size and real speed. Record the action, the visible change and the payoff. If any is unclear, push amplitude, anticipation, holds or effect size, or add the drawing that explains it, and test again. Check that the payoff and a settle or reaction are present.
- Before motion approval, test each optional drawing by omitting it and redistributing its hold time to neighboring exposures. Compare both versions at the same total duration, first at the intended display size for the action, then at 512 px for spacing, contacts and overlaps. Check the loop seam and each supported action entry and exit. Keep the simpler version when it reads equally well. Restore a drawing when its removal weakens the motion.
- Save the raster master and a playable preview. Store each distinct drawing once as a frame file or atlas entry. Record the ordered drawing IDs, exposure durations and any caller-selectable phases separately. Carry the approved sequence and timing through SVG delivery.

## 2. Stop for raster approval

Run the [on-model check](references/on-model-check.md) on **every distinct drawing** before showing the loop: every part's proportions, shape, counts, line weight and color against the original, plus the onion-skin overlays and the stupid-mistake scan. Regenerate off-model frames with ImageGen until they pass, and put the audit report in the review. Then inspect every rendered raster frame at working size for smeared texture and broken contact. Zoom in where a hand or prop crosses the face. Follow the visible cheek and jaw into and out of the overlap, then scrub adjacent frames to catch kinks, doubled ink, or gaps. Repair and recheck any defect before presenting the loop. Show the original beside the extreme pose, play the loop at working and intended display sizes, and ask the user to approve the motion. Wait for explicit approval of the motion before starting Step 2A. If the user asks for changes, revise the raster and present it again.

### 2A. After motion approval, audit every raster pose against the original still

- Keep the original input raster still visible beside each pose. Work through the poses in playback order. At full canvas size, scan the entire subject in overlapping enlarged crops so every visible element and edge is covered. Compare corresponding materials and features as their positions change. For newly revealed areas, carry through the original still’s palette, shading, and line treatment.
- Rerun the [on-model check](references/on-model-check.md) on the final frames, then repeat the regional color check from Step 1A for each distinct raster pose. For every element, check base color, shadow, highlight, outline color and weight, and the softness and placement of color transitions. Follow curves and overlaps through their junctions. Preserve intentional corners, occlusions, and lighting changes that belong to the approved movement.
- Fix each visible defect in the raster artwork. Render the corrected pose, compare the repaired crop with the original still again, and rescan the whole pose at full and intended display sizes. Repeat until the current pose has no visible defect at those scales. Identify any area that cannot be verified.
- Check every adjacent pair, including last-to-first. Toggle matching crops and scrub the sequence to see whether colors pulse, gradients jump, lines change thickness, or contours crawl. Follow moving details in a local crop. If a transition flickers, repair the affected poses and recheck each against the original still and both neighbors.
- Rebuild the playable raster, atlas or ordered frames, and previews from the corrected artwork. Play the encoded loop at the approved timing at both sizes. Repeat the repair and playback checks until no unintended flicker is visible. Use this audited raster master as the pose source for Step 3.

## 3. Trace, audit, and repair one pose at a time

- Follow [pic2svg](../pic2svg/SKILL.md) for each distinct drawing from the audited raster master. Supply one full-canvas pose at a time and an explicit, unused SVG output path, for example `"$HOME/.local/bin/pic2svg" "pose-A.png" "pose-A.svg"`. For an atlas, extract the pose onto its original 512 x 512 transparent canvas first. Verify the editable paths, canvas, alignment and transparency against the source. Define each distinct vector drawing once and reference it at every matching exposure, retaining each approved hold and phase.
- For each pose, render the actual SVG beside its corresponding approved raster frame. Compare the silhouette, contacts, expression, and overlaps at both sizes. Zoom in on hands, feet, props, outlines, and distinguishing marks where present. Repair visible mismatches, render again, and recheck the corrected area and whole pose. Finish this loop before moving to the next pose. Flag anything that cannot be verified.
- Assemble the accepted poses into one standalone SVG flipbook. Use the raster master’s frame order, individual durations, loop behavior, and canvas. Sample the actual SVG playback inside every exposure and across the loop boundary. Check the sampled pose and transition time against the approved raster.

## 4. Repair and clean card 4 before SVG approval

1. Run `ff card 4 against card 3` on the assembled SVG. Finish the frame-by-frame repairs against the audited raster animation before starting color cleanup.
2. Run `cc card 4`. Follow each feature through the loop, simplify redundant colors, and remove stray specks while preserving meaningful shading.
3. Replay cards 3 and 4 in sync at working and intended display sizes. Recheck every exposure affected by cleanup or a shared edit, both neighbors, and the loop restart. Repair any visible regression and verify the fresh render.
4. Present the synchronized comparison and findings from both passes together. Ask for approval of this card 4 revision once the final comparison is complete. If the user requests changes, repair and recheck the affected poses and present the revision again. Wait for explicit approval before optimizing. Keep the approved card 4 as the visual baseline.

## 5. Optimize the editable animation in card 5

Create a separate editable SVG from card 4. Label card 5 **Optimized animated SVG**. Optimization here means reducing how much artwork the animation needs. Share repeated drawings or components through definitions and references, remove redundant paths, and simplify curves where the change preserves the artwork. Keep meaningful pose and feature identifiers for future repairs. Preserve the canvas, transparency, overlaps, frame order, exposure durations, loop and playback controls.

Measure each pass by minifying temporary copies of the baseline and candidate with identical settings and comparing their byte counts. Keep edits that reduce delivery size and pass visual review. Revert a simplification if it introduces a visible defect. Temporary measurements stay out of the review cards.

### Audit card 5 before approval

Run `ff card 5 against card 4` as the post-optimization audit. If the optimized copy has a visible color-cleanup issue, apply `cc` to the affected features and recheck their exposures and transitions against card 4 before review.

Compare every exposure with card 4 at working and intended display sizes (for example, 512 px and 40 px). Use the audited raster animation to verify moving contours and exact timing. Repeat the Step 3 audit–repair–render cycle one pose at a time, using the **original raster still** as the visual reference. Keep the approved motion and timing. For each pose, compare the whole drawing at working and display sizes, then enlarge corresponding features. After a correction, render the revised SVG, inspect the same crops, and rescan the whole pose. Continue until the fresh render shows no visible defect at the inspected scales before moving on. Flag any detail that cannot be verified.

- Put the **original raster still** beside every rendered SVG pose. Match corresponding materials and features across the change in posture. Sample their base, shadow, highlight, and outline colors from the original. Inspect the direction and softness of shading, transitions between fills, and how outlines taper, meet, and overlap. Correct palette drift, abrupt color bands, and inconsistent outlines in each pose. Preserve intentional changes in lighting, expression, and occlusion.
- Audit and smooth the outlines of **every pose**. Work on the editable card 5 candidate. Inspect the outer silhouette and the internal boundaries at full canvas size, then enlarge areas where shapes meet. Follow hands into cuffs, shoes into legs, and props into grips where present. Look for stair steps, bumps, pinholes, stray color flecks, and notches that open or close as the subject moves.
- Repair the affected vector curves. Use the original still to judge line weight, taper, and intentional corners. Use the corresponding approved raster pose to locate moving edges and overlaps. Preserve pointed features, thin strokes, gaps, and the approved silhouette. Re-render the pose and compare the same crops before and after. If a neighboring fill still cuts into the outline, correct that local boundary and inspect it again.
- Scrub adjacent poses, alternate them over a fixed background, then play the complete loop at its approved speed. Watch stable features for pulsing colors, flashing highlights, changing line weight, crawling contours, or seams. Include the last-to-first pair. Follow a moving feature in a local crop to distinguish an outline defect from its intended movement.
- After each repair, compare the pose with the original still again, check both neighbors, and replay the full loop at both sizes. Verify frame timing against the approved raster master one last time.

### Stop for card 5 approval

Show cards 4 and 5 side by side at both sizes. Report their editable file sizes and the measured savings on temporary minified copies. Ask the user to approve this specific card 5 revision. If it changes, repeat the affected checks and present it again.

## 6. Minify approved card 5 for final delivery in card 6

Use [svg-optimize](../svg-optimize/SKILL.md) on a copy of the approved card 5 file. Write a sibling `.min.svg` and label card 6 **Final minified SVG**. Minification here means compacting the approved SVG serialization. Use settings that preserve its rendering and playback, including IDs targeted by animation, scripts, or review controls.

Render card 6 and approved card 5 in the same renderer at the same instant inside every exposure. Compare pixels at working and display sizes, verify frame boundaries and the loop restart, and test any playback controls. If a minifier setting changes rendering or behavior, adjust it and regenerate from approved card 5. Route any further artwork edits through card 5 review. Publish the verified file in card 6 with its size and savings versus card 5 in KB or MB.
