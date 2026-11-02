# Step 04: Episode Brief

Purpose: define one video's topic, promise, audience, duration, production constraints, and success criteria before writing the scene-grid script.

Use this when the Channel Bible is ready enough and the user wants to start a new episode or repair a vague existing episode.

## Principle

A confused brief creates a confused video. Keep the brief short, concrete, and production-facing.

The brief is not canon. It is episode-specific.

This step should produce direction, not a script. Pre-production works best when the brief locks intent and constraints before script, storyboard, shot list, asset generation, or edit work begins.

## Inputs

Read:

- `01_channel_bible/index.html`
- `01_channel_bible/01_channel_positioning.html`
- `01_channel_bible/02_format_dna.html`
- `01_channel_bible/03_narration_voice.html`
- `01_channel_bible/04_visual_style.html`
- user's requested topic, angle, target runtime, and constraints
- any episode-specific references the user provides

If the Bible is missing or weak, return to Step 00/03 instead of inventing rules.

## Outputs

Create/update:

```text
02_episodes/<episode-slug>/
├── index.html
├── 00_brief.html
└── 01_reference_delta.html
```

Link the episode index from `02_episodes/index.html`.

## Workflow

### 1. Confirm The Five Brief Questions

Before writing files, resolve these five questions:

```text
who is this for?
what does the viewer get by the end?
what is the central contradiction / curiosity?
where will this be watched? (YouTube long-form, Shorts, TikTok, etc.)
what must not happen? (wrong tone, wrong complexity, wrong visuals, forbidden tangents)
```

If any answer is unknown, write the best assumption and mark it as an open question in `00_brief.html`.

### 2. Create Episode Folder

Choose a stable slug:

```text
vid###-short-topic-slug
```

If an episode folder already exists, update it instead of creating a duplicate.

### 3. Write `00_brief.html`

Include:

- working title
- episode slug
- one-sentence promise
- viewer question
- central contradiction / curiosity
- target audience
- platform / aspect assumption
- target runtime
- format source: which Channel Bible files control this episode
- topic boundaries
- must-explain concepts
- must-avoid tangents
- key real-world labels likely needed
- likely metaphor / object system
- emotional arc
- expected ending / takeaway
- production constraints
- open questions
- next step

The promise should be testable:

```text
By the end, viewer understands [specific thing] through [channel metaphor/system].
```

Do not write final narration here. Keep it brief enough that Step 05 can still make creative choices inside clear boundaries.

### 4. Write `01_reference_delta.html`

Only include references that are specific to this episode and not already part of the Channel Bible.

For each reference:

```text
source | why relevant | what to borrow | what not to borrow | affects script/visual/assets?
```

If no extra references are needed, say so explicitly.

### 5. Define Script Targets

Record:

- target number of scene cards
- default beat length
- max allowed slow stretch
- expected labels / real-world anchors
- expected recurring objects
- expected narrator/character usage
- expected visual environments
- expected reusable assets
- expected new asset categories

Do not write the full script here. This file tells Step 05 what to write.

### 6. Brief Quality Gate

Before moving to Step 05, check:

- promise is specific enough to audit
- audience is clear enough to choose language depth
- topic boundaries prevent scope creep
- the central contradiction creates curiosity
- production constraints are explicit
- reference deltas do not duplicate the Channel Bible
- open questions are visible

If the brief fails, repair it before writing the scene-grid script.

## Completion Criteria

- Episode folder exists.
- `00_brief.html` exists and is linked from the episode index.
- `01_reference_delta.html` exists, even if it says no new references.
- The five brief questions are answered or marked as open.
- Script targets include runtime, scene-card count, labels, object system, and production constraints.
- The brief clearly tells Step 05 what the scene-grid script must accomplish.
