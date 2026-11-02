# Step 02: Reference Format Ingest

Purpose: turn collected references into evidence-backed draft Channel Bible ingredients.

Use this after Step 01 has created `00_channel_intake/` and the user has provided at least a minimum viable intake.

## Principle

Do not merely summarize references. Extract reusable patterns.

Every important rule must point back to evidence:

```text
rule | evidence source | user correction / taste signal | bible destination | confidence | gap
```

If the evidence is weak, mark it as a hypothesis. Do not harden guesses into channel rules.

## Inputs

Read only the relevant intake folders:

- `00_channel_intake/00_intake_brief.html`
- `00_channel_intake/01_reference_videos/`
- `00_channel_intake/02_voice_examples/`
- `00_channel_intake/03_visual_examples/`
- `00_channel_intake/04_character_examples/`
- `00_channel_intake/05_production_examples/`
- `00_channel_intake/06_user_notes/`
- `00_channel_intake/07_asset_library/`
- `00_channel_intake/99_analysis_outputs/source_inventory.html`

If some folders are missing or empty, continue and record gaps.

## Outputs

Create or update these HTML files:

```text
00_channel_intake/99_analysis_outputs/
├── reference_ingest.html
├── format_dna_draft.html
├── narration_voice_draft.html
├── visual_style_draft.html
├── asset_system_draft.html
├── retention_structure_draft.html
├── taste_decision_summary.html
└── channel_bible_gap_report.html
```

Link every output from `00_channel_intake/index.html`.

## Workflow

### 1. Reference Inventory

Create/update `reference_ingest.html`.

For each reference, record:

```text
source | type | file/link | why user provided it | usable evidence | extraction status | gaps
```

Types:

```text
reference_video | transcript | caption | visual_style | expression | character | asset | production_note | user_taste_note
```

### 2. Reference Video Analysis

For each reference video or transcript, extract:

```text
hook | structure | pacing | recurring objects | explanation mechanism | joke system | visual rhythm | labels/anchors | payoff | why it works | what not to copy
```

Focus on repeatable structure, not topic details.

### 3. Format DNA Draft

Create/update `format_dna_draft.html`.

Extract:

- immediate hook rule
- episode promise
- topic-to-object translation pattern
- explanation grammar
- repeated cause/effect loop
- escalation ladder
- punchline cadence
- real-world labels / anchors
- scene rhythm
- payoff / ending shape
- anti-patterns

For each rule, include:

```text
rule | evidence | user correction | confidence | destination bible file
```

### 4. Narration Voice Draft

Create/update `narration_voice_draft.html`.

Extract:

- sentence length
- grammar pattern
- vocabulary pattern
- repetition pattern
- label usage
- joke style
- allowed words/phrases
- banned words/phrases
- examples of good lines
- examples of bad lines

Preserve the user's exact taste corrections when possible.

Use a calibration table:

```text
bad version | why wrong | corrected version | durable rule | evidence
```

### 5. Visual Style Draft

Create/update `visual_style_draft.html`.

Extract:

- line style
- color behavior
- character anatomy
- face / expression placement
- camera angle and crop patterns
- background complexity
- prop treatment
- text / label treatment
- approved traits
- rejected traits

Use contact sheets and named files as evidence. If image filenames encode traits, preserve those trait labels.

### 6. Asset System Draft

Create/update `asset_system_draft.html`.

Summarize from `07_asset_library/`:

- approved assets
- rejected assets
- superseded assets
- production-ready assets
- approved but not production-ready assets
- reusable vs episode-only assets
- overlay/background/prop/character/style-frame rules
- promotion candidates for `01_channel_bible/asset_library/`

Keep `approved` separate from `production_ready`.

### 7. Retention Structure Draft

Create/update `retention_structure_draft.html`.

Extract:

- default beat length
- scene-card rhythm
- visual change frequency
- pattern interrupts
- forward bridges
- payoff spacing
- punchline spacing
- slow zones to avoid
- how narration maps to visuals

For fast illustrated explainers, test whether the channel should use 3-second cards and 4-6 second exchange/punchline beats.

### 8. Taste Decision Summary

Create/update `taste_decision_summary.html`.

This is the high-signal memory of the user's corrections.

Include:

```text
date | category | user said / implied | bad direction | good direction | locked rule | evidence file | bible destination
```

Categories:

```text
voice | visual_style | character | asset | pacing | punchline | workflow | anti-cringe
```

### 9. Gap Report

Create/update `channel_bible_gap_report.html`.

List what is missing before Step 03 can create a strong Channel Bible:

- missing reference types
- weak evidence
- conflicting evidence
- missing user decision
- missing approved asset
- missing production method detail
- missing technical readiness

Each gap should include the next concrete user action.

## Evidence Rules

Use these confidence labels:

```text
locked | strong | medium | weak | unresolved
```

- `locked`: explicit user approval/correction or repeated evidence.
- `strong`: multiple references agree.
- `medium`: one good reference, no contradiction.
- `weak`: inference only.
- `unresolved`: conflicting or missing evidence.

Never promote `weak` or `unresolved` rules into the Channel Bible without labeling the risk.

## Completion Criteria

- `reference_ingest.html` exists.
- Draft files exist for format, voice, visual, asset system, retention, and taste decisions.
- Every major draft rule has evidence or is labeled as a hypothesis/gap.
- `channel_bible_gap_report.html` clearly says whether Step 03 is ready.
- All created HTML outputs are linked from `00_channel_intake/index.html`.
