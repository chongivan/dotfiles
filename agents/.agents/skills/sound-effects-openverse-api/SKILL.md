---
name: sound-effects-openverse-api
description: Find legally usable sound effects for games, videos, apps, YouTube videos, and prototypes by first checking the configured Notion Sounds database, then Openverse audio and Pixabay sound-effect searches when needed. Use when Codex needs to reuse existing saved SFX; search CC0, attribution-compatible, or Pixabay Content License sound effects; query https://api.openverse.org/v1/audio/; search Pixabay sound-effect pages; filter licenses/sources/categories/durations; verify original source pages; present multiple candidate options for user choice; download only after explicit user approval; require a Notion-specific instruction before any Notion save; or create an asset/license log for shipped media.
---

# Sound Effects Openverse API

## Overview

First check the configured Notion Sounds database for reusable saved sound effects. Use Openverse as a discovery API for openly licensed audio and Pixabay as an additional source for free legal sound effects when the Notion library has no suitable hit. Treat Openverse license data and Pixabay page claims as starting points, then verify the original source page before shipping.

Prefer this skill for game SFX searches such as punch, knife swoosh, UI click, coin pickup, door creak, impact, explosion, ambience, footsteps, or similar short effects.

Use Pixabay searches when the user asks for YouTube-safe, royalty-free, no-attribution, free commercial-use, or broader non-Openverse sound options. Pixabay is especially useful when Openverse has too few good CC0 short SFX results.

## Legal Defaults

Default to `license=cc0` for Openverse search shortlists. CC0 is the safest Openverse default because it normally requires no attribution.

Pixabay sounds are not usually CC0. Treat current Pixabay audio as governed by the Pixabay Content License unless the individual page says otherwise. Pixabay generally allows free commercial use without attribution, including YouTube videos, when the sound is used as part of a larger creative work and not redistributed as a standalone audio file. Save page-level proof because license terms and individual assets can change.

Do not automatically import, download, copy, save, convert, trim, wire into a project, or create asset files for any discovered sound effect. The default deliverable is a shortlist of options only.

Only save or modify project files after the user explicitly chooses a specific candidate or gives an explicit command such as "download option 2", "use the third one", "save this one", "wire this SFX", or equivalent.

Allow `license=by` only when the workflow records attribution text and the project has a credits location.

Allow Pixabay Content License results only when the workflow records the Pixabay source page, creator, download date, and license page URL. For YouTube use, prefer short sound effects over music-like tracks because audio/music is more likely to create Content ID friction.

Block or avoid:

- `by-nc`, `by-nc-sa`, `by-nc-nd`
- `nc-sampling+`
- `sampling+`
- unknown or missing license
- results without a usable `foreign_landing_url`
- Pixabay results whose page cannot be opened or whose license/use terms cannot be verified
- Pixabay audio intended to be redistributed, sold, or offered as standalone stock/audio files
- Pixabay music-like tracks when the user specifically needs low-risk YouTube SFX and a shorter effect is available

After the user chooses a sound and you add it to a project, always save the asset provenance:

- `title`
- `creator`
- `foreign_landing_url`
- `url` or preview URL
- `license`
- `license_url`
- `attribution`
- `source`
- `download_date`
- `license_evidence`, such as source-page text, screenshot path, or Pixabay license certificate path when available


## Notion Sounds Database

Known destination for saved project sounds:

- Database: `Sounds`
- URL: `https://app.notion.com/p/<SOUNDS_DB_ID>`
- Data source: `collection://<SOUNDS_DATA_SOURCE_ID>`
- Location: `AI Brain` -> `YouTube` -> `Sounds`

Before any external SFX search, search this Notion data source for reusable existing sounds. Prefer the Notion connector/database query tools when available. Search across likely terms in `Name`, `Use Case`, `Scene`, `Project`, `Notes`, `Source Type`, and `Source`; try both literal SFX words and synonyms, for example `coin`, `coins falling`, `money`, `slam`, `impact`, or `whoosh`.

### Codex Notion Connector Pitfall

In Codex Desktop sessions, do **not** assume the visible Notion SQL/data-source query wrapper is actually usable. The curated connector may expose a tool named like `notion_query_data_sources` / `_notion_query_data_sources`, but that wrapper can fail internally with:

```text
Tool notion-query-data-sources not found
```

That error does **not** mean the Sounds database is unavailable. It means the SQL row-query backend action is missing in the current connector runtime.

Use this order for the Sounds database:

1. Use Notion workspace search for the database or sound terms.
   - Search query examples: `Sounds Freesound sound effects`, `coin`, `mic drop`, `506504`, `scene065`.
   - If a Notion tool supports scoped search, pass `data_source_url: "collection://<SOUNDS_DATA_SOURCE_ID>"`.
2. Fetch the `Sounds` database URL or ID to inspect schema and confirm the data source:
   - Database URL: `https://app.notion.com/p/<SOUNDS_DB_ID>`
   - Data source: `collection://<SOUNDS_DATA_SOURCE_ID>`
3. Search within Notion results for candidate pages and fetch specific result pages when needed.
4. Only try SQL/data-source row query if it has already succeeded in this session.
5. If SQL/data-source row query fails with `Tool notion-query-data-sources not found`, immediately fall back to search/fetch. Report the precise issue as: `Sounds database reachable via search/fetch; SQL row-query wrapper unavailable in this session.`

Do not tell the user “Notion is blocked” when search/fetch works. Be precise: the database is reachable; only that query action is broken.

Useful fields to inspect and report for existing Notion hits:

- `Name`
- `Source`
- `Creator`
- `License`
- `License URL`
- `Duration Seconds`
- `Preview URL`
- `Local Asset Path`
- `Remotion Asset Path`
- `Project`
- `Scene`
- `Use Case`
- `Status`
- `Source Verified`
- `Attribution Required`

If a Notion result is suitable, present it in the shortlist as an existing-library option before external results. Include whether it is already `Saved Local` or `Wired`, and include the local/Remotion paths when present. Do not redownload an existing sound unless the stored asset path is missing or the user explicitly asks for a fresh copy.

If no suitable Notion sound exists, say that briefly and continue to Openverse/Pixabay discovery.

## Notion Save Gate

Saving a sound to Notion is a separate approval gate from choosing, downloading, saving locally, trimming, converting, or wiring the sound into a project. When saving is approved, use the configured `Sounds` database at `https://app.notion.com/p/<SOUNDS_DB_ID>` / `collection://<SOUNDS_DATA_SOURCE_ID>`.

Do not create or update any Notion sound database entry automatically after the user chooses a sound. A sound choice is not permission to save it to Notion.

After the user chooses a sound and you add it to the project in any local way (download, copy, trim, convert, wire, or save an asset file), you MUST explicitly ask whether they want the sound saved to Notion only if they have not already given a Notion-specific instruction for the chosen sound or sounds.

Use a direct question such as:

```text
Do you want me to save "Exact Sound Title" to the Notion sound database too?
```

This question is mandatory after local project addition only when Notion intent is missing, because otherwise the Notion workflow is invisible. Asking is not permission to save; it only offers the separate Notion gate.

Before any Notion save, require a Notion-specific instruction, but do not ask again if the user has already given one.

Proceed directly with the Notion save when ALL are true:

- The user has already chosen the exact sound or sounds.
- The chosen sound or sounds have already been added locally, wired, downloaded, copied, trimmed, converted, or otherwise approved for the project.
- The user explicitly says to save/add/log the chosen sound or sounds to Notion, the Sounds database, or an equivalent Notion sound database.

Examples that ARE sufficient and should not trigger another confirmation:

- "save the chosen sounds to Notion as well"
- "add those two to the Sounds database"
- "log the selected SFX in Notion"
- "save this one to Notion too"

Ask a confirmation question only when one of these is missing or ambiguous:

- No exact sound has been chosen yet.
- The user has not mentioned Notion or a Notion sound database.
- Multiple possible Notion destination databases exist and the intended one cannot be inferred.
- The source/license has not been verified and cannot be verified before saving.

If asking is required, ask one direct question naming the missing decision.

If the user asks to create or maintain a Notion sound database, creating the empty database is allowed when explicitly requested, but adding sound rows still requires a Notion-specific instruction.

## API Basics

Endpoint:

```text
https://api.openverse.org/v1/audio/
```

Current audio sources can be listed with:

```text
https://api.openverse.org/v1/audio/stats/
```

Useful filters:

```text
q=punch%20hit
license=cc0
license=cc0,by
license_type=commercial
category=sound_effect
length=short,shortest
extension=wav,mp3,ogg
source=freesound
excluded_source=jamendo
mature=false
page_size=20
```

Do not use `category=sound_effect` as a hard default. Many valid Freesound SFX appear in Openverse with `category: null`, so category filtering can hide good results. Use category only when broad music/noise results are overwhelming.

Sorting options are limited:

```text
unstable__sort_by=relevance
unstable__sort_by=indexed_on
unstable__sort_dir=desc
unstable__sort_dir=asc
```

There is no public `sort=popular` parameter. Default search is relevance-ranked. `indexed_on` can be used for newest/oldest.

## Pixabay Basics

Pixabay does not provide a simple public sound-effects API equivalent to Openverse for this workflow. Search Pixabay through web/browser search and verify each candidate on its Pixabay source page.

Useful search URLs and queries:

```text
https://pixabay.com/sound-effects/search/coin%20pickup/
https://pixabay.com/sound-effects/search/knife%20swoosh/
site:pixabay.com/sound-effects/ "coin pickup" "Pixabay Content License"
site:pixabay.com/sound-effects/ "door creak" "Free for use"
```

Pixabay verification checklist:

- Confirm the result is on `pixabay.com/sound-effects/` or another Pixabay audio page.
- Confirm the page indicates Pixabay Content License or an equivalent Pixabay license notice.
- Record whether attribution is required. Current Pixabay Content License generally does not require attribution, but page-level verification still wins.
- For YouTube, record whether a license certificate or shield/certificate option is available.
- Avoid using raw preview URLs as the only source. Save the landing page URL.
- Do not scrape, bulk-download, or automate around Pixabay restrictions. Use normal web search/browser inspection unless the user has approved a specific download.

## Recommended Queries

Safest game SFX query:

```text
https://api.openverse.org/v1/audio/?q=punch%20hit&license=cc0&length=short,shortest&page_size=20
```

CC0 plus attribution-compatible query:

```text
https://api.openverse.org/v1/audio/?q=punch%20hit&license=cc0,by&length=short,shortest&page_size=20
```

Newest CC0 results:

```text
https://api.openverse.org/v1/audio/?q=punch%20hit&license=cc0&length=short,shortest&unstable__sort_by=indexed_on&unstable__sort_dir=desc&page_size=20
```

Short sound effects while excluding music-heavy Jamendo:

```text
https://api.openverse.org/v1/audio/?q=coin%20pickup&license=cc0&length=short,shortest&excluded_source=jamendo&page_size=20
```

Pixabay web search for YouTube-friendly SFX:

```text
site:pixabay.com/sound-effects/ "coin pickup" "Pixabay Content License"
site:pixabay.com/sound-effects/ "whoosh" "Pixabay Content License" "sound effect"
site:pixabay.com/sound-effects/ "impact hit" "Free for use"
```

## Workflow

1. Search the configured Notion `Sounds` database first: `collection://<SOUNDS_DATA_SOURCE_ID>`. Look for reusable hits by SFX term, synonym, project, scene, use case, notes, and source metadata. In Codex Desktop, prefer Notion search/fetch first unless SQL row-query has already been proven working in this session; if SQL fails with `Tool notion-query-data-sources not found`, fall back to search/fetch immediately.
2. If Notion has suitable hits, include them at the top of the shortlist as existing-library options with status, source/license, duration, source verification, local path, and Remotion path when present.
3. If Notion has no suitable hit, or if more options are needed, search Openverse with strict filters, usually `license=cc0` and `length=short,shortest`. Use `category=sound_effect` only when broad music/noise results are overwhelming.
4. If the user asks for Pixabay, YouTube-friendly options, free commercial no-attribution sounds, or broader legal SFX, also search Pixabay sound-effect pages with web/browser search.
5. Reject blocked licenses and irrelevant sources.
6. Inspect the best candidates by title, tags, duration, filetype, source page, and preview URL.
7. Open each Openverse candidate's `foreign_landing_url` and each Pixabay candidate's landing page, then verify the original page license before shipping. Existing Notion hits may rely on `Source Verified` when true, but if the source is important or stale, reopen the source page before shipping.
8. Return a shortlist of several options for the user to choose from. Prefer 3-6 strong candidates, unless fewer good candidates exist. Use the mandatory narrow block-list format in `Response Style`; do not use a markdown table for candidate details. The response must include discovery order, recommended picks, optional extras, skipped/fallback results, and a final choose-by-number prompt. For every candidate, explicitly map the sound to the exact animation/action it would cover. Do not use vague status phrases such as `reusable here` without naming the concrete motion, prop, beat, frame cue, or interaction.
9. Wait for the user to choose. Do not save anything while waiting.
10. Download, copy, trim, convert, or wire the chosen sound only after explicit user selection/approval. For Notion hits that already have valid local or Remotion paths, reuse the existing asset rather than downloading again unless the user asks.
11. After adding the chosen sound locally, offer the Notion save gate only if the user has not already given a Notion-specific instruction and the sound is not already represented in the Sounds database. If the user says to save the already chosen sound(s) to Notion, proceed directly without asking again.
12. Write or update an asset log whenever adding files to a project.

## Helper Script

Use `scripts/search_openverse_sfx.py` for repeatable searches.

Examples:

```bash
python3 ~/.codex/skills/sound-effects-openverse-api/scripts/search_openverse_sfx.py "knife swoosh"
python3 ~/.codex/skills/sound-effects-openverse-api/scripts/search_openverse_sfx.py "punch hit impact" --license cc0,by --limit 10
python3 ~/.codex/skills/sound-effects-openverse-api/scripts/search_openverse_sfx.py "coin pickup" --exclude-source jamendo --json
```

The script returns a compact table by default and JSON when `--json` is used. It does not download audio files.

The helper script is Openverse-only. Use web/browser search for Pixabay until a separate Pixabay helper exists.

## Source Notes

Openverse audio commonly includes Freesound, Wikimedia Commons audio, and Jamendo. Source availability can change; check `/audio/stats/` when source choice matters.

Freesound results discovered through Openverse can be CC0, but avoid Freesound's own API download endpoint for commercial automation unless the user has appropriate Freesound API permission.

Wikimedia Commons is often commercially reusable, but many files require attribution or ShareAlike handling. Prefer CC0 or verify exact license terms carefully.

Jamendo is music-heavy and often includes NonCommercial licenses. Exclude Jamendo for sound-effect searches unless there is a specific reason to include it.

Pixabay sound effects can be useful for YouTube because Pixabay generally allows commercial use without attribution under its Content License. They are not the same as CC0, so log them as `Pixabay Content License`, include the Pixabay license URL, and keep page-level evidence. Do not redistribute Pixabay sounds as standalone audio or stock assets. For YouTube, keep the source page and any available license certificate to help dispute accidental Content ID claims.

## Real Candidate Evidence Gate

When the user asks to display, show, list, recommend, pick, compare, or choose sound-effect options, the response must be a filled candidate shortlist, not the response template.

The response template in `Response Style` is internal scaffolding only. Never send it as the answer unless the user explicitly asks for the blank template, schema, or format.

Before presenting any option, gather real candidate evidence from at least one of:

- Notion Sounds database result
- local project audio license log
- local `*_source.json` provenance file
- Openverse result plus original source page
- Pixabay page plus page-level license evidence

Hard fail: do not present an option block if any required field is a placeholder. Forbidden placeholder values include:

- `<title>`
- `<source page URL>`
- `<creator>`
- `<duration>`
- `<preview URL>`
- `...`
- `source URL`
- `license, attribution requirement`
- `Option N`
- `Short Purpose Label`
- `Use 1` when not backed by real option numbers

If real metadata is missing, stop and gather it. If it cannot be gathered, say exactly which field is missing and do not pretend the shortlist is complete.

For existing project scenes, inspect the scene code, local SFX folder, audio license log, and matching `*_source.json` files before answering. If the scene already has sounds wired, the shortlist must say which sounds are already wired and what animation beat each one serves.

## Response Style

When presenting candidates, use the exact narrow block-list format below with real, verified candidate data. This template is internal scaffolding; do not send the placeholder version to the user. This is mandatory because wide markdown tables become unreadable in Codex Desktop and mobile views. Do not use a markdown table for candidate details.

Every option block must include a clickable `Title: [title](source page URL)` line. This applies to recommended picks, optional extras, fallback results, and skipped results. Never put the title only in the heading, because headings are not durable source links.

Hard fail: if any option block lacks a clickable `Title: [title](source page URL)` line, the shortlist is invalid. Fix the response before sending it. This includes options under `Other Search Results I Would Skip`; skipped/fallback items need source links just as much as recommended items.

```text
Search Order
<one sentence naming the sources checked in order, for example: Notion Sounds database first, then Openverse helper, then Pixabay page search.>
<one sentence saying whether anything was downloaded/wired. Usually: No downloads, no wiring.>

Recommended Pick
Use <option numbers>.

Option N - <Short Purpose Label>
- Use for: <exact scene/card/animation/action>
- Title: [<title>](<source page URL>)
- Creator: `<creator>`
- Source: <source group and result source, for example Notion existing library -> Freesound>
- License: <license>, <attribution requirement>
- Duration: `<duration>`
- Preview: [preview](<preview URL>) OR <source page player if no direct preview URL>
- Status: <not downloaded | downloaded | trimmed | wired | existing Notion candidate | already saved/wired elsewhere but not for this scene>
- Why: <one sentence naming why it fits this exact motion/event>

Option N - <Short Purpose Label>
- Use for: ...
- Title: ...
- Creator: ...
- Source: ...
- License: ...
- Duration: ...
- Preview: ...
- Status: ...
- Why: ...

Optional Extras

Option N - <Short Purpose Label>
- Use for: ...
- Title: ...
- Creator: ...
- Source: ...
- License: ...
- Duration: ...
- Preview: ...
- Status: ...
- Why: ...

Other Search Results I Would Skip

Option N - <Short Purpose Label>
- Use for: <fallback or alternate use>
- Title: [<title>](<source page URL>)
- Creator: `<creator>`
- Source: <source group and result source>
- License: <license>, <attribution requirement>
- Duration: `<duration>`
- Preview: [preview](<preview URL>) OR <source page player if no direct preview URL>
- Status: <discovered only | unverified | not downloaded/wired>
- Skip because: <specific reason this is weaker than the recommended pick>

Choose the option numbers before I download, trim, save, or wire anything. My choice: <option numbers>.
```

Rules for source grouping:

- Still search and reason by source groups in this order: `Notion`, `Openverse`, `Pixabay`, then any additional source such as `direct Freesound search` or `local project audio log`.
- In the user-facing shortlist, organize primarily by usefulness: `Recommended Pick`, `Optional Extras`, then `Other Search Results I Would Skip`.
- Inside each option's `Source:` line, name the source group and result source, for example `Notion existing library -> Freesound`, `Openverse -> Freesound`, `Pixabay`, `local project audio log -> Freesound`, or `direct Freesound search`.
- Always put Notion saved-library hits ahead of equivalent duplicates from Openverse/Pixabay/direct search when the same sound appears in multiple places.
- If a candidate appears in more than one place, list it once and mention the duplicate source inside the `Source:` or `Status:` line.
- If a searched source group has no usable candidates, mention that briefly in `Search Order` or in a short note before `Recommended Pick`; do not create a wide table just to show empty groups.
- Keep option numbering unique across the entire shortlist, continuing from one group to the next.

For each candidate, show:

- option number
- a short purpose label in the option heading, for example `Option 9 - Glue Pour`
- `Use for`, written first inside the option and concretely, for example `Scene 72 - invoice pops upward and wobbles` or `button press at the red pay slot`
- source group and result source, such as `Notion existing-library`, `Openverse -> Freesound`, `Pixabay`, `local project audio log -> Freesound`, or `direct Freesound search`
- title
- creator
- license
- duration
- source page
- preview URL
- why it fits that exact animation/action
- whether attribution is required
- verification status, such as `Notion Source Verified`, `Openverse-discovered, source page verified`, or `Pixabay page verified`
- for Notion hits: `Status`, `Local Asset Path`, and `Remotion Asset Path` when present. Include paths only if useful; avoid long paths in the main shortlist if they make it unreadable.

Animation/action mapping rules:

- Start each option with the beat it is meant to serve, not with a generic sound category.
- If the project has scene numbers, card ids, storyboard beats, or named animation layers, cite them directly.
- If one sound could fit multiple beats, list the primary intended beat first and mark any alternate as `alternate use`.
- If the sound is an existing Notion/library asset, say where it is already saved or wired, then still explain the new intended animation/action separately.
- Never present `reusable here`, `good for this scene`, `fits the vibe`, or `could work` as the only fit explanation. Replace those with the exact motion or event, such as `teacher pointer taps board`, `pocket triangles pull out from behind pocket cover`, `receipt grows`, `coin lands`, `door closes`, or `UI button clicks`.
- If you cannot identify the exact animation/action from the user's request, ask one concise clarification question before presenting a shortlist, or label the assumption explicitly.

Bad:

```text
Option 2: Coin Bag Jangling Shake.wav, CC0, reusable here.
```

Good:

```text
Option 2 - Empty Pocket Jangle
- Use for: Scene 73 - investor hands pull empty pockets outward.
- Title: [Coin Bag Jangling Shake.wav](https://example.com/source)
- Creator: `ralph.whitehead`
- Source: Notion existing library -> Freesound
- License: CC0, no attribution
- Duration: `1.399s`
- Preview: [preview](https://example.com/preview.mp3)
- Status: already wired in Scene 60; not wired for Scene 73
- Why: the jangle lands with the pocket triangles opening, making the empty-pocket gag read as "money used to be here."
```

End the shortlist by asking the user to choose an option before any download/save/import happens.

State clearly when a result is only discovered but not yet source-page verified.

## Pre-Send SFX Shortlist Checklist

Before sending any SFX shortlist, pause and verify every option block:

```text
SFX shortlist self-check:
- Did I use the narrow block-list format instead of a markdown table? yes/no
- Did I gather real candidate metadata before writing the shortlist? yes/no
- Does every option contain real non-placeholder values? yes/no
- Did I avoid sending the blank template unless the user explicitly asked for a blank template/schema? yes/no
- For an existing project scene, did I inspect local code/audio logs/source JSON before answering? yes/no
- Did I include Search Order? yes/no
- Did I include Recommended Pick? yes/no
- Does every option heading have a number and purpose label? yes/no
- Does every option, including Optional Extras and Other Search Results I Would Skip, include `Use for:`? yes/no
- Does every option, including skipped/fallback options, include clickable `Title: [title](source URL)`? yes/no
- Does every option include Creator, Source, License, Duration, Preview, and Status? yes/no
- Does every recommended/optional option include `Why:`? yes/no
- Does every skipped option include `Skip because:`? yes/no
- Did I end by asking the user to choose option numbers before download/trim/save/wire? yes/no
```

If any answer is `no`, do not send the shortlist. Rewrite it until all answers are `yes`.
