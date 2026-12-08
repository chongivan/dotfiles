# samples

Build one self-contained HTML page and show it with `html_preview` then `html_render` (T3 Code). Write it in the scratchpad, never in the skill.

- Each row: the T3 Chat dark background `oklch(0.22813 0.020366 307.469)`, white text `#f9f8fb`, a sentence with a `<mark>` highlight.
- Animate with `@property --a { syntax: '<number>'; inherits: false; initial-value: 0; }` and `background: color-mix(in oklab, var(--c) calc(var(--a) * 100%), transparent)`; play keyframes with `element.animate` using `tch.py` keyframe values (time / 3 s = offset), easing `ease-in-out`.
- A row of color chips at the top that recolors every row; a Replay button per row; loop by default with a 1.2 s pause.
- No progress or timer bars: Ivan asked for them to be removed.
- Include the current settings (`tch.py show`) as the first row, labelled "Current".
- Show contrast against white text for each color; skip reds and greens.
