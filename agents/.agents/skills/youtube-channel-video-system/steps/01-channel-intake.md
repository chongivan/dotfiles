# Step 01: Channel Intake

Purpose: guide the user to provide the examples/resources needed to build a Channel Bible.

Use this when Step 00 classifies the channel as `empty` or `partial`, or when the user wants to start a new channel format from references.

## Principle

Do not ask for everything in chat. Create an intake folder structure first, then tell the user exactly what to place there or provide as links.

The folder structure separates:

- messy incoming dumps from curated references
- reference material from user-created channel assets
- raw examples from analyzed outputs
- approved decisions from experiments/rejections
- channel-level reusable library from episode-specific production files

## Intake Folder Structure

Create this at the channel root:

```text
00_channel_intake/
├── index.html
├── 00_intake_brief.html
├── 00_inbox/
│   ├── links.html
│   └── files/
├── 01_reference_videos/
│   ├── links.html
│   ├── transcripts/
│   │   ├── raw/
│   │   └── cleaned/
│   ├── captions/
│   ├── metadata/
│   ├── downloads/
│   └── frames/
├── 02_voice_examples/
│   ├── transcripts/
│   ├── liked_lines.html
│   └── avoid_lines.html
├── 03_visual_examples/
│   ├── _raw/
│   ├── style_base/
│   ├── expressions/
│   ├── camera_angles/
│   ├── scene_composition/
│   ├── backgrounds/
│   ├── thumbnails/
│   └── contact_sheets/
├── 04_character_examples/
│   ├── reference/
│   ├── poses/
│   ├── expressions/
│   ├── props/
│   └── character_decisions.html
├── 05_production_examples/
│   ├── production_workflow.html
│   ├── animation_examples/
│   ├── scene_grids/
│   ├── asset_plans/
│   ├── remotion_examples/
│   └── edit_notes/
├── 06_user_notes/
│   ├── likes.html
│   ├── dislikes.html
│   ├── taste_decisions.html
│   ├── channel_ideas.html
│   └── open_questions.html
├── 07_asset_library/
│   ├── index.html
│   ├── asset_register.html
│   ├── pending_review/
│   │   ├── characters/
│   │   ├── backgrounds/
│   │   ├── props/
│   │   ├── overlays/
│   │   └── style_frames/
│   ├── approved/
│   │   ├── characters/
│   │   ├── backgrounds/
│   │   ├── props/
│   │   ├── overlays/
│   │   └── style_frames/
│   ├── rejected/
│   │   ├── characters/
│   │   ├── backgrounds/
│   │   ├── props/
│   │   ├── overlays/
│   │   └── style_frames/
│   ├── superseded/
│   ├── contact_sheets/
│   ├── approved_gallery.html
│   ├── rejected_gallery.html
│   ├── asset_iteration_log.html
│   └── asset_rules.html
└── 99_analysis_outputs/
    ├── source_inventory.html
    ├── reference_ingest.html
    ├── format_dna_draft.html
    ├── visual_style_draft.html
    ├── file_organization_plan.html
    ├── file_rename_log.html
    └── channel_bible_gap_report.html
```

## What To Ask The User For

Ask for the smallest useful set first. The user may paste links in chat, point to existing folders, or dump files into `00_channel_intake/00_inbox/files/`.

1. 3-5 reference videos or channels they want to feel like.
2. 1-3 voice/transcript examples where the language feels right, plus any lines that feel wrong/cringe.
3. 10-30 visual examples for characters, expressions, backgrounds, or thumbnails.
4. Any mascot/host examples, including approved designs, failed attempts, and expression references.
5. Desired production method: scene-grid, Remotion, background-per-beat, transparent overlays, chroma-key overlays, SVG layers, or other.
6. Any generated assets the user already approved, rejected, or wants reviewed.

If the user already provided materials in chat or existing folders, ingest those instead of asking again.

### Minimum Viable Intake

Do not block the user with a giant checklist. Minimum viable intake is enough to start analysis:

- 3 strong reference videos/channels
- 1 voice sample that feels right
- 1 avoid sample or explicit dislike
- 10 visual examples
- 1 note describing how the video will be produced

Everything else can become a gap in `channel_bible_gap_report.html`.

## Incoming Inbox Workflow

Use `00_inbox/` as the first landing zone when files are messy.

1. Put pasted links in `00_inbox/links.html`.
2. Put copied/downloaded user files in `00_inbox/files/` unless they already belong in a clear section.
3. Create `99_analysis_outputs/source_inventory.html` before moving anything.
4. Inventory each item with:

```text
source | current path or URL | type | likely category | reason | confidence | needs user decision
```

Do not hide uncertainty. If a screenshot might be an expression reference or a mascot reference, mark it for user review.

## Intake Brief

Create `00_channel_intake/00_intake_brief.html` with:

- channel working name
- channel idea
- target audience
- topics / niches
- references requested
- references already received
- missing references
- production method received or missing
- approval/rejection examples received
- next user action

The brief should be a practical dashboard, not a prose essay.

## Link Indexes

Create `00_channel_intake/index.html` and link:

- intake brief
- reference links
- visual example folders
- asset library
- source inventory
- organization / rename plan when present
- analysis outputs

Also link `00_channel_intake/index.html` from the channel root `index.html`.

Every human-facing artifact created by this step must be HTML and linked from `00_channel_intake/index.html`.

## Reference Video / Transcript Intake

For each reference URL, record the URL, platform, title/channel if known, why the user provided it, and which files were extracted.

Preferred layout:

```text
01_reference_videos/
├── links.html
├── transcripts/
│   ├── raw/ref_video_001_source-title.txt
│   └── cleaned/ref_video_001_source-title.txt
├── captions/ref_video_001_source-title.vtt
├── metadata/ref_video_001_source-title.json
├── downloads/ref_video_001_source-title/source.mp4
└── frames/ref_video_001_source-title/
```

Use `youtube-transcript` for YouTube transcript extraction. Use `watch-video` or `yt-dlp` for TikTok, local files, and non-YouTube video references.

Do not use browser cookies or authenticated downloads unless the user explicitly approves. Prefer no-cookie transcript/caption/metadata extraction first.

## Voice / Taste Intake

Voice is not only "tone"; it includes grammar, noun choices, pacing, and what the user calls cringe.

Capture:

- `02_voice_examples/transcripts/`: source examples.
- `02_voice_examples/liked_lines.html`: lines the user likes and why.
- `02_voice_examples/avoid_lines.html`: lines the user rejects and why.
- `06_user_notes/taste_decisions.html`: durable taste rules such as "use real concrete nouns" or "avoid random metaphor soup."

When a user corrects a phrase, preserve the correction. These corrections often matter more than the first prompt.

## Visual / Character Intake

Visual examples can overlap. An image in `expressions/` can still teach the base art style. Do not assume folders are mutually exclusive.

Use:

- `03_visual_examples/style_base/` for general art-style DNA.
- `03_visual_examples/expressions/` for face/expression systems.
- `03_visual_examples/camera_angles/` for facing direction, staging, and crop.
- `03_visual_examples/scene_composition/` for full scene layout and depth rules.
- `03_visual_examples/contact_sheets/` for quick review sheets after organization.

Character examples define the recurring character system and reference decisions.

- `04_character_examples/reference/`: external inspiration.
- `04_character_examples/character_decisions.html`: approved anatomy, face rules, markings, props, and explicit rejects.

Generated character images still go through the universal asset approval workflow in `07_asset_library/`, with `asset_type=character`.

Offer to create contact sheets for visual folders after renaming/organization.

## Asset Library Intake

Create `07_asset_library/` during intake. This is the staging/review/learning library for all generated or collected reusable assets.

This library handles:

- characters
- backgrounds
- props
- overlays
- style frames
- rejected / superseded versions

The definitive architecture is two-stage:

```text
00_channel_intake/07_asset_library/      # staging, review, learning, rejected memory
01_channel_bible/asset_library/          # approved reusable canon after bible creation
02_episodes/<episode>/08_assets/         # episode-specific production assets
```

Rules:

- Approval happens in intake.
- Canon lives in the Channel Bible.
- Episode-specific assets stay in the episode folder unless promoted.
- Rejected and superseded assets stay in intake as evidence and anti-slop memory.
- Approved intake assets are copied/promoted into the Channel Bible asset library when the bible is created.

### Asset Approval Gallery Workflow

When the user approves or rejects generated images, update `07_asset_library/` immediately.

Use these statuses:

```text
generated | pending_review | approved | rejected | superseded | production_ready
```

Rules:

- Never delete rejected assets. Keep them because they document what not to repeat.
- If a new image replaces an approved one, move/copy the old one to `superseded/` and record the replacement.
- `approved` means the user likes the look.
- `production_ready` means the asset is technically usable in the video pipeline.
- Approved assets become usable canon only after they are promoted/copied into `01_channel_bible/asset_library/`.
- Rejected assets become negative guidance. They should not appear in normal reusable asset pickers.
- If approval happened in chat, preserve the user's wording as evidence.

Each approved/rejected gallery card should include:

```text
thumbnail | asset id | asset type | status | file path | prompt/edit instruction | source/reference | what user liked | what user disliked | locked rule learned | approved use case | do-not-use warning | technical readiness | version lineage | date
```

Use these asset types:

```text
character | background | prop | overlay | style_frame
```

Example approved note:

```text
Asset: character_001_kitty-base.png
Type: character
Status: approved
Use for: default Kitty host body
Why approved: cute face, good markings, thick wobbly outline, no legs
Locked rules: no black arms, paw blobs, graduate hat allowed, pointer stick allowed
```

Example rejected note:

```text
Asset: character_004_kitty-stick-arms.png
Type: character
Status: rejected
Problem: arms too thin and anatomy does not match channel rules
Do not repeat: no stick-thin arms on Kitty
Correction: use cute paw blobs / back-of-paws
```

Example production-readiness note:

```text
Asset: prop_001_coin.png
Type: prop
Status: approved, not production_ready
Reason: user likes the coin design, but it has no transparent/chroma-key background yet
Next action: create transparent overlay version
```

`asset_iteration_log.html` should be a table with:

```text
date | asset id | asset type | source path | prompt/edit instruction | user reaction | decision | rule learned | technical readiness | replacement asset
```

## Production Method Intake

Create `05_production_examples/production_workflow.html` and capture how the user expects videos to be made.

At minimum, record:

- target runtime
- average beat length
- whether each beat gets a new background image
- what becomes an overlay layer
- whether overlays need transparency, chroma key, or SVG
- how often elements animate
- default scene-grid columns
- renderer/tooling such as Remotion
- animation examples or reference frames showing desired movement patterns

For fast illustrated explainers, capture whether the intended unit is a 3-5 second scene card with background, overlays, animation notes, and retention job.

## Optional File Organization / Rename Workflow

Users often provide files with names like screenshots, downloads, and screen recordings. Offer to organize them before analysis.

Do not rename or move files without user approval.

### 1. Scan

Scan `00_channel_intake/` and any user-mentioned existing example folders for:

- files at the wrong level
- generic names such as `Screenshot...`, `Untitled.png`, `download.mp4`
- duplicate-looking files
- videos without transcript/metadata folders
- visual examples that are not categorized
- generated character attempts without approved/rejected state
- user notes in chat that should become durable HTML docs

### 2. Propose Rename Plan

Create `00_channel_intake/99_analysis_outputs/file_organization_plan.html` with a table:

```text
current path | proposed path | copy or move | reason | confidence | needs user review
```

Examples:

```text
Screenshot 2026-05-21 at 8.47.44 PM.jpg
→ 03_visual_examples/expressions/ch_expr_001_goofy-grin-reference.jpg

YTDown_abc123.mp4
→ 01_reference_videos/downloads/ref_video_001_ai-bubble-example/source.mp4

Untitled.png
→ 07_asset_library/approved/characters/character_001_kitty-base.png
```

### 3. Ask For Approval

Ask the user whether to apply the rename/move plan.

If the plan has uncertain items, ask only about the uncertain group and auto-apply nothing until approved.

### 4. Apply

After approval:

- move/rename files
- copy instead of move when source is outside the channel folder or when preserving originals is safer
- preserve file extensions
- avoid overwriting existing files
- create version suffixes if needed: `-v2`, `-v3`
- generate/update contact sheets for visual folders when useful

### 5. Log

Create `00_channel_intake/99_analysis_outputs/file_rename_log.html` with:

- timestamp
- original path
- new path
- reason
- copy or move
- skipped files
- unresolved files

## Naming Rules

Use stable, descriptive names:

```text
ref_video_001_channel-title_video-topic/
voice_001_source-topic.txt
ch_style_001_base-angry-closeup.png
ch_expr_001_goofy-grin.png
character_001_mascot-base.png
bg_001_office-lab.png
prop_001_coin.png
```

For downloaded reference videos:

```text
01_reference_videos/downloads/
└── ref_video_001_<source>_<video-id>/
    ├── source.mp4
    ├── metadata.json
    ├── transcript_raw.txt
    ├── transcript_cleaned.txt
    ├── captions.vtt
    └── frames/
```

## Completion Criteria

- `00_channel_intake/` exists.
- `00_channel_intake/index.html` exists and is linked from channel root.
- `00_intake_brief.html` exists.
- `99_analysis_outputs/source_inventory.html` exists when existing files/links were provided.
- `05_production_examples/production_workflow.html` exists or the gap is listed.
- User has clear instructions for what to provide next.
- Existing materials are referenced instead of duplicated when possible.
- If files were renamed/moved, `file_rename_log.html` exists.
- If visual files were organized, contact sheets exist or the reason they were skipped is recorded.
