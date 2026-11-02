---
name: youtube-thumbnail-landscape
description: >
  Research, strategize, generate, and critique high-CTR title plus thumbnail packages for normal long-form YouTube videos in 16:9 landscape format. Use when the user asks for a YouTube thumbnail for a regular video, first video, episode, explainer, essay, title/thumbnail combo, CTR packaging, A/B-ready variants, or landscape thumbnail generation.
---

# youtube-thumbnail-landscape

Use this skill for long-form YouTube thumbnails only. It exists to prevent the agent from accidentally making vertical Shorts-style art when the user is packaging a normal video.

## Non-Negotiables

- Default to **16:9 landscape** for any normal YouTube video, episode, explainer, essay, or "first video" request.
- Do not make portrait, square, Shorts, Reels, or TikTok art unless the user explicitly asks for that surface.
- Treat the thumbnail and title as one package. The title should usually carry the searchable topic; the thumbnail should add the curiosity, contradiction, or emotional question.
- Research before strategy when the user asks for CTR, best practices, titles, YouTube packaging, or competitive examples.
- If image generation is used, create a 16:9 thumbnail concept first, then audit it before calling it done.

## Step 1 - Confirm The Job

State or infer:

- Target surface: `long-form YouTube`.
- Aspect ratio: `16:9 landscape`.
- Video topic, script, transcript, outline, or rough promise.
- Existing title, if any.
- Audience and channel style, if known.

If a script, transcript, storyboard, or video file exists, inspect it before choosing thumbnail text. Identify the opening hook, the real tension, the payoff, and any claim the video does not actually answer.

For project-specific artwork, obey local project instructions first. If the project has style protocols, visual reference skills, character locks, brand rules, or required asset manifests, read and follow them before generating final art.

## Step 2 - Research Current Rules And The Market

Use web search with the current year in every query. Run at least five distinct searches before recommending concepts.

Search these angles:

- `YouTube thumbnail title tips [year] official`
- `YouTube custom thumbnail size aspect ratio [year] official`
- `YouTube Test and Compare thumbnails watch time [year] official`
- `YouTube impressions click through rate thumbnail title [year] official`
- `[video topic] YouTube title thumbnail examples [year]`
- `[video topic] YouTube thumbnail image [year]`
- `[video topic] YouTube title ideas [year]`

Prefer official YouTube Help, YouTube Creators, and YouTube Studio documentation for platform facts. Use creator, design, and marketing sources only for composition heuristics.

Verify these facts every time they matter:

- Current custom thumbnail dimensions, aspect ratio, and upload constraints.
- Whether YouTube's native testing currently supports thumbnails only, titles, or title-plus-thumbnail combinations.
- How YouTube chooses a test winner. If official docs say watch time or watch-time share, do not optimize only for raw CTR.
- Current policy risks around misleading thumbnails, fake claims, sensitive imagery, or deceptive packaging.

For competitive research, collect or inspect real title/thumbnail combinations when possible. If image search, YouTube search, or `yt-dlp` metadata is available, compare actual thumbnails at small feed size. Note repeated tropes so the final concept can signal the topic without blending in.

If the user explicitly forbids web access, say the recommendation is based on local context only and skip the "maximum CTR" claim.

## Step 3 - Write The Thumbnail Job

Before generating, write two lines:

```text
Thumbnail job: make a tiny mobile viewer think, "[specific curiosity/action]."
Packaging thesis: title says, "[searchable topic/promise]"; thumbnail adds, "[visual hook/question/tension]."
```

Good packaging usually avoids repeating the same exact phrase in title and thumbnail. Repetition is allowed only when the hook is extremely simple and still true.

## Step 4 - Generate Three Landscape Packages

Default to three variants because they are easy to compare and map cleanly to common thumbnail-test workflows. If YouTube's current native testing only supports thumbnail variants, hold the title constant for the native test and treat alternate titles as manual/external package ideas.

For each variant, provide:

- `Title`: a clickable but truthful YouTube title.
- `Thumbnail text`: 0-5 words, preferably 2-4.
- `Picture`: one clear image idea with subject, emotion, metaphor, and layout.
- `Why it might win`: the click reason.
- `Risk`: why it might fail or mislead.
- `Use`: best overall, clearest, weirdest, safest, most script-specific, etc.

Use a table when comparing variants. Recommend one winner, but preserve the other two as real alternatives rather than filler.

## Step 5 - Compose Like A Landscape Thumbnail

Use these rules unless the user's brand or project style overrides them:

- One idea only.
- Huge focal object, face, or character anchor.
- Huge readable text with strong contrast.
- Critical text inside the center 70% width and middle 60% height.
- No essential detail in the bottom-right corner because duration and UI may cover it.
- Simple background with one proof metaphor or conflict.
- Prefer concrete objects over abstract decoration.
- Use title for context; use thumbnail for the emotional question.
- Avoid fake UI, fake logos, fake claims, tiny charts, and clutter.

Useful long-form layout:

```text
Left or right third: huge character/face/object anchor
Opposite side: 2-4 word hook text
Background: one simple metaphor or proof object
Bottom-right: non-essential only
Whole image: readable at phone home-feed size
```

## Step 6 - Generate Or Build The Image

When generating with an image model, prompt explicitly:

```text
Create a 16:9 landscape YouTube thumbnail for [video].
Goal: [thumbnail job].
Title context: [title].
Exact thumbnail text: "[text]".
Composition: [anchor placement], [text placement], [proof metaphor].
Style: [brand/project style].
Safe zone: readable in a tiny mobile YouTube feed, no essential detail bottom-right.
Avoid: portrait format, extra words, fake UI, clutter, misleading claims.
```

If exact typography matters, use image generation for art direction and rebuild or composite the text with deterministic tools. Do not accept warped or misspelled generated text as final.

If local project rules require manifests, reference images, contact sheets, visual audits, or specific asset locations, follow those rules and save the output where the project expects it.

## Step 7 - Audit Before Final

Critique the result directly:

- Is it actually 16:9 landscape?
- Is the hook readable in under one second at phone size?
- Is there one clear focal point?
- Does the title-thumbnail package create one clear story?
- Does the thumbnail text match the script's real promise?
- Is the bottom-right free of essential content?
- Does it stand out from current competing thumbnails?
- Does any text look fake, misspelled, too small, or poorly spaced?
- Is it honest enough that viewers will keep watching after clicking?

If the image fails any major check, revise or generate a new variant instead of polishing the wrong idea.

## Output

When reporting back:

- State `Target: long-form YouTube, 16:9 landscape`.
- Show the thumbnail image when possible.
- Include the recommended title.
- Explain which variant it came from and why it was chosen.
- Mention caveats plainly: text readability, crop risk, truthfulness, style mismatch, or whether the title should stay fixed for YouTube's current native test.
