# Step 10: Remotion Build

Purpose: assemble the episode in Remotion from the locked scene grid, asset plan, storyboard, and approved assets.

Use this after Step 09 or after the user explicitly accepts skipping the animatic for a simple episode.

## Principle

Build from data. The scene grid should drive sequences, timings, assets, and captions so changes stay traceable.

Do not turn the episode into a hand-edited React timeline. The Remotion build should be repeatable: change the scene data, rebuild the video.

Hard rule: the production Remotion timeline must be driven by scene-grid rows/cards, not storyboard panels. Storyboard panels and animatic panels are review groupings only. If the render uses panels as the main timeline, it is a rough animatic and Step 10 is not complete.

## Inputs

Read:

- `02_episodes/<episode>/02_scene_grid_script.html`
- `02_episodes/<episode>/04_asset_plan.html`
- `02_episodes/<episode>/06_storyboard.html` if it exists
- `02_episodes/<episode>/07_animatic/` if it exists, for review notes only
- `02_episodes/<episode>/08_assets/`
- `01_channel_bible/08_remotion_rules.html` if it exists
- existing Remotion project files if present

## Outputs

Create/update:

```text
02_episodes/<episode>/09_remotion/
02_episodes/<episode>/09_remotion/build_notes.html
```

Recommended structure:

```text
09_remotion/
├── build_notes.html
├── scene_data/
│   ├── cards.json          # required production timeline: one row per scene-grid card
│   ├── panels.json         # optional review grouping only; never the production driver
│   └── meta.json
├── src/
├── public/
├── renders/
└── screenshots/
```

Link `build_notes.html` from the episode `index.html`.

## Workflow

### 0. Source-Of-Truth Gate

Before writing or rendering code, prove which file drives the timeline.

Production Step 10 must use:

```text
02_scene_grid_script.html -> scene_data/cards.json -> Remotion card sequences
```

Do not use this as the production driver:

```text
06_storyboard.html -> 07_animatic/ -> scene_data/panels.json -> Remotion panel sequences
```

That second chain is allowed only for Step 09 rough animatics.

Create or verify `cards.json` from the scene-grid table and record in `build_notes.html`:

```text
scene-grid row count | cards.json count | Remotion timeline driver | parity verdict
```

Required verdict:

```text
PASS: production driver is cards.json and card count matches scene-grid row count.
```

If the scene-grid has 134 rows, `cards.json` must have 134 cards and the production render must preserve those 134 timed beats. Missing assets should become card-level placeholders, not collapsed storyboard panels.

If parity cannot be proven, stop and document a blocker. Do not render and call it production.

### 1. Inspect Existing Project

If a Remotion app already exists, follow its structure. Do not create a second app unless the user wants one.

If no app exists, create a minimal Remotion project only when the user is ready to build.

Record in `build_notes.html`:

```text
project root | package manager | preview command | render command | output path | blockers
```

### 2. Register Composition

Use a Remotion `<Composition>` for the episode with explicit:

- `id`
- width/height
- fps
- `durationInFrames`
- default props / data path if needed

Duration should come from the scene-grid data when possible, not a hand-entered guess.

### 3. Convert Scene Grid To Data

Represent every scene-grid row/card as structured data:

```text
id | startFrame | durationFrames | narration | bg | overlays | animation | retentionJob | captions | audioCue
```

Prefer generated JSON/TS data over hardcoding each beat directly in JSX.

Keep data stable and boring. Do not bury important timing in component-local magic numbers.

Name the primary production data file `cards.json` unless the existing project already has a stronger established name. If another name is used, `build_notes.html` must explicitly say it is row-level scene-grid data.

Never let `panels.json` be the only imported timeline data in the production Remotion component. If `panels.json` is imported, it must be secondary metadata for grouping, labels, or review overlays.

### 4. Build Scene Components

Use Remotion timing primitives:

- `<Sequence>` for card timing
- `staticFile()` for public assets
- `<Img>` for images so renders wait for image loading
- reusable components for background, character, overlay, label, caption, and effects
- `useCurrentFrame()` / `interpolate()` for local animation
- `useVideoConfig()` for fps-aware timing when needed

Keep animations simple and readable:

- shake
- bounce
- slide
- pop
- stamp
- blink
- mouth flap
- prop exchange

Create components around production roles:

```text
SceneCard
Background
CharacterLayer
OverlayLayer
CaptionLayer
LabelStamp
SimpleFx
```

Avoid unique one-off components unless the visual beat truly needs special logic.

The main video component should map over the row-level card data:

```text
cards.map(card => <Sequence from={card.startFrame} durationInFrames={card.durationFrames}>...)
```

Allowed:

- card-level placeholders when assets are missing
- nested overlay sequences inside a card
- grouped helper components that receive a card
- optional debug display of panel grouping

Not allowed for Step 10 completion:

- one `<Sequence>` per storyboard panel when the scene grid has many rows inside that panel
- replacing 3-second scene-grid beats with 20-60 second static panel holds
- marking a panel-level animatic as the production Remotion build

### 5. Add Audio / Captions When Ready

If voiceover exists, align narration to scene-grid timings.

If voiceover does not exist, use timed text placeholders and mark audio as missing in `build_notes.html`.

Captions should come from the scene data or narration data, not be typed separately in JSX.

### 6. Check Asset Resolution

Before rendering, verify:

- required files exist
- assets are placed where the Remotion project can load them
- `staticFile()` paths match actual public paths
- SVG/PNG dimensions are sane
- missing assets are documented as blockers

Do not use native `<img>` for Remotion-rendered images when `<Img>` is available.

### 7. Render Preview

Use the repo's existing scripts if present. Otherwise use Remotion's documented render command pattern.

Do not declare the build done until a preview has been rendered or the blocker is documented.

Record:

```text
preview command | render command | output file | duration | resolution | fps | known issues
```

Also record the source-of-truth proof:

```text
timeline source | scene-grid rows | rendered card sequences | parity verdict
```

If the render is intentionally panel-level, record:

```text
render type: rough animatic
Step 10 status: not complete
reason: production card-level scene-grid timeline not implemented yet
```

### 8. Build Notes

`build_notes.html` must include:

- source script path
- source asset plan path
- data file path
- primary timeline driver, explicitly `cards.json` or equivalent row-level scene-grid data
- scene-grid row count
- Remotion card sequence count/parity verdict
- Remotion project path
- composition id
- render settings
- missing assets
- known shortcuts
- next QA step

Do not write vague language like "based on the scene grid" unless the row parity proof is present. Say exactly whether the build is:

```text
production card-level build
rough panel animatic
hybrid/debug build
```

## Completion Criteria

- Remotion composition exists or build blocker is documented.
- Scene grid is represented as row-level structured data.
- The production timeline imports row-level card data, not only storyboard panel data.
- Scene-grid row count equals card-data count, or a blocker explains the mismatch.
- Each row/card has a corresponding timed Remotion beat, even if the visual is a placeholder.
- Assets resolve from stable paths.
- Render settings are explicit.
- A preview can be opened or the exact missing dependency is listed.
- Step 11 can run visual/timing QA.
