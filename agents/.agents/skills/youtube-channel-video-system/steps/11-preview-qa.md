# Step 11: Preview QA

Purpose: inspect the rendered preview for retention, clarity, visual correctness, audio sync, and production defects before final export.

Use this after Step 10 has a preview render or playable Remotion preview.

## Principle

QA is not just "does it render." It checks whether the video still obeys the Channel Bible after timing, assets, animation, voice, and captions are combined.

Watch like a first-time viewer, not like the person who built it. Scrubbing is useful for technical checks, but pacing and retention require normal-speed playback.

## Inputs

Read:

- `02_episodes/<episode>/02_scene_grid_script.html`
- `02_episodes/<episode>/03_format_audit.html`
- `02_episodes/<episode>/04_asset_plan.html`
- `02_episodes/<episode>/09_remotion/build_notes.html`
- preview video or local Remotion preview URL
- `01_channel_bible/09_quality_audit.html` if it exists

## Outputs

Create/update:

```text
02_episodes/<episode>/10_preview_qa.html
```

Optionally create:

```text
02_episodes/<episode>/09_remotion/renders/
02_episodes/<episode>/09_remotion/screenshots/
```

Link `10_preview_qa.html` from the episode `index.html`.

## Workflow

### 0. Source-Of-Truth Parity Check

Before judging visual quality, verify that the preview is the correct kind of render.

Check:

- Does `09_remotion/scene_data/cards.json` exist?
- Does its row count match `02_scene_grid_script.html`?
- Does the main Remotion video component import row-level card data as the primary timeline driver?
- Are `<Sequence>` blocks created from cards, not only storyboard panels?
- Does `build_notes.html` state the timeline source and parity verdict?

If the scene-grid says each row is a sequence but the render is driven by `panels.json`, mark this as a blocker:

```text
BLOCKER: render is panel-level animatic, not production scene-grid implementation.
```

Do not let a technically valid 8-minute render pass Step 11 if it collapses the scene-grid rhythm into long storyboard-panel holds.

### 1. Technical Render Check

Verify:

- video is not blank
- all images load
- overlays appear at intended times
- no text is clipped
- no unexpected black/transparent backgrounds
- no missing fonts/assets
- export duration matches expected runtime
- frame size, fps, and duration match `build_notes.html`
- no flicker, blank frame, late-loading image, or unexpected crop
- preview and render do not differ in obvious ways

Capture screenshots for risky moments:

```text
first frame | hook payoff | label-heavy frame | crowded frame | ending frame
```

### 2. Timing / Retention Check

Watch the whole preview once at 1x speed with no fixing during playback. Then watch the first 30 seconds again carefully.

Mark:

- promise appears fast enough
- no dead air
- no static stretch without motion
- visual changes match scene-grid rhythm
- punchlines land visually
- labels appear after setup
- no long explanation without a new visual event
- no confusing scene transition

Record notes by timecode:

```text
timecode | retention issue | likely cause | exact fix
```

### 3. Audio / Caption Check

If audio exists:

- voiceover sync
- cuts do not interrupt words
- captions match narration
- sound effects do not bury voice
- music does not compete with narration
- volume is consistent across sections
- mouth/flap or expression timing is not distractingly wrong

If audio is missing, mark it as a blocker for final export but not for visual QA.

Captions must be readable on the intended output size. If captions are auto-generated or imported, check them manually.

### 4. Bible Compliance Check

Re-check:

- format
- voice
- visual style
- character identity
- asset layering
- ending / takeaway

Also check the episode still obeys the prior gates:

- format audit verdict
- asset plan layer logic
- style-frame approvals
- storyboard/animatic timing decisions

### 5. Create Fix List

Use:

```text
timecode | issue | severity | fix owner/file | exact fix | status
```

Severity:

```text
blocker | fix | polish | accepted
```

Use `blocker` for anything that would make the video misleading, broken, unreadable, off-brand, or impossible to publish.

Use `fix` for quality issues that harm clarity or retention.

Use `polish` only when the video already works.

### 6. Publish Readiness Check

Before final export, verify:

- final render path exists
- intended aspect ratio/platform is correct
- thumbnail/title promise still matches the first 30 seconds
- captions/subtitles are available or explicitly skipped
- description/chapter needs are noted if relevant
- final export settings are recorded
- remaining accepted flaws are documented

### 7. Iterate

Apply fixes to the source file that owns the problem:

- script issue -> `02_scene_grid_script.html`
- asset issue -> `04_asset_plan.html` or asset file
- timing/code issue -> Remotion files
- voice issue -> narration/audio files

Re-render after meaningful fixes.

### 8. Promote Lessons Back

If QA reveals a reusable rule, update or flag the right channel-level file:

```text
new voice rule -> 01_channel_bible/03_narration_voice.html
new visual rule -> 01_channel_bible/04_visual_style.html
new asset rule -> 01_channel_bible/07_asset_overlay_rules.html
new quality rule -> 01_channel_bible/09_quality_audit.html
```

Do not silently change canon. Record what changed and why.

## Completion Criteria

- `10_preview_qa.html` exists and is linked.
- Preview has been watched or blocker is documented.
- Technical render, retention, audio/caption, Bible compliance, and publish-readiness checks are all represented.
- Timecoded fix list exists.
- Blockers are fixed or explicitly accepted.
- Final render/export path is recorded.
- Lessons that should affect future episodes are promoted back to the Channel Bible or intake taste memory.
