# Step 06: Format Audit

Purpose: audit the scene-grid script against the Channel Bible before asset generation.

Use this after Step 05 has created `02_scene_grid_script.html`.

## Principle

This is the production gate. Do not generate images, overlays, or Remotion code until the audit either passes or lists exact script fixes.

The audit is episode-specific, not canon.

The audit should be stricter than a normal review. A script issue fixed here is cheap; the same issue after image generation, voiceover, or Remotion assembly is expensive.

## Inputs

Read:

- `02_episodes/<episode>/00_brief.html`
- `02_episodes/<episode>/02_scene_grid_script.html`
- `01_channel_bible/02_format_dna.html`
- `01_channel_bible/03_narration_voice.html`
- `01_channel_bible/04_visual_style.html`
- `01_channel_bible/05_character_library.html`
- `01_channel_bible/06_scene_grid_rules.html` if it exists
- `01_channel_bible/07_asset_overlay_rules.html` if it exists
- `01_channel_bible/09_quality_audit.html` if it exists

## Outputs

Create/update:

```text
02_episodes/<episode>/03_format_audit.html
```

Link it from the episode `index.html`.

## Audit Status Labels

Use:

```text
pass | fix | blocker | unresolved
```

- `pass`: ready for asset planning.
- `fix`: script needs direct edits but the issue is clear.
- `blocker`: do not continue until resolved.
- `unresolved`: needs user decision or missing Bible rule.

## Required Audit Sections

### 1. Executive Verdict

State one of:

```text
ready for asset plan
needs script fixes first
blocked
```

Include the top 3 reasons.

Also include:

```text
can Step 07 start? yes / no / only after listed fixes
```

### 2. Bible Rule Checklist

Audit:

- hook delivers value fast
- title/topic promise is visible in first 15-30 seconds
- scene rhythm matches channel default
- narration follows channel voice
- real-world labels appear after metaphor
- punchlines are physical, not random
- visual change frequency is high enough
- characters obey the library rules
- background/overlay logic is producible
- ending gives a blunt takeaway/test

For each checklist row, include:

```text
rule | status | evidence from script | required fix if not pass
```

### 3. Retention / Pacing Audit

Check:

- first 5-10 seconds create a reason to keep watching
- first 15-30 seconds deliver the title/topic promise
- no slow intro, greeting, or context dump
- no long stretch without visual change
- no row with dead air or dead visuals
- pattern interrupts or escalation appear before momentum drops
- ending gives payoff instead of fading into summary

Mark time ranges that feel slow even if the wording is technically correct.

### 4. Row-Level Risk Table

List every weak row or range:

```text
card(s) | issue | bible rule | severity | exact fix
```

Do not say "improve pacing." Say exactly which cards need to change and how.

### 5. Production Breakdown Gate

Treat the script like a production document. For risky rows, identify:

```text
characters | location/background | props | overlays | text labels | special effects | audio/caption cue
```

If a row requires an asset that is not named, mark it `fix`.

### 6. Asset Feasibility Gate

Check whether rows can be produced with:

- background-only image
- background + overlays
- reusable character assets
- new episode-only assets
- transparent/chroma-key overlays
- SVG/vector assets

Mark any row where the visual or animation plan is too vague.

### 7. Script Fix List

Create a short ordered fix list. If fixes are minor, apply them directly to `02_scene_grid_script.html`. If fixes are major, ask the user before rewriting large sections.

Each fix should include:

```text
priority | card(s) | exact change | owner file | can continue after fix?
```

### 8. Stop / Continue Gate

End with one clear gate:

```text
Step 07 status: allowed / not allowed / allowed after fixes
```

Do not soften this. The next step depends on it.

## Completion Criteria

- `03_format_audit.html` exists and is linked.
- Verdict is explicit.
- Issues cite Bible rules, not personal vibes.
- Pacing and retention risks are checked by time range.
- Row-level fixes are concrete.
- Asset feasibility is checked before generation.
- The audit clearly says whether Step 07 can start.
