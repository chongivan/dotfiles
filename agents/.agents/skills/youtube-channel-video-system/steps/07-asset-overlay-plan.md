# Step 07: Asset Overlay Plan

Purpose: turn the audited scene grid into a practical asset-generation and layering plan.

Use this only after Step 06 says the script is ready for asset planning or after required script fixes are applied.

## Principle

Generate the fewest assets that still give enough movement. Bake stable scene context into backgrounds; separate anything that must move, appear, disappear, swap, shake, bounce, point, blink, or get reused.

The asset plan is a production map, not an image prompt dump. It should tell the next agent exactly what to generate, what to reuse, how layers stack, and why each separated overlay exists.

## Inputs

Read:

- `02_episodes/<episode>/02_scene_grid_script.html`
- `02_episodes/<episode>/03_format_audit.html`
- `01_channel_bible/04_visual_style.html`
- `01_channel_bible/05_character_library.html`
- `01_channel_bible/07_asset_overlay_rules.html` if it exists
- `01_channel_bible/asset_library/`

## Outputs

Create/update:

```text
02_episodes/<episode>/04_asset_plan.html
02_episodes/<episode>/08_assets/
```

Recommended asset folders:

```text
08_assets/
├── backgrounds/
├── characters/
├── props/
├── overlays/
├── text_labels/
├── fx/
├── style_frames/
├── rejected/
└── source_prompts/
```

Link `04_asset_plan.html` from the episode `index.html`.

## Asset Types

Use these labels:

```text
BG = baked background / full scene image
CH = character
OL = overlay / movable element
PROP = static prop
TEXT = generated or Remotion text label
FX = effect overlay
REF = reused Bible asset
```

## Workflow

### 1. Group Rows Into Asset Sets

Do not generate one full image per row by default. Group adjacent cards that share a scene.

For each group:

```text
cards | duration | background | reusable assets | new assets | overlays | animation intent
```

Name each group with a stable id:

```text
scene_001_ai_machine_room
scene_002_chip_shop
scene_003_electricity_bill
```

### 2. Decide What Is Baked vs Separate

Bake into background:

- room, street, store, chart wall, crowd that does not move
- static furniture
- non-moving far background characters

Separate as overlays:

- mouths / eyes / expressions that change
- paws, coins, labels, arrows
- props exchanged between characters
- objects that bounce, shake, fall, pop, stamp, glow, or get reused

If an element moves independently, changes timing, changes expression, or must be reused later, separate it.

### 3. Define Layer Order And Anchors

For each scene group, include:

```text
layer | asset id | z-order | anchor point | cards used | motion
```

Use predictable z-order:

```text
BG -> background extras -> characters -> props -> overlays -> text labels -> FX
```

For moving overlays, define anchor intent:

```text
center | hand | mouth | eye | object center | label corner | custom x/y
```

### 4. Create Generation Prompts

For every new asset, include:

```text
asset id | type | scene group | cards used | prompt | negative prompt | background requirement | transparency/chroma notes | size/aspect | reuse status
```

Prefer plain transparent PNG when supported. If not reliable, request a flat chroma-key background with a color not used in the asset and plan removal later.

For background images, prompts should include the whole scene context.

For overlays, prompts should isolate only the movable part and avoid accidental background/body duplication.

### 5. Track Reuse Before Generating

Check the Bible asset library first:

- approved characters
- approved props
- approved overlays
- approved style frames

Only generate a new asset when the current library cannot cover the beat.

### 6. Plan Asset States

If an object changes, do not hide that in animation notes. List states:

```text
asset id | state 1 | state 2 | swap timing | notes
```

Examples:

- mouth closed / mouth open
- coin in paw / coin flying / coin in machine
- happy face / panic face
- label hidden / label stamped

### 7. Mark Approval Gates

Generated assets are not automatically canon.

Use:

```text
episode_only | candidate_for_bible | rejected | needs_regen
```

For `candidate_for_bible`, record why it might be reusable and what user approval is still needed.

### 8. Build The Generation Queue

End the plan with an ordered queue:

```text
order | asset id | reason first/next | dependency | review checkpoint
```

Generate in this order:

1. reusable/approved character variants needed across many scenes
2. style-critical backgrounds
3. recurring props
4. moving overlays
5. one-off FX/text

This prevents wasting time on tiny overlays before the main visual direction is approved.

## Completion Criteria

- `04_asset_plan.html` exists and is linked.
- Every scene-grid row maps to a background and any needed overlays.
- Every moving element is named.
- Layer order and anchor intent are defined for overlays.
- Reused Bible assets are identified.
- New generation prompts are ready.
- Asset states and generation order are clear.
- Step 08 can create style frames or representative assets without guessing.
