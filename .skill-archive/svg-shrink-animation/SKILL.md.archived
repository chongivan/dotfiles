---
name: svg-shrink-animation
description: 'Reduce the file size of animated SVGs, especially traced sprite poses, and verify pose fidelity, transparency and playback timing.'
---

Keep a baseline copy of the delivered SVG. Measure uncompressed bytes for the file the user actually opens. Identify the dominant cost by counting path-data bytes, unique outlines, repeated poses and opacity layers.

1. Try exact reuse first. Store repeated geometry in local defs and use it in the original paint order with the original fill, stroke, opacity and transforms. Verify internal references in the standalone file and in any gallery that prefixes IDs.
2. When tracing generated redundant opacity layers, distinguish solid artwork from intentional fades. For a solid fill, trial a single mid-alpha contour. Keep original layers for effects such as fading hearts, shadows and translucent artwork. Do not infer which parts are opaque from color alone. Check the source poses.
3. Trial shorter curve commands and coordinate rounding using SVGO convertPathData. Choose precision in final canvas pixels after accounting for nested transforms. A half-pixel grid was useful for a 512-pixel sprite. Preserve stroke dimensions when changing coordinate units. Keep pose IDs used by the player, viewBox, frame order, timing and looping. See [SVGO path options](https://svgo.dev/docs/plugins/convertPathData/).
4. Render each actual delivery pose before and after at the intended size. For exact changes compare RGBA pixels. For approximate changes inspect details and fades on light and dark backgrounds, compare silhouette overlap and foreground color error, and check the worst pose. Compare cumulative changes to the original reference as well as to the previous pass. For continuous motion also sample keyframes and in-between times. Reject smaller candidates that visibly degrade the artwork or alter motion.
5. Deliver the smallest candidate that passes review. If the gallery is part of the request, update its registry, byte count and bundled preview together. Keep the optimization reproducible from the master. Report previous and new byte counts and whether the result is pixel-identical or approximate. Distinguish rendered-pose checks from actual playback checks.

For the exact sequence, SVGO settings and measured results from Strawberry Cheek Kitty #63, see [worked example](references/critter-63.md).
