---
name: youtube-channel-video-system
description: Build and reuse a channel-level production system for illustrated YouTube videos. Use when creating a new YouTube channel bible, turning reference videos/art into reusable format DNA, planning a new episode from an existing channel bible, writing scene-grid scripts, auditing scripts against channel format rules, planning layered image assets and overlays, or preparing Remotion animation workflows.
---

# YouTube Channel Video System

Use this skill for repeatable illustrated YouTube production where a channel has a recognizable format, voice, visual style, character system, scene rhythm, and asset workflow.

This is the bigger successor to `youtube-illustration-video`: it is **channel-aware** first, episode-aware second.

## Golden Rule

Do not start with a one-off script. First resolve whether the channel already has a reusable **Channel Bible**.

- If the Channel Bible exists, read it and use it as the source of truth for the episode.
- If the Channel Bible is missing or incomplete, guide the user through creating it from examples.
- Every episode must be audited against the Channel Bible before asset generation or Remotion work.

## File-Based Source Of Truth

Keep persistent HTML artifacts. Chat is discussion; files are the source of truth.


## Mandatory Production Check Gates

When building or revising production Remotion scenes, run the relevant check gate before editing the scene. These gates exist because the user may ask about a missed artifact after work has already started. Treat each question as a workflow signal, not a one-off correction.

### Style Frame Gate

If an episode has `05_style_frames.html`, inspect it before generating backgrounds, drawing overlays, or implementing Remotion scenes.

- Identify the approved or soft-approved style frame for the current section/card.
- Compare the scene-grid row against the style frame and note any mismatch before producing assets.
- If the scene grid and style frame disagree, say so explicitly and choose the locked scene grid for story/timing while preserving the style frame's visual language where possible.
- Do not call a scene visually ready until it has been checked against the relevant style frame or the absence of a style frame has been noted.

### Asset Method Gate

Before creating a production scene, state which parts are generated bitmap art and which parts are controllable overlays. For the default illustrated YouTube workflow:

- Use image generation for rich full-scene backgrounds, style frames, character cutouts, and textured illustration plates when the approved style calls for hand-drawn or painterly art.
- Use SVG, transparent PNG, or Remotion primitives for elements that need precise motion, labeling, highlighting, masking, flicker, pointer movement, smoke, arrows, charts, captions, or repeatable timing.
- Do not build the entire illustrated scene as SVG unless the user explicitly asks for vector-only art or the Channel Bible says that is the house style.
- When the user asks whether the scene was made with SVG, answer by separating `background plate` from `animated overlays`, then correct the workflow if it violates the asset plan.

### Browser Visual QA Gate

When the user asks whether a scene, preview, placement, motion, or render looks correct, inspect the rendered output in a browser before answering. For local Remotion pages, use the in-app Browser unless the user explicitly requires Chrome/session state.

- Start or confirm the local preview server before browser QA.
- Open the exact composition URL, such as `http://localhost:<port>/<CompositionId>`.
- Inspect the current rendered frame/scene visually and, when useful, capture a screenshot or still frame as evidence.
- Report what is actually visible, including obvious defects, instead of inferring from source files.
- Do not say a visual issue is fixed until the browser preview or rendered still has been checked after the edit.

### Visual Evidence Response Gate

When the user says `show me what you see`, provide visual evidence instead of only describing the scene.

- Capture or reference a current browser screenshot, Remotion still, or rendered frame whenever available.
- Include the URL/composition, frame or timecode, viewport if relevant, and the specific visible facts being judged.
- Keep the report grounded in what the image shows: placement, cropping, overlap, scale, readability, motion state, missing assets, blank frames, or wrong scene.
- If a screenshot cannot be captured, say that plainly and describe the exact blocker before making any visual claim.

### User-Visible Preview Gate

When the user asks to open the browser `here`, open or navigate the in-app Browser to the exact local preview URL so the user and assistant share the same visual context.

- Prefer the in-app Browser for local Remotion previews and `file://` episode artifacts.
- Make the browser visible when the tooling supports it.
- Confirm the URL that is open and whether the page loaded, errored, or is waiting on a server.
- Do not substitute a terminal-only render, hidden automation tab, or source-code inspection when the request is to see the page in the app browser.

### Preview Defect Diagnosis Gate

When the user asks what is wrong with a preview, run a structured visual defect pass before answering.

Check, at minimum:

- wrong scene, stale render, blank frame, missing asset, or incorrect source of truth
- layout, cropping, safe margins, scale, and camera framing
- text readability, spelling, label placement, and contrast
- overlay depth/order, opacity, alignment, masking, and whether animated elements match the scene-grid `animation` column
- distracting flicker, warped generated art, identity drift, or unintended motion
- caption/voiceover timing if audio or captions are already wired

Answer with the most important visible defect first, then the likely fix.

### On-Screen Text Placement Gate

When a scene contains a sign, label, caption, title, price tag, chart label, or other text-as-object, verify the placement visually before calling it done.

- Check optical alignment, not only numeric centering. Text should look centered or intentionally placed inside its container from the viewer's perspective.
- Check safe margins, cropping, contrast, font weight, spacing, and whether the text follows the angle/shape of the object it belongs to.
- For multi-line labels, check the group as a single visual block and also check each line's baseline/center relationship.
- If the user names a specific text element, inspect that element first and answer directly before discussing other issues.

### Direct Visual Verdict Gate

When the user asks `is it proper`, `does it look right`, `is this okay`, or similar, give a direct verdict before explanation.

- Use `Yes`, `No`, or `Not yet` as the first meaningful word.
- Judge against the relevant source of truth: scene grid, style frame, Channel Bible, asset plan, safe area, readability, and visible composition.
- If the answer is no, name the visible reason and the next concrete adjustment.
- Do not soften an obvious visual defect with vague language like `probably`, `seems fine`, or `acceptable enough`.

### Centering Verification Gate

When the user asks whether something is centered, do not rely on a casual glance.

- Identify the container or visual reference the element should be centered within.
- Check both mathematical centering and optical centering; for typography, the optical result may need small x/y offsets.
- If the user challenges the answer or the element is close, use a screenshot, still frame, crop, guide lines, bounding boxes, or pixel measurements before answering again.
- Report directionally: `too far left/right/up/down`, `centered horizontally but not vertically`, or `optically centered despite unequal margins`.

### Voiceover Production Gate

Do not treat an illustrated video scene as production-complete until the narration layer has been considered.

- After the scene-grid script is locked, identify the intended voiceover source: recorded human, approved TTS voice, scratch VO, or missing.
- For each implemented card/sequence, confirm whether voiceover exists, is intentionally deferred, or should be generated next.
- Wire generated/recorded voiceover into Remotion at the card/sequence level when the scene is being previewed with final-ish timing.
- Check voiceover duration against the card duration and adjust timing only through the scene-grid/card data unless the user explicitly requests a temporary preview tweak.
- During preview QA, check audio presence, intelligibility, clipping, silence, and caption/voice timing.

### TTS Voice Preflight Gate

Before generating TTS narration, check whether the channel, episode, or requested TTS skill already has an approved custom voice or reference voice.

- Inspect the relevant TTS skill instructions for expected reference paths, model/runtime setup, and output conventions.
- Check project-local voice/reference folders and the Channel Bible voice examples before using a generic voice.
- Use only voices the user owns, supplied, approved, or explicitly asked to clone; do not infer permission from random audio files.
- Preserve the chosen voice identity across cards and episodes by recording the reference file, voice ID/profile, settings, seed if applicable, and output path.
- If no approved custom voice exists, say so before generating and use a clearly labeled scratch voice only if the user accepts or urgency requires a temporary preview.

### Project Voice Asset Discovery Gate

When the user remembers an existing cloned voice or reference voice, search the current channel/project before generating or copying anything new.

- Check likely project-local locations such as `00_channel_intake/02_voice_examples/`, `01_channel_bible/asset_library/`, episode `08_assets/`, project `.tts/`, and documented voice notes.
- Use `rg --files` or equivalent fast file search for audio/reference extensions and voice-related names.
- Treat folders named `old`, `archive`, `deprecated`, `rejected`, or `superseded` as off-limits unless the user explicitly asks to inspect or restore from them.
- Copy voice references into the current project only when needed, preserving the original file and documenting source path, destination path, and why it was chosen.
- Prefer the newest approved/current voice reference over older experiments.

### Generated Output Reuse Gate

Before generating images, audio, captions, renders, or derived scene data, check whether a usable output already exists.

- If the output exists and matches the current source of truth, reuse it instead of regenerating.
- If the output exists but may be stale, mark it as stale or superseded; do not delete or overwrite it without explicit user instruction.
- Keep partial generated outputs when the user says to leave them, even if the batch was stopped early.
- For regenerated assets, write a new versioned filename or document why an overwrite is safe and requested.
- Record provenance for generated assets: prompt/source text, generation tool/model if known, date, source path, and production destination.

### Animation Element Extraction Gate

Before implementing a card/sequence, identify exactly which elements move and which stay baked into the background.

- Read the current scene-grid row's `background image`, `overlays`, and `animation` columns.
- List the moving elements, static overlays, background plate, camera move, caption/text behavior, and audio cues for that card.
- Animate only the elements required by the scene grid, retention job, or style-frame direction; avoid adding extra motion that competes with the narration.
- Prefer separate SVG/PNG/Remotion layers for animated elements, and keep non-moving illustration detail in the generated bitmap background.
- If the user asks which elements must animate, answer with the element list first, then the implementation plan.

## Production Source-Of-Truth Rule

For Remotion production, the locked `02_scene_grid_script.html` is the operational source of truth.

- Each scene-grid row/card is one timed production beat.
- Step 10 must build the production Remotion timeline from the scene-grid row data, usually `09_remotion/scene_data/cards.json`.
- `06_storyboard.html`, `07_animatic/`, and `panels.json` may group cards for review, composition, or rough animatic timing, but they must not replace the scene-grid as the production render driver.
- If a render is driven by storyboard panels instead of scene-grid rows, label it clearly as a rough animatic, keep it in the animatic/checkpoint category, and do not call Step 10 complete.
- If the scene grid has 134 rows, the production Remotion build must preserve 134 card-level timed beats, even when many beats temporarily render placeholder visuals.

Recommended channel structure:

```text
channel/
├── index.html
├── 00_channel_intake/
│   ├── index.html
│   ├── 00_intake_brief.html
│   ├── 00_inbox/
│   ├── 01_reference_videos/
│   ├── 02_voice_examples/
│   ├── 03_visual_examples/
│   ├── 04_character_examples/
│   ├── 05_production_examples/
│   ├── 06_user_notes/
│   ├── 07_asset_library/          # staging/review assets, approvals, rejections, superseded history
│   └── 99_analysis_outputs/
├── 01_channel_bible/
│   ├── index.html
│   ├── 01_channel_positioning.html
│   ├── 02_format_dna.html
│   ├── 03_narration_voice.html
│   ├── 04_visual_style.html
│   ├── 05_character_library.html
│   ├── 06_scene_grid_rules.html
│   ├── 07_asset_overlay_rules.html
│   ├── 08_remotion_rules.html
│   ├── 09_quality_audit.html
│   └── asset_library/             # approved reusable channel canon
└── 02_episodes/
    └── vid001-topic/
        ├── index.html
        ├── 00_brief.html
        ├── 01_reference_delta.html
        ├── 02_scene_grid_script.html
        ├── 03_format_audit.html
        ├── 04_asset_plan.html
        ├── 05_style_frames.html
        ├── 06_storyboard.html
        ├── 07_animatic/
        ├── 08_assets/
        └── 09_remotion/
```

When creating human-facing artifacts, use HTML and link every artifact from the nearest relevant `index.html`.

## Execution Sequence

Start every request by running Step 00.

| Step | File | Purpose |
|---|---|---|
| 00 | `steps/00-resolve-channel-state.md` | Decide whether channel bible exists and what phase is next |
| 01 | `steps/01-channel-intake.md` | Ask for and organize examples/resources into a clean intake structure |
| 02 | `steps/02-reference-format-ingest.md` | Extract format DNA from video/transcript/art references |
| 03 | `steps/03-create-channel-bible.md` | Create missing channel-level docs from analyzed references |
| 04 | `steps/04-episode-brief.md` | Define topic, promise, target duration, and constraints |
| 05 | `steps/05-scene-grid-script.md` | Write a timed scene-grid script, not paragraph narration |
| 06 | `steps/06-format-audit.md` | Audit the script against the channel bible / format DNA |
| 07 | `steps/07-asset-overlay-plan.md` | Decide backgrounds, overlays, reusable assets, and transparency workflow |
| 08 | `steps/08-style-frames.md` | Generate or plan representative visual frames |
| 09 | `steps/09-storyboard-animatic.md` | Build storyboard and animatic checkpoints |
| 10 | `steps/10-remotion-build.md` | Build Remotion sequences from the scene grid |
| 11 | `steps/11-preview-qa.md` | Preview, inspect retention risks, and revise |

Only read the step file needed for the current phase. Load references only when that step asks for them.

## Core Concepts

### Channel Bible

The reusable operating manual for one channel. It contains the channel's format, voice, art style, character system, scene rhythm, asset rules, and QA rules.

### Asset Library

Use a two-stage asset library:

```text
00_channel_intake/07_asset_library/      # staging, review, rejected memory
01_channel_bible/asset_library/          # approved reusable channel canon
02_episodes/<episode>/08_assets/         # episode-specific production assets
```

Approval happens during intake. Approved reusable assets are promoted/copied into the Channel Bible. Rejected and superseded assets stay in intake as anti-slop memory. Episode-specific assets stay in the episode unless they become reusable.

### Format DNA

The distilled pattern that makes the reference videos work. This is generalized from examples, not copied from a single episode.

Format DNA should include:

- immediate promise / hook rule
- simple object system
- narration grammar / voice pattern
- real labels as anchors
- repeated cause/effect structure
- escalation ladder
- punchline cadence
- moral sting / payoff shape
- visual beat timing
- asset layering rules
- anti-cringe / avoid list

### Scene-Grid Script

A production table where each row is a tiny video beat. It combines script, shot list, asset plan, and animation plan.

Required columns:

```text
time | narration | background image | overlays | animation | retention job
```

For fast illustrated explainers, default to 3-second cards and use 4-6 seconds for exchanges, diagrams, or multi-object punchlines.

The scene-grid is not just planning prose. It is the timeline contract for Step 10. Storyboards and animatics can summarize or group rows, but production Remotion must return to the row-level scene grid.

## Channel State Rule

Before doing episode work, check:

1. Does `01_channel_bible/index.html` exist?
2. Do required bible files exist?
3. Are `02_format_dna.html`, `03_narration_voice.html`, `04_visual_style.html`, `06_scene_grid_rules.html`, and `07_asset_overlay_rules.html` usable?
4. Does the episode folder already exist?
5. What is the earliest missing episode phase?

If the channel bible is missing, create/use `00_channel_intake/`, ask the user for reference videos/transcripts/art examples, optionally organize/rename files with approval, then create the bible.

Read `references/channel-bible-schema.md` when deciding whether a channel is ready.

## Output Checkpoints

After each step, give a short checkpoint:

```text
Step [N] checkpoint:
- File created/updated:
- Decision made:
- Next step:
```

## Relationship To Other Skills

- Use `youtube-transcript` for YouTube reference transcripts when URLs are provided.
- Use `watch-video` or `yt-dlp` for TikTok/local video references when transcripts/captions are needed.
- Use `imagegen` for generated backgrounds, cutouts, character variants, transparent/chroma-key overlays, and style frames.
- Use `ch-character` only when the channel's character style explicitly matches that skill.
- Use `tts-chatterbox` when producing narration audio after script lock.
