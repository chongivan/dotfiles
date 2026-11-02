# Step 08: Style Frames

Purpose: generate or assemble representative still frames before producing the full asset set.

Use this after Step 07 creates the asset plan.

## Principle

Style frames are a visual checkpoint. They prove that the episode can look like the Channel Bible before time is spent generating every scene.

Style frames are not the full storyboard and not the full asset set. They lock visual direction, character consistency, composition, color, and production feasibility while changes are still cheap.

## Inputs

Read:

- `02_episodes/<episode>/04_asset_plan.html`
- `01_channel_bible/04_visual_style.html`
- `01_channel_bible/05_character_library.html`
- `01_channel_bible/asset_library/`
- relevant approved intake visual examples if the Bible links to them

## Outputs

Create/update:

```text
02_episodes/<episode>/05_style_frames.html
02_episodes/<episode>/08_assets/style_frames/
```

Link `05_style_frames.html` from the episode `index.html`.

## Workflow

### 1. Select Representative Frames

Pick 3-8 frames that cover:

- opening hook
- main explanation scene
- high-energy physical punchline
- real-world label moment
- emotional/reaction close-up
- ending/takeaway

Also include any scene that is visually risky:

- crowded scene
- new location
- important character expression
- important label/text composition
- first use of a new reusable asset
- scene with many overlays

Do not pick only the prettiest frames. Pick frames that prove the system works.

### 2. Define Frame Requirements

For each style frame:

```text
frame id | cards covered | purpose | visual risk tested | prompt | reused assets | new assets | approval question
```

The approval question should be specific:

```text
Does this lock the Kitty face style?
Is this background too busy?
Can the coin/paw/label overlays animate cleanly?
Does this match the Channel Bible line weight and anatomy?
```

### 3. Generate Or Assemble

Use the channel's approved visual workflow:

- image generation for full backgrounds / style frames
- existing approved characters where possible
- separate overlays when movement matters later

Do not let the style frame accidentally approve a non-reusable character redesign.

When using AI generation, keep character identity stable by reusing approved reference assets/prompts and recording the exact prompt/source image used. If identity drifts, mark the frame `needs edit` or `rejected`; do not normalize the drift into the style.

### 4. Review Against Bible

Check:

- line style
- character anatomy
- face/expression rules
- scene density
- crop/framing
- color and contrast
- background complexity
- asset separation feasibility
- character identity consistency
- text/label readability
- animation-readiness

Record each frame as:

```text
approved | needs edit | rejected
```

For every non-approved frame, record:

```text
problem | exact fix | regenerate/edit? | affects asset plan?
```

### 5. Promote Only Deliberately

If a style frame creates a reusable asset, copy/promote it to the Bible asset library only after user approval. Otherwise keep it episode-specific.

### 6. Create A Style Frame Register

In `05_style_frames.html`, include:

```text
frame id | image path | cards covered | status | approved traits | rejected traits | next action
```

Also include a short visual decision log:

```text
decision | evidence frame | applies to | canon or episode-only?
```

Only decisions explicitly approved or clearly derived from the Bible should become reusable canon.

## Completion Criteria

- `05_style_frames.html` exists and is linked.
- Representative frames are listed with approval status.
- Rejected or weak frames include exact fix notes.
- Visual risks are tested, not avoided.
- Character consistency and label readability are checked.
- Style frame prompts/source references are recorded.
- The episode visual direction is approved before full asset production.
