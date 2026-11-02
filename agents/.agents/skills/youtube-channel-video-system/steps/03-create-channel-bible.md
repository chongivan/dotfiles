# Step 03: Create Channel Bible

Purpose: turn Step 02 drafts into the reusable Channel Bible and promote approved reusable assets into channel canon.

Use this after Step 02 has created evidence-backed drafts in `00_channel_intake/99_analysis_outputs/`.

## Principle

The Channel Bible is the channel's source of truth. It should contain rules a future agent can actually use, not vague taste adjectives.

Promote only evidence-backed rules:

```text
locked / strong -> may become canon
medium -> may become canon with warning
weak / unresolved -> stays in gap report or open questions
```

Rules should show examples. Voice and style guidance without do/don't examples is too weak for repeatable AI production.

## Inputs

Read:

- `00_channel_intake/00_intake_brief.html`
- `00_channel_intake/99_analysis_outputs/reference_ingest.html`
- `00_channel_intake/99_analysis_outputs/format_dna_draft.html`
- `00_channel_intake/99_analysis_outputs/narration_voice_draft.html`
- `00_channel_intake/99_analysis_outputs/visual_style_draft.html`
- `00_channel_intake/99_analysis_outputs/asset_system_draft.html`
- `00_channel_intake/99_analysis_outputs/retention_structure_draft.html`
- `00_channel_intake/99_analysis_outputs/taste_decision_summary.html`
- `00_channel_intake/99_analysis_outputs/channel_bible_gap_report.html`
- `00_channel_intake/07_asset_library/asset_register.html` if it exists
- approved assets in `00_channel_intake/07_asset_library/approved/`

If drafts are missing, do not invent a full bible. Create a partial bible and record missing evidence.

## Outputs

Create/update:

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

Link `01_channel_bible/index.html` from the channel root `index.html`.

## Workflow

### 1. Create Bible Index

Create `01_channel_bible/index.html` as a dashboard with:

- channel readiness state
- links to every Bible file
- links to approved asset library
- remaining gaps
- last update date
- next recommended step

### 2. Promote Rules With Evidence

For every rule promoted from Step 02 drafts, keep a compact evidence note:

```text
rule | evidence | confidence | source draft | related user correction
```

Do not overload pages with giant transcript excerpts. Link to the source artifact and summarize the evidence.

### 3. Create Channel Positioning

Create `01_channel_positioning.html`.

Include:

- channel working name
- channel promise
- audience
- topic territory
- what this channel is not
- recurring host / mascot role
- why viewers come back
- title/thumbnail angle notes if known
- unresolved positioning questions

### 4. Create Format DNA

Create `02_format_dna.html`.

Include:

- hook rule
- episode promise pattern
- explanation mechanism
- object system / metaphor system
- cause/effect loop
- escalation ladder
- punchline cadence
- labels / real-world anchors
- scene rhythm
- payoff / ending shape
- anti-patterns
- evidence table

Every format rule should be short enough to audit an episode against.

### 5. Create Narration Voice

Create `03_narration_voice.html`.

Include:

- voice summary
- grammar rules
- sentence length rules
- vocabulary rules
- pacing
- joke rules
- label usage
- approved phrases
- banned phrases
- do/don't examples
- calibration table from bad version to corrected version

Do not rely on adjectives like "funny" or "cute" without examples.

### 6. Create Visual Style

Create `04_visual_style.html`.

Include:

- art style summary
- line / shape / color rules
- character anatomy rules
- expression and face placement rules
- background complexity rules
- camera/crop/framing rules
- style prompt prefix if useful
- approved visual examples
- rejected visual traits
- contact sheets
- evidence table

If visual evidence conflicts, mark unresolved instead of averaging everything into mush.

### 7. Create Character Library

Create `05_character_library.html`.

Include:

- recurring characters
- mascot identity
- approved character assets
- expression library
- pose library
- props tied to characters
- anatomy consistency rules
- forbidden variants
- links to `asset_library/characters/`

This page describes characters. The actual reusable asset files live in `asset_library/`.

### 8. Create Scene-Grid Rules

Create `06_scene_grid_rules.html`.

Include:

- target runtime defaults
- default beat length
- when to use 3-second cards
- when to use 4-6 second exchange/punchline beats
- required scene-grid columns
- retention jobs
- narration-to-visual mapping
- visual change frequency
- slow-zone warnings
- example row

The scene-grid rules should make Step 05 deterministic.

### 9. Create Asset Overlay Rules

Create `07_asset_overlay_rules.html`.

Include:

- what gets baked into backgrounds
- what must be an overlay
- background / prop / overlay / character / style-frame definitions
- true transparency vs chroma-key vs SVG guidance
- layer-order conventions
- anchor-point notes
- reusable vs episode-only decision rule
- promotion rule from intake to Bible asset library
- production-ready checklist

Keep `approved` separate from `production_ready`.

### 10. Create Remotion Rules

Create `08_remotion_rules.html`.

If tooling is known, include:

- dimensions
- FPS
- composition naming
- folder conventions
- sequence conventions
- layer order
- motion primitives
- preview/QA commands

If tooling is unknown, create a partial page with explicit gaps.

### 11. Create Quality Audit

Create `09_quality_audit.html`.

This is the checklist every episode must pass:

- format DNA match
- hook clarity
- voice consistency
- visual style consistency
- scene rhythm
- asset practicality
- overlay/animation feasibility
- approved asset use
- rejected-trait avoidance
- retention risk
- ending/payoff strength

Use `pass | risk | fail | not checked` statuses.

### 12. Promote Approved Assets

Create `01_channel_bible/asset_library/`.

Copy approved reusable assets from:

```text
00_channel_intake/07_asset_library/approved/
```

into matching folders:

```text
01_channel_bible/asset_library/characters/
01_channel_bible/asset_library/backgrounds/
01_channel_bible/asset_library/props/
01_channel_bible/asset_library/overlays/
01_channel_bible/asset_library/style_frames/
```

Rules:

- Copy, do not move, from intake.
- Do not promote rejected assets.
- Do not promote superseded assets unless the user explicitly asks.
- Promote only reusable assets, not one-off episode assets.
- Preserve lineage: original path, promoted path, status, date, why promoted.
- If an approved asset is not technically ready, record it as approved but not production-ready.

Create/update `asset_library/asset_register.html` with:

```text
asset id | type | status | production ready | promoted path | original intake path | use case | rule learned | lineage | notes
```

Create/update `asset_library/asset_rules.html` with:

- asset naming rules
- approval rules
- promotion rules
- production-ready rules
- do-not-use rules

### 13. Record Gaps

Do not hide holes.

For every missing or weak area, add a visible gap section to the relevant Bible file and summarize all gaps on `index.html`.

Gap row format:

```text
gap | affected bible file | risk | needed user action | can proceed?
```

## Readiness Labels

At the end of Step 03, classify the Channel Bible:

```text
ready | usable_with_risks | partial | blocked
```

- `ready`: core files exist, strong enough for episode production.
- `usable_with_risks`: can make an episode, but some docs/assets are partial.
- `partial`: enough docs exist to continue analysis, not enough for production.
- `blocked`: critical evidence or decisions are missing.

## Completion Criteria

- `01_channel_bible/index.html` exists and is linked from the channel root.
- Core Bible files exist.
- Rules are evidence-backed or labeled as risks/gaps.
- Approved reusable assets are promoted/copied into `asset_library/`.
- Rejected/superseded assets remain in intake.
- `09_quality_audit.html` exists.
- The final readiness label is explicit.
