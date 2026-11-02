# Step 09: Storyboard / Animatic

Purpose: turn the scene grid and style frames into a timed visual preview before full animation.

Use this after Step 08 has approved the visual direction.

## Principle

The storyboard checks composition. The animatic checks timing. Do not skip straight from script to final Remotion build if the episode is visually dense.

The animatic is allowed to look rough. Its job is to expose timing, continuity, clarity, audio, and visual-flow problems before final animation work begins.

## Inputs

Read:

- `02_episodes/<episode>/02_scene_grid_script.html`
- `02_episodes/<episode>/04_asset_plan.html`
- `02_episodes/<episode>/05_style_frames.html`
- approved assets in `02_episodes/<episode>/08_assets/`
- voiceover scratch audio if available

## Outputs

Create/update:

```text
02_episodes/<episode>/06_storyboard.html
02_episodes/<episode>/07_animatic/
```

Recommended animatic folder:

```text
07_animatic/
├── animatic_notes.html
├── frames/
├── audio/
├── captions/
└── exports/
```

Link `06_storyboard.html` from the episode `index.html`.

## Workflow

### 1. Storyboard Key Beats

Create a panel list or contact sheet with:

```text
panel | cards | time range | narration summary | image/frame | overlays | motion notes | audio/caption notes | risk
```

Panels can cover one card or a short group of cards.

Every panel should answer:

```text
what is visible?
what changes?
what should viewer understand?
what asset/layer is responsible?
```

### 2. Check Visual Continuity

Verify:

- character positions do not jump unintentionally
- props enter/exit logically
- labels do not cover important faces/actions
- scene changes are frequent but not confusing
- repeated locations are consistent
- character scale and facing direction stay intentional
- overlay anchor points still make sense across cuts
- style frames remain consistent when expanded into more panels

If continuity breaks, decide whether the script, asset plan, or storyboard panel owns the fix.

### 3. Build A Rough Animatic

If assets and audio exist, create a rough timed preview:

- still frames placed at script timings
- rough overlays if available
- scratch voiceover or timed captions
- provisional sound effects/music if useful
- no final polish required

If voiceover is unavailable, use timed captions or scratch narration. Do not block the animatic solely because final audio is missing.

The animatic should preview panel timing, visual rhythm, and whether actions land. It does not need final animation curves or polished movement.

### 4. Review Timing

Mark:

```text
too slow | too fast | confusing cut | missing payoff | needs visual change | ready
```

Review:

- first 30 seconds
- each long hold
- each punchline
- each label reveal
- each scene transition
- ending

Record notes by timecode:

```text
timecode | issue | likely owner | exact fix | status
```

### 5. Fix Before Build

If the animatic exposes timing or clarity issues, update `02_scene_grid_script.html` and `04_asset_plan.html` before Step 10.

### 6. Create The Handoff Notes

In `animatic_notes.html`, include:

```text
preview path | version | date | source storyboard | source script | known rough areas | approved timing | blockers
```

Also include a build-readiness gate:

```text
Step 10 status: allowed / not allowed / allowed after fixes
```

If timing is not approved, do not proceed to final build.

## Completion Criteria

- `06_storyboard.html` exists and is linked.
- Key visual beats are represented.
- Animatic notes exist if an animatic was built.
- Timecode review notes exist for slow/confusing/missing-payoff moments.
- Audio/caption assumptions are recorded.
- Timing risks are fixed or explicitly accepted.
- Step 10 can build from stable script/assets.
