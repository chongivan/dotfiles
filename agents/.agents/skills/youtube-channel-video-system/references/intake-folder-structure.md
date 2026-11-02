# Intake Folder Structure

This is the standard folder structure for collecting examples before a Channel Bible exists.

## Structure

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

## Why This Shape

- `00_inbox/`: safe messy landing zone for links, screenshots, downloads, and user dumps.
- `01_reference_videos/`: proof from successful content and direct transcript/video analysis.
- `02_voice_examples/`: language and narration feel, separated from visuals.
- `03_visual_examples/`: art direction, backgrounds, expressions, thumbnails, camera/framing, and contact sheets.
- `04_character_examples/`: recurring mascot/host/character reference material and character decisions.
- `05_production_examples/`: workflow examples such as scene grids, asset plans, Remotion snippets.
- `06_user_notes/`: user taste, dislikes, and strategic direction.
- `07_asset_library/`: staging/review library for generated characters, backgrounds, props, overlays, style frames, approvals, rejections, and superseded versions.
- `99_analysis_outputs/`: AI-created analysis artifacts that will later become the Channel Bible.

## Intake Workflow

Use this flow when a channel has no clean bible yet:

1. Create the folder structure and indexes.
2. Ask the user to paste links or drop files into `00_inbox/`.
3. Create `99_analysis_outputs/source_inventory.html`.
4. Propose file organization in `file_organization_plan.html`.
5. Ask before copying, moving, or renaming anything.
6. Apply only approved changes.
7. Create `file_rename_log.html`.
8. Put generated/reviewable assets into `07_asset_library/` with status metadata.
9. Generate contact sheets for organized visual folders and asset folders when useful.
10. Update `00_intake_brief.html` with what exists, what is missing, and the next action.

Minimum viable intake:

- 3 strong reference videos/channels
- 1 voice sample that feels right
- 1 avoid sample or explicit dislike
- 10 visual examples
- 1 production-method note

Everything else can be listed as a gap.

## Naming Rules

Use numbered, descriptive names:

```text
ref_video_001_source-topic/
voice_001_money-laundering.txt
ch_style_001_angry-closeup.png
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

## Rename / Organization Workflow

The skill should offer to organize intake files when names are generic or files are uncategorized.

Never rename or move user-provided files without approval. Prefer copying when the source lives outside the channel folder or when preserving the original is safer.

Create a proposed plan first:

```text
00_channel_intake/99_analysis_outputs/file_organization_plan.html
```

Then, after approval, create a log:

```text
00_channel_intake/99_analysis_outputs/file_rename_log.html
```

Use a table with:

```text
current path | proposed path | copy or move | reason | confidence | final action
```

## Platform Notes

- Use YouTube transcript extraction for YouTube references.
- Use video/caption tooling for TikTok, local videos, and platforms without direct transcripts.
- Do not use browser cookies or authenticated downloads unless the user explicitly approves.
- Preserve both raw captions/transcripts and cleaned transcripts when possible.

## Two-Stage Asset Library

Use a two-library system:

```text
00_channel_intake/07_asset_library/      # staging, review, learning, rejected memory
01_channel_bible/asset_library/          # approved reusable canon after bible creation
02_episodes/<episode>/08_assets/         # episode-specific production assets
```

Meaning:

- `00_channel_intake/07_asset_library/`: provisional assets, approval/rejection decisions, superseded history, and anti-slop memory.
- `01_channel_bible/asset_library/`: approved reusable canon for the channel.
- `02_episodes/<episode>/08_assets/`: assets only needed by one episode.

Promotion rule:

- Approval happens in intake.
- Canon lives in the Channel Bible.
- Rejected and superseded assets stay in intake.
- Episode assets are promoted only if they become reusable channel assets.

## Decision State

Keep approved and rejected examples. Rejections are useful style constraints.

Examples:

```text
07_asset_library/approved/characters/character_001_kitty-base.png
07_asset_library/rejected/characters/character_003_arms-too-thin.png
07_asset_library/superseded/character_001_kitty-base-v1.png
07_asset_library/approved_gallery.html
07_asset_library/rejected_gallery.html
07_asset_library/asset_iteration_log.html
02_voice_examples/liked_lines.html
02_voice_examples/avoid_lines.html
06_user_notes/taste_decisions.html
```

## Asset Approval Galleries

Do not treat generated images as loose files. Treat each image as an asset with a status and type.

Use these statuses:

```text
generated | pending_review | approved | rejected | superseded | production_ready
```

Use these asset types:

```text
character | background | prop | overlay | style_frame
```

Create:

- `approved_gallery.html`: reusable canon. Future prompts and asset plans may use these.
- `rejected_gallery.html`: anti-slop memory. Future prompts should avoid repeating these failures.
- `asset_iteration_log.html`: attempt history, user correction, final status, technical readiness, and rule learned.
- `asset_rules.html`: reusable asset approval and production-readiness rules.

Each gallery card should include:

```text
thumbnail | asset id | asset type | status | file path | prompt/edit instruction | source/reference | what user liked | what user disliked | locked rule learned | approved use case | do-not-use warning | technical readiness | version lineage | date
```

Rules:

- Never delete rejected assets only because they are bad.
- Move/copy replaced approved assets into `superseded/`.
- Preserve the user's exact approval/rejection wording when possible.
- Approved gallery is the reusable intake canon waiting for Bible promotion.
- Rejected gallery is negative guidance, not trash.
- `approved` means the user likes the look.
- `production_ready` means the asset is technically usable in Remotion or the animation pipeline.
