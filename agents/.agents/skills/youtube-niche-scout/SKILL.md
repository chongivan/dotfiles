---
name: youtube-niche-scout
description: Scout YouTube niches and video ideas from search autocomplete and YouTube result signals. Use when Codex needs to find viral YouTube niche ideas, expand seed phrases, query YouTube autocomplete, rank topic opportunities, inspect competition, estimate small-channel breakout potential, or produce a shortlist of video angles for a new channel.
---

# YouTube Niche Scout

Use this skill to turn rough niche directions into ranked YouTube topic opportunities.

## Quick Start

Run the bundled script:

```bash
python ~/.codex/skills/youtube-niche-scout/scripts/youtube_niche_scout.py \
  --seed "why does my brain" \
  --seed "why do people" \
  --alphabet \
  --limit-results 8 \
  --search-orders relevance,date \
  --deep-channel-results 15 \
  --out scout.csv
```

The script always pulls YouTube autocomplete suggestions through the unofficial Google suggestion endpoint:

```text
https://suggestqueries.google.com/complete/search?client=youtube&ds=yt&q=...
```

If `YOUTUBE_API_KEY` is available, the script also calls the official YouTube Data API to collect result signals. The scout is programmed around **young channel explosion proof**, not a generic keyword score.

For each autocomplete topic, it:

1. Searches YouTube with both `order=relevance` and `order=date`.
2. Pulls light video/channel stats for every result:
   - views
   - upload date
   - channel subscribers
   - channel total video count
   - channel creation date
3. Marks a video as promising when it proves a smaller channel can punch above its size:
   - 1M+ views on a channel under 200k subscribers
   - 25k+ views on a channel under 10k subscribers
   - 50k+ views on a channel under 100k subscribers
   - 10x+ views/subscriber
   - 5k+ views/day
   - 100k+ views on a channel with 30 or fewer videos
4. Deep-inspects only promising channels by reading the uploads playlist and recent video stats.
5. Exports verdict labels:
   - `YOUNG ROCKET`
   - `MONSTER BREAKOUT`
   - `REPEATABLE WINNER`
   - `EARLY SIGNAL`
   - `ONE-HIT SPIKE`
   - `TOO WEAK`
   - `TOO ESTABLISHED`
   - `AUTHORITY WALL`

The deep channel metrics include:

- active age in days across inspected uploads
- latest upload age
- median recent views
- best and worst recent views
- hit rates over 50k, 100k, and 500k views
- million-view count
- best views/day
- median views/subscriber
- subscribers/video
- proof video URL
- channel URL

Without `YOUTUBE_API_KEY`, the script still returns autocomplete suggestions and marks YouTube result fields as unavailable.

## Local API Key Pattern

Follow the same pattern as `notion-mcp`: keep secrets in a local env file and never paste them into the skill or repo.

The local key is stored in:

```text
~/.gemini/antigravity/.env
```

Expected variable:

```text
YOUTUBE_API_KEY=...
```

The bundled script auto-loads `YOUTUBE_API_KEY` from that file if the variable is not already exported in the shell.

Project/key metadata for recovery without exposing the secret:

```text
Google Cloud project: <PROJECT_ID>
Project number: <PROJECT_NUMBER>
API key resource: projects/<PROJECT_NUMBER>/locations/global/keys/<KEY_ID>
Restriction: youtube.googleapis.com
```

If the env file is missing the key but `gcloud` is authenticated, restore it without printing the key:

```bash
KEY="$(gcloud services api-keys get-key-string \
  projects/<PROJECT_NUMBER>/locations/global/keys/<KEY_ID> \
  --project=<PROJECT_ID> \
  --format='value(keyString)' \
  --quiet)"
printf '\nYOUTUBE_API_KEY=%s\n' "$KEY" >> ~/.gemini/antigravity/.env
chmod 600 ~/.gemini/antigravity/.env
```

## Recommended Workflow

1. Start with broad seed phrases:
   - `why does my brain`
   - `why do people`
   - `why is it hard to`
   - `what happens if you`
   - `why are humans`
2. Use `--alphabet` to expand each seed with `a` through `z`.
3. Export CSV or JSON.
4. Rank ideas by verdict and proof metrics, then apply human taste:
   - funny visual potential
   - character fit
   - safety risk
   - repeatability across 50-100 videos
5. Convert winners into packaged titles, not raw autocomplete phrases.

## Proof Notes

Treat verdicts as a research filter, not truth.

- Autocomplete means people search the phrase; it does not prove a strong video.
- Breakout ratio is `video views / channel subscribers` when subscriber counts are public.
- A promising video gets a cheap channel check first; only promising videos trigger deeper channel inspection.
- A strong channel proof has low upload count, young active age, high median recent views, and multiple hits.
- A one-hit spike is useful topic proof, but weaker channel proof.
- Authority dominance is heuristic: huge subscriber counts and channel names containing terms like `hospital`, `clinic`, `university`, `TED`, `official`, or `news`.
- Safety risk is heuristic and should be reviewed manually for medical, legal, financial, or sensitive topics.
- A strong proof topic still needs a strong title, thumbnail, and retention structure.

## Output Expectations

For user-facing results, summarize:

- top 10-30 topic opportunities
- why each is promising
- warnings or safety concerns
- suggested viral title angle
- how the mascot/character could visualize it

Prefer creating an HTML report for large research runs inside the project, and link it from the nearest relevant `index.html`.
