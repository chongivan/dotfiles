# Step 05: Scene-Grid Script

Purpose: write the episode as a timed production grid, not as paragraph narration.

Use this after Step 04 has created an episode brief.

## Principle

Every row must be drawable, animatable, and auditable.

The scene grid is the script, shot list, asset sketch, and retention map in one document. For fast illustrated explainers, default to short visual cards and only hold longer when a beat needs an exchange, reveal, or physical punchline.

Write for the edit while writing the script. A good row tells the future editor what changes on screen, why the viewer keeps watching, and what asset work will be needed.

## Inputs

Read:

- `02_episodes/<episode>/00_brief.html`
- `02_episodes/<episode>/01_reference_delta.html`
- `01_channel_bible/02_format_dna.html`
- `01_channel_bible/03_narration_voice.html`
- `01_channel_bible/04_visual_style.html`
- `01_channel_bible/05_character_library.html`
- `01_channel_bible/06_scene_grid_rules.html` if it exists

## Outputs

Create/update:

```text
02_episodes/<episode>/02_scene_grid_script.html
```

Link it from the episode `index.html`.

## Required Columns

Use a table with:

```text
card | time | narration | background image | overlays | animation | retention job
```

Optional extra columns:

```text
concept label | asset reuse | risk | fix note
```

## Workflow

### 1. Build Beat Map First

Before writing final rows, outline the whole video as blocks:

- hook cards
- concept setup
- object system
- escalation blocks
- useful/reality check block
- contradiction / bubble risk block
- moral sting
- ending test

For each block, record:

```text
block | target time | viewer question | story function | visual world | payoff
```

This prevents the script from becoming disconnected jokes or lecture fragments.

### 2. Write The Hook As Locked Rows

The first 15-30 seconds should be more specific than the rest of the draft.

The hook rows must:

- show the clicked topic immediately
- create curiosity or contradiction
- use a concrete visual action
- avoid greeting, channel intro, and setup throat-clearing
- imply the payoff without explaining everything

If the brief has a title/thumbnail promise, the first rows must visibly deliver on it.

### 3. Write Short Timed Cards

Use:

- `2-3 seconds` for simple visual/narration beats
- `4-6 seconds` for exchanges, diagrams, multi-part physical jokes, or label reveals
- longer only with a strong reason and visible motion

Do not let abstract explanation sit still.

For every row, time must be explicit:

```text
0:00-0:03
0:03-0:06
0:06-0:10
```

Avoid vague rows like "around here" or "then explain."

### 4. Map Narration To Visual Action

Every row needs a visible event:

```text
cause -> visual action -> consequence
```

Weak:

```text
AI is expensive.
```

Stronger:

```text
Kitty pours coin into server room. Server room eats coin and burps electricity bill.
```

Each row should have one primary visual job:

```text
reveal | exchange | consequence | label | reaction | transition | payoff
```

### 5. Place Real Labels After Metaphor

The viewer should understand the cat-world example before the real label appears.

Pattern:

```text
cat-world action -> physical consequence -> real label
```

Do not stack multiple new labels in one row. If the viewer needs a term, give it its own label beat.

### 6. Mark Asset Intent Early

For each row, decide:

- background baked into one image
- overlays that must move
- reusable character/prop
- episode-only asset
- text/label overlay
- likely sound or caption cue if known

Do not wait until asset planning to discover that the script cannot be produced.

### 7. Add Retention Jobs Deliberately

Use `retention job` to describe why the row exists for viewer momentum.

Allowed values can include:

```text
hook | promise | setup | clarify | escalate | pattern_interrupt | label | joke | useful | tension | payoff | takeaway
```

If a row has no retention job, it probably should be removed or merged.

### 8. End With A Reusable Viewer Test

The last cards should leave a simple decision rule, not just a summary.

Good ending:

```text
Who pay? How much? Where proof?
```

Weak ending:

```text
So that was the AI bubble explained.
```

### 9. Self-Audit Before Step 06

Before declaring Step 05 done, scan for:

- first 15-30 seconds deliver the promise
- no row lacks a visual action
- no row lacks timing
- no row lacks retention job
- no abstract concept appears without a concrete object/action
- labels appear after metaphor
- rows are short enough for the channel rhythm
- overlays are named when movement is needed
- ending leaves a test, not only a summary

## Completion Criteria

- `02_scene_grid_script.html` exists and is linked.
- Rows have timing, visuals, overlays, animation, and retention job.
- Runtime is close to the brief target.
- The first 15-30 seconds deliver the promise with no throat-clearing.
- Each row has one primary visual job and one retention job.
- Labels are separated into their own beats when needed.
- The script is ready for Step 06 format audit, not asset generation yet.
