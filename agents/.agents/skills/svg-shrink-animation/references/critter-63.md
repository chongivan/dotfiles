# Strawberry Cheek Kitty, 512 × 512

The first export stored 3,307 path instances across 16 poses. Only 646 distinct path-data strings existed.

| Pass | Delivered bytes | What changed |
| --- | ---: | --- |
| Original | 1,984,888 | Eight cumulative opacity contours per solid color, plus the fading hearts |
| Share geometry | 1,076,788 | Count identical d strings. Define repeated outlines once and point local use elements at them. Leave paint and opacity on their original groups. All 16 poses matched pixel for pixel. |
| Simplify traced layers | 290,522 | From the full traces, keep the fourth of eight layers for each solid color, remove its opacity, and retain every fade layer for the two heart colors. Shorten the transform numbers and strip optional spaces next to path commands and before minus signs. Then share remaining duplicate paths. |
| Optimize coordinates and markup | 206,632 | Apply SVGO 4.0.2 to each path using the settings below. The smallest silhouette overlap across the 16 poses versus the prior pass was 99.74%. |

The last pass multiplied trace coordinates by 0.2 and used convertPathData with floatPrecision 0 and transformPrecision 5. Verify SVGO baked the transform into the path. Compensate in the parent by changing scale(.1 -.1) to scale(.5 -.5) and stroke-width 3 to .6. This gives a half-pixel coordinate grid and a 0.3-pixel stroke on the canvas. Finish with convertColors, removeEmptyAttrs and collapseGroups. Preserve the 16 pose IDs and the discrete 2.5-second SMIL loop. Confirm gallery and standalone files reference the same optimized export.

The heart colors (#fc0a44 and #6d000c), layer index and transform substitutions belong to this trace. Identify the equivalent features from the next asset before applying them.
