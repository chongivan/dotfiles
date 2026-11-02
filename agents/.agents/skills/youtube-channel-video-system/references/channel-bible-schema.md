# Channel Bible Schema

Use this schema to decide whether a channel is ready for repeatable episode production.

## Required Files

```text
01_channel_bible/
├── index.html
├── 01_channel_positioning.html
├── 02_format_dna.html
├── 03_narration_voice.html
├── 04_visual_style.html
├── 05_character_library.html
├── 06_scene_grid_rules.html
├── 07_asset_overlay_rules.html
├── 08_remotion_rules.html
├── 09_quality_audit.html
└── asset_library/
    ├── index.html
    ├── asset_register.html
    ├── characters/
    ├── backgrounds/
    ├── props/
    ├── overlays/
    ├── style_frames/
    ├── production_ready/
    └── asset_rules.html
```

## Core Readiness

A channel is `ready` for a new episode when these files exist and are usable:

- `01_channel_positioning.html`
- `02_format_dna.html`
- `03_narration_voice.html`
- `04_visual_style.html`
- `06_scene_grid_rules.html`
- `07_asset_overlay_rules.html`
- `09_quality_audit.html`

`05_character_library.html`, `08_remotion_rules.html`, and `asset_library/` may be partial at first, but the skill should mark the risk.

## File Responsibilities

### 01_channel_positioning.html

Defines:

- channel promise
- audience
- topic territory
- what the channel is not
- recurring host/mascot role if any
- title/thumbnail angle rules if known

### 02_format_dna.html

Defines the reusable format extracted from references:

- immediate promise / hook rule
- simple object system
- explanation grammar
- repeated cause/effect pattern
- real labels / concept anchors
- escalation ladder
- punchline cadence
- payoff / moral sting
- anti-patterns

This replaces one-off reference notes. Every episode script should be audited against this file.

### 03_narration_voice.html

Defines:

- default narrator voice
- grammar and sentence rules
- pacing
- joke density
- words/phrases to use
- words/phrases to avoid
- examples of good and bad writing

### 04_visual_style.html

Defines:

- art style
- line weight
- color palette
- character anatomy
- background complexity
- typography
- example images / contact sheets
- image generation prompt rules

### 05_character_library.html

Defines:

- recurring characters
- mascot base images
- expression library
- poses
- known asset paths
- consistency rules
- links to approved character assets in `asset_library/characters/`

### 06_scene_grid_rules.html

Defines:

- default scene duration
- scene-grid columns
- retention jobs
- when to use 3 sec vs 4-6 sec cards
- how narration maps to visuals
- how labels and punchlines appear

### 07_asset_overlay_rules.html

Defines:

- what gets baked into background images
- what must be transparent overlay
- reusable overlay pack
- chroma-key or true transparency workflow
- naming conventions
- asset reuse rules
- promotion rules from intake asset library to Channel Bible asset library

### asset_library/

Contains approved reusable channel canon promoted from `00_channel_intake/07_asset_library/`.

It should include:

- `asset_register.html`: all approved reusable assets with type, status, path, usage, and lineage
- `characters/`: canonical character bases, poses, expressions, and variants
- `backgrounds/`: reusable locations or background templates
- `props/`: reusable objects
- `overlays/`: transparent/chroma-key/SVG animation layers
- `style_frames/`: approved whole-frame look references
- `production_ready/`: assets verified as technically usable in the animation/render pipeline
- `asset_rules.html`: current rules for asset approval, reuse, technical readiness, and promotion

Only approved reusable assets belong here. Rejected, experimental, and superseded evidence stays in `00_channel_intake/07_asset_library/`.

### 08_remotion_rules.html

Defines:

- FPS
- composition dimensions
- sequence conventions
- layer order
- motion primitives
- reusable animation components
- preview/QA commands

### 09_quality_audit.html

Defines the checks every episode must pass:

- format DNA match
- hook clarity
- scene rhythm
- voice consistency
- visual style consistency
- asset practicality
- overlay/animation feasibility
- retention risk
- ending/payoff strength

## Channel State Labels

### empty

No `01_channel_bible/` exists. Create/use `00_channel_intake/`, then ask for reference videos, transcripts, art examples, and desired channel direction.

### partial

Some channel docs exist but core readiness files are missing or stale. Repair the Channel Bible before writing new episode scripts.

### ready

Core readiness files exist and can guide a new episode. Start the episode workflow and audit outputs against the Channel Bible.
